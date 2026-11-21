#!/usr/bin/env python3
"""news-image-20261121 entrypoint (Python 3.13, standard library only).

Copies the pre-rendered front-page image beside this file to the output
directory as entry.png. The output directory is MAKEFUN_OUTPUT_DIR when set,
otherwise /output (the grader's writable directory).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))
