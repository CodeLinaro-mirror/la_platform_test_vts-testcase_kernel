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

#pragma once

#include <memory>
#include <string_view>

#include <android-base/file.h>
#include <android-base/result.h>

namespace android {

// Extract CPIO archive at |archive_path| to a temporary directory.
android::base::Result<std::unique_ptr<TemporaryDir>> CpioExtract(
    std::string_view archive_path);

// Returns the byte offset within the file at |raw_ramdisk_path| where the
// payload following any prepended uncompressed CPIO archive(s) begins.
// If the file does not start with CPIO magic, returns 0.
android::base::Result<size_t> GetPrependedCpioSize(
    std::string_view raw_ramdisk_path);

}  // namespace android
