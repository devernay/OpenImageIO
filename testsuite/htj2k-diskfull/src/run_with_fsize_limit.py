#!/usr/bin/env python3

# Copyright Contributors to the OpenImageIO project.
# SPDX-License-Identifier: Apache-2.0
# https://github.com/AcademySoftwareFoundation/OpenImageIO

"""Run a command as if the disk filled up after LIMIT bytes of any file.

    run_with_fsize_limit.py LIMIT COMMAND [ARGS...]

Sets RLIMIT_FSIZE to LIMIT and ignores SIGXFSZ (an ignored signal stays
ignored across exec), so a write past LIMIT fails with EFBIG instead of
killing the process. Prints how the command ended -- "failed", "succeeded",
or "crashed" with the signal -- and the error lines of its output, without
the random part of oiiotool's temporary file names, and without the reason
after "Failed to write ...", which depends on where the write failed.
"""

import re
import resource
import signal
import subprocess
import sys


def limit_file_size(limit: int) -> None:
    signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
    resource.setrlimit(resource.RLIMIT_FSIZE, (limit, limit))


def main() -> int:
    limit = int(sys.argv[1])
    result = subprocess.run(sys.argv[2:], stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True,
                            preexec_fn=lambda: limit_file_size(limit))
    if result.returncode < 0:
        print(f"crashed with signal {-result.returncode}")
    elif result.returncode:
        print("failed")
    else:
        print("succeeded")
    for line in result.stdout.splitlines():
        if "ERROR" in line:
            line = re.sub(r"\.\w{8}\.temp\.", ".", line)
            print(re.sub(r"(Failed to write \"[^\"]*\").*", r"\1", line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
