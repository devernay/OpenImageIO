#!/usr/bin/env python

# Copyright Contributors to the OpenImageIO project.
# SPDX-License-Identifier: Apache-2.0
# https://github.com/AcademySoftwareFoundation/OpenImageIO


import os
OIIO_TESTSUITE_IMAGEDIR = os.getenv('OIIO_TESTSUITE_IMAGEDIR')

redirect = " >> out.txt 2>&1 "
src = OIIO_TESTSUITE_IMAGEDIR + "/tahoe-gps.jpg"
hint = "--iconfig oiio:ReducedResolutions 1 "
levels = '--echo "{TOP.width}x{TOP.height} miplevels={TOP.\'oiio:miplevels\'} ReducedResolutions={TOP.\'oiio:ReducedResolutions\'}"'

# Without the hint, there is one level; with it, the scales 1/2, 1/4 and
# 1/8 that libjpeg decodes are MIP levels 1 to 3.
command += oiiotool (src + " --printinfo:verbose=0")
command += oiiotool (hint + src + " --printinfo:verbose=0 " + levels)

# The levels, read out of order. A crop of each keeps the reference
# images small.
command += oiiotool (hint + src + " --selectmip 3 --cut 64x64+100+60 -o level3.tif "
                     + hint + src + " --selectmip 0 --cut 64x64+800+600 -o level0.tif "
                     + hint + src + " --selectmip 2 --cut 64x64+200+150 -o level2.tif "
                     + hint + src + " --selectmip 1 --cut 64x64+400+300 -o level1.tif")

# The orientation and the thumbnail are those of the file at every level.
command += oiiotool (hint + src + " --selectmip 2 --echo \"level 2: {TOP.width}x{TOP.height} Orientation={TOP.Orientation} thumbnail {TOP.thumbnail_width}x{TOP.thumbnail_height}\"")

outputs = [ "level0.tif", "level1.tif", "level2.tif", "level3.tif", "out.txt" ]
