#!/usr/bin/env python3
"""Copy this entry's front-page image to the make.fun output directory.

Usage:
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py

Writes entry.png into $MAKEFUN_OUTPUT_DIR (created if needed).
Standard library only; no network access.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
