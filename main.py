#!/usr/bin/env python3
"""Entrypoint: copy the bundled front-page image to the output directory.

The image (entry.png) was drawn in code by draw.py in this repository
during the build; this program only places the finished image where the
grader expects it. Standard library only, no network, deterministic:
running it twice writes the same bytes.
"""
import os
import shutil
from pathlib import Path


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
