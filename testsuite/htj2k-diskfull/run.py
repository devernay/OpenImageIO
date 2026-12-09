#!/usr/bin/env python

# Copyright Contributors to the OpenImageIO project.
# SPDX-License-Identifier: Apache-2.0
# https://github.com/AcademySoftwareFoundation/OpenImageIO


# Writing an HTJ2K file to a full disk must fail with an error, not crash.
# src/run_with_fsize_limit.py makes every write past 64 KiB fail, which is
# where OpenJPH flushes the codestream: at the last scanline for scanline
# output, and in close() for tiled output, which is emulated by buffering.
# The failed flush used to be retried by the destructor's close(), which
# crashed. Needs RLIMIT_FSIZE, so the test is not run on Windows.

limit = 65536
image = "--pattern noise:type=uniform:min=0:max=1 512x512 3 -d uint16"
for name, extra in [("scanline", ""), ("tiled", "--tile 64 64")]:
    command += (pythonbin + " src/run_with_fsize_limit.py " + str(limit) + " "
                + oiio_app("oiiotool") + image + " " + extra
                + " -o " + name + ".j2c >> out.txt ;\n")
