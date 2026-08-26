/*
 * Copyright (C) 2021 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *      http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

#include "cpio.h"

#include <fcntl.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#include <algorithm>
#include <charconv>
#include <vector>

#include <android-base/file.h>
#include <android-base/logging.h>
#include <android-base/strings.h>
#include <android-base/unique_fd.h>

using android::base::ErrnoError;
using android::base::Error;
using android::base::Join;

namespace android {

namespace {

// Header format according to: https://man.archlinux.org/man/cpio.5.en#New_ASCII_Format
struct CpioNewcHeader {
  char c_magic[6];
  char c_ino[8];
  char c_mode[8];
  char c_uid[8];
  char c_gid[8];
  char c_nlink[8];
  char c_mtime[8];
  char c_filesize[8];
  char c_maj[8];
  char c_min[8];
  char c_rmaj[8];
  char c_rmin[8];
  char c_namesize[8];
  char c_check[8];
};

static_assert(sizeof(CpioNewcHeader) == 110, "CpioNewcHeader must be 110 bytes");

bool ParseHex(const char* field, size_t len, uint32_t* val) {
  auto [ptr, ec] = std::from_chars(field, field + len, *val, 16);
  return ec == std::errc{} && ptr == field + len;
}

std::vector<char*> ToCStringArray(std::vector<std::string>* args) {
  std::vector<char*> ret;
  ret.reserve(args->size() + 1);
  for (auto& arg : *args) {
    ret.push_back(arg.data());
  }
  ret.push_back(nullptr);
  return ret;
}

// Wrapper of fork() / execvp() / wait() paradigm. Child process chdir() into
// the directory before execv()
android::base::Result<void> Exec(std::vector<std::string>* args,
                                 std::string_view working_directory) {
  pid_t pid = fork();
  if (pid == -1)
    return ErrnoError() << "Unable to execute `" << Join(*args, " ")
                        << "`: failed to fork";
  if (pid == 0) {
    // child process
    CHECK(0 == chdir(working_directory.data())) << strerror(errno);
    // execvp needs char*, so copy the strings to heap.
    auto c_args = ToCStringArray(args);
    (void)close(STDIN_FILENO);
    (void)execvp(c_args[0], c_args.data());
    // execvp only returns on error.
    PLOG(FATAL) << "Unable to execute `" << Join(*args, " ")
                << "`: execvp returns";
  }
  // parent process
  int status;
  if (pid != waitpid(pid, &status, 0))
    return ErrnoError() << "Unable to execute `" << Join(*args, " ")
                        << "`; failed to waitpid(" << pid << ")";
  if (!WIFEXITED(status))
    return Error() << "Unable to execute `" << Join(*args, " ")
                   << "`: not exited normally";
  if (0 != WEXITSTATUS(status))
    return Error() << "Unable to execute `" << Join(*args, " ")
                   << "`: exit status " << WEXITSTATUS(status);
  return {};
}

}  // namespace

// Extract CPIO archive at |archive_path| to a temporary directory.
android::base::Result<std::unique_ptr<TemporaryDir>> CpioExtract(
    std::string_view archive_path) {
  std::vector<std::string> args{"cpio", "-i", "-F", archive_path.data()};

  auto extracted_ramdisk = std::make_unique<TemporaryDir>();
  auto res = Exec(&args, extracted_ramdisk->path);
  if (!res.ok()) return res.error();
  return extracted_ramdisk;
}

android::base::Result<size_t> GetPrependedCpioSize(
    std::string_view raw_ramdisk_path) {
  android::base::unique_fd fd(
      TEMP_FAILURE_RETRY(open(std::string(raw_ramdisk_path).c_str(), O_RDONLY | O_CLOEXEC)));
  if (!fd.ok()) {
    return ErrnoError() << "open(" << raw_ramdisk_path << ")";
  }
  struct stat st{};
  if (fstat(fd.get(), &st) != 0) {
    return ErrnoError() << "fstat(" << raw_ramdisk_path << ")";
  }
  const size_t file_size = st.st_size;
  size_t current_offset = 0;

  while (current_offset + sizeof(CpioNewcHeader) <= file_size) {
    CpioNewcHeader hdr{};
    if (!android::base::ReadFullyAtOffset(fd.get(), &hdr, sizeof(hdr), current_offset)) {
      return ErrnoError() << "read CPIO header at offset " << current_offset;
    }

    if (memcmp(hdr.c_magic, "070701", 6) != 0 && memcmp(hdr.c_magic, "070702", 6) != 0) {
      // Does not start with CPIO newc / crc magic.
      break;
    }

    uint32_t namesize = 0;
    uint32_t filesize = 0;
    if (!ParseHex(hdr.c_namesize, sizeof(hdr.c_namesize), &namesize) ||
        !ParseHex(hdr.c_filesize, sizeof(hdr.c_filesize), &filesize)) {
      return Error() << "Failed to parse CPIO header fields at offset " << current_offset;
    }

    // Name + Header is padded to 4-byte boundary.
    size_t name_and_header_len = ((sizeof(CpioNewcHeader) + namesize + 3) / 4) * 4;
    // Data is padded to 4-byte boundary.
    size_t data_len = ((static_cast<size_t>(filesize) + 3) / 4) * 4;

    if (current_offset + name_and_header_len + data_len > file_size) {
      return Error() << "CPIO entry exceeds file size at offset " << current_offset;
    }

    std::string filename(namesize, '\0');
    if (!android::base::ReadFullyAtOffset(fd.get(), filename.data(), namesize,
                                          current_offset + sizeof(CpioNewcHeader))) {
      return ErrnoError() << "read CPIO filename at offset " << current_offset;
    }

    current_offset += name_and_header_len + data_len;

    // "TRAILER!!!" record terminates a CPIO archive.
    if (strcmp(filename.c_str(), "TRAILER!!!") == 0) {
      // Skip any trailing zero padding.
      // CPIO padding is 512 byte aligned so only check that amount.
      char buf[512];
      // Invariant: current_offset <= file_size
      // so file_size - current_offset does not underflow.
      size_t to_read = std::min(sizeof(buf), file_size - current_offset);
      if (!android::base::ReadFullyAtOffset(fd.get(), buf, to_read, current_offset)) {
        return ErrnoError() << "read padding at offset " << current_offset;
      }
      size_t non_zero_idx = 0;
      while (non_zero_idx < to_read && buf[non_zero_idx] == 0) {
        non_zero_idx++;
      }
      current_offset += non_zero_idx;
    }
  }

  return current_offset;
}

}  // namespace android
