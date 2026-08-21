# Disabled tests
DISABLED_TESTS = {
    'can.can_bcm01_32bit',  # b/191224815
    'can.can_bcm01_64bit',  # b/191224815
    'can.can_filter_32bit',  # b/191224815
    'can.can_filter_64bit',  # b/191224815
    'can.can_rcv_own_msgs_32bit',  # b/191225491
    'can.can_rcv_own_msgs_64bit',  # b/191225491
    'commands.file01_sh_32bit',  # b/191227027
    'commands.file01_sh_64bit',  # b/191227027
    'commands.ldd01_sh_32bit',  # b/191227033
    'commands.ldd01_sh_64bit',  # b/191227033
    'commands.mkdir01_sh_32bit',  # b/191224340
    'commands.mkdir01_sh_64bit',  # b/191224340
    'commands.unshare01_sh_32bit',  # b/191225496
    'commands.unshare01_sh_64bit',  # b/191225496
    'commands.unzip01_sh_32bit',  # b/191227036
    'commands.unzip01_sh_64bit',  # b/191227036
    'controllers.cgroup_core01_32bit',  # b/259557077
    'controllers.cgroup_core01_64bit',  # b/259557077
    'controllers.cgroup_fj_function_blkio_32bit',  # b/191224883
    'controllers.cgroup_fj_function_blkio_64bit',  # b/191224883
    'controllers.cgroup_fj_function_memory_32bit',  # b/191867109
    'controllers.cgroup_fj_function_memory_64bit',  # b/191867109
    'controllers.cgroup_fj_function_net_prio_32bit',  # b/193172511
    'controllers.cgroup_fj_function_net_prio_64bit',  # b/193172511
    'cve.cve-2017-15649_32bit',  # b/191224884
    'cve.cve-2017-15649_64bit',  # b/191224884
    'cve.cve-2017-2636_32bit',  # b/191224903
    'cve.cve-2017-2636_64bit',  # b/191224903
    'cve.cve-2018-13405_32bit',  # b/259558000
    'cve.cve-2018-13405_64bit',  # b/259558000
    'cve.cve-2019-8912_32bit',  # b/191224904
    'cve.cve-2019-8912_64bit',  # b/191224904
    'cve.cve-2021-3444_32bit',  # b/191226866
    'cve.cve-2021-3444_64bit',  # b/191226866
    'cve.cve-2021-4197_1_32bit',  # b/259557077
    'cve.cve-2021-4197_1_64bit',  # b/259557077
    'cve.cve-2021-4204_32bit',  # b/314008608
    'cve.cve-2021-4204_64bit',  # b/314008608
    'cve.cve-2026-53362_32bit', # b/544949274
    'cve.cve-2026-53362_64bit', # b/544949274
    'fs.linker01_32bit',  # b/529156113
    'fs.linker01_64bit',  # b/529156113
    'hyperthreading.smt_smp_affinity_32bit',  # b/513430243
    'hyperthreading.smt_smp_affinity_64bit',  # b/513430243
    'hyperthreading.smt_smp_enabled_32bit',  # b/513429209
    'hyperthreading.smt_smp_enabled_64bit',  # b/513429209
    'kernel_misc.cpufreq_boost_32bit',  # b/397429079
    'kernel_misc.cpufreq_boost_64bit',  # b/397429079
    'kernel_misc.fw_load02_32bit',  # b/544958630
    'kernel_misc.fw_load02_64bit',  # b/544958630
    'kernel_misc.zram01_32bit',  # b/191226875
    'kernel_misc.zram01_64bit',  # b/191226875
    'kernel_misc.zram02_32bit',  # b/191227531
    'kernel_misc.zram02_64bit',  # b/191227531
    'sched.sched_football_32bit',  # b/339128703
    'sched.sched_football_64bit',  # b/339128703
    'sched.sched_getattr01_32bit',  # b/200686092
    'sched.sched_setattr01_32bit',  # b/200686092
    'syscalls.bpf_prog02_32bit',  # b/191867447
    'syscalls.bpf_prog02_64bit',  # b/191867447
    'syscalls.bpf_prog06_32bit',  # b/314008608
    'syscalls.bpf_prog06_64bit',  # b/314008608
    'syscalls.clone10_32bit', # b/494075921
    'syscalls.clone10_64bit', # b/494075921
    'syscalls.clone301_32bit',  # b/191236153
    'syscalls.clone301_64bit',  # b/191236153
    'syscalls.clone302_32bit',  # b/191236103
    'syscalls.clone302_64bit',  # b/191236103
    'syscalls.copy_file_range02_64bit',  # b/191236491
    'syscalls.epoll_pwait01_32bit',  # b/277586905
    'syscalls.epoll_pwait01_64bit',  # b/277586905
    'syscalls.epoll_pwait02_32bit',  # b/514013827
    'syscalls.epoll_pwait02_64bit',  # b/514013827
    'syscalls.epoll_pwait03_32bit',  # b/514014967
    'syscalls.epoll_pwait03_64bit',  # b/514014967
    'syscalls.epoll_pwait04_32bit',  # b/241310858
    'syscalls.epoll_pwait04_64bit',  # b/241310858
    'syscalls.epoll_pwait05_32bit',  # b/514014833
    'syscalls.epoll_pwait05_64bit',  # b/514014833
    'syscalls.epoll_pwait06_32bit',  # b/514008449
    'syscalls.epoll_pwait06_64bit',  # b/514008449
    'syscalls.inotify09_64bit',  # b/488191585
    'syscalls.io_pgetevents01_32bit',  # b/191247131
    'syscalls.io_pgetevents02_32bit',  # b/191247132
    'syscalls.ioctl_loop01_32bit',  # b/191224819
    'syscalls.ioctl_loop01_64bit',  # b/191224819
    'syscalls.ioctl_loop02_32bit',  # b/191227028
    'syscalls.ioctl_loop02_64bit',  # b/191227028
    'syscalls.ioctl_loop07_32bit',  # b/191748892
    'syscalls.ioctl_loop07_64bit',  # b/191748892, b/191227029
    'syscalls.ioctl_ns01_32bit',  # b/191227031
    'syscalls.ioctl_ns01_64bit',  # b/191227031
    'syscalls.ioctl_ns04_32bit',  # b/191225494
    'syscalls.ioctl_ns04_64bit',  # b/191225494
    'syscalls.ioctl_ns05_32bit',  # b/191226869
    'syscalls.ioctl_ns05_64bit',  # b/191226869
    'syscalls.ioctl_ns06_32bit',  # b/191224339
    'syscalls.ioctl_ns06_64bit',  # b/191224339
    'syscalls.ioctl_pidfd02_32bit', # b/465094639
    'syscalls.ioctl_pidfd02_64bit', # b/465094639
    'syscalls.ioctl_pidfd03_32bit', # b/465094639
    'syscalls.ioctl_pidfd03_64bit', # b/465094639
    'syscalls.ioctl_pidfd04_32bit', # b/465094639
    'syscalls.ioctl_pidfd04_64bit', # b/465094639
    'syscalls.ioctl_pidfd05_32bit', # b/465094639
    'syscalls.ioctl_pidfd05_64bit', # b/465094639
    'syscalls.ioctl_pidfd06_32bit', # b/465094639
    'syscalls.ioctl_pidfd06_64bit', # b/465094639
    'syscalls.listmount04_32bit', # b/473940561
    'syscalls.listmount04_64bit', # b/473940561
    'syscalls.madvise06_32bit',  # b/191227034
    'syscalls.madvise06_64bit',  # b/191227034
    'syscalls.mmap22_32bit',  # b/435294583
    'syscalls.mmap22_64bit',  # b/435294583
    'syscalls.mount03_32bit',  # b/275747273
    'syscalls.mount03_64bit',  # b/275747273
    'syscalls.mount07_32bit',  # b/309808883
    'syscalls.mount07_64bit',  # b/309808883
    'syscalls.mount08_32bit',  # b/463615017
    'syscalls.mount08_64bit',  # b/463615017
    'syscalls.mseal01_32bit',  # b/400564968 mseal not supported on 32 bit
    'syscalls.mseal02_32bit',  # b/400564968 mseal not supported on 32 bit
    'syscalls.openat04_32bit',  # b/277806579
    'syscalls.openat04_64bit',  # b/277806579
    'syscalls.pathconf01_32bit',  # b/514015030
    'syscalls.pathconf01_64bit',  # b/514015030
    'syscalls.rt_sigprocmask01_32bit',  # b/191248975
    'syscalls.rt_sigtimedwait01_32bit',  # b/191247810
    'syscalls.sched_getattr01_32bit',  # b/514014078
    'syscalls.sched_getattr01_64bit',  # b/514014078
    'syscalls.sched_getattr02_32bit',  # b/514013919
    'syscalls.sched_getattr02_64bit',  # b/514013919
    'syscalls.sched_setattr01_32bit',  # b/514013783
    'syscalls.sched_setattr01_64bit',  # b/514013783
    'syscalls.semctl09_32bit',  # b/191227035
    'syscalls.semctl09_64bit',  # b/191227035
    'syscalls.setpgid02_32bit',  # b/276300873
    'syscalls.setpgid02_64bit',  # b/276300873
    'syscalls.setsockopt11_32bit', # b/544963110
    'syscalls.setsockopt11_64bit', # b/544963110
    'syscalls.splice07_32bit',  # b/328315662
    'syscalls.splice07_64bit',  # b/328315662
    'syscalls.statx04_32bit',  # b/529378951
    'syscalls.statx04_64bit',  # b/529378951
    'syscalls.statx07_32bit',  # b/191236106
    'syscalls.statx07_64bit',  # b/191236106
    'syscalls.unlink09_32bit',
    'syscalls.unlink09_64bit',
    'syscalls.unshare05_32bit',  # b/463541890
    'syscalls.unshare05_64bit',  # b/463541890
    'syscalls.userfaultfd02_32bit', #b/495950032
    'syscalls.userfaultfd02_64bit', #b/495950032
    'syscalls.userfaultfd03_32bit', #b/510124513
    'syscalls.userfaultfd03_64bit', #b/510124513
    'syscalls.userfaultfd04_32bit', #b/503861430
    'syscalls.userfaultfd04_64bit', #b/503861430
    'syscalls.userfaultfd05_32bit', #b/495950032
    'syscalls.userfaultfd05_64bit', #b/495950032
}

# These tests are only disabled for hwasan
DISABLED_TESTS_HWASAN = {
    'commands.sysctl02_sh_64bit',  # b/191227527
    'fs.binfmt_misc01_64bit',  # b/191224879
    'fs.binfmt_misc02_64bit',  # b/191224881
    'fs.read_all_dev_64bit',  # b/191226872
    'fs.read_all_proc_64bit',  # b/191226873
    'syscalls.accept02_64bit',  # b/191224729
}
