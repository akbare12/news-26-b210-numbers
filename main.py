#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261126 submission (b210).

Copies the pre-rendered front page (entry.png, built by gen.py at build
time) into the grader output directory.

Standard library only: the grader runs with no third-party packages, so
this file must not import PIL, numpy, or anything outside the stdlib.
The output file is written with shutil.copyfile straight to its final
name, so it keeps the normal readable mode (0644) for the scorer.
No temporary file and no replace step: the scorer reads the output as
another user, and a mkstemp-style 0600 file would break that read.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
