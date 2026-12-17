#!/usr/bin/env python3
"""Loaf Achieved: one picture of a tiny flour-dusted kitchen robot proudly
hoisting a hilariously lopsided sourdough loaf bigger than itself.

The entry is deterministic and self-contained: the shipped 1024x1024 JPEG
(robot.jpg, generated for this entry) is copied byte-for-byte to the
grader's output path. No network, no input files, stdlib only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "robot.jpg")
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.png")


def clean_output_contents(path):
    """Remove stale files inside the output folder, never the folder itself
    (the grader mounts it; removing it fails with EPERM)."""
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        return
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    if not os.path.isfile(ASSET):
        print(f"missing shipped asset: {ASSET}", file=sys.stderr)
        return 1
    clean_output_contents(OUTPUT_DIR)
    # Gate accepts a whole PNG or JPEG at /output/entry.png; robot.jpg is a
    # 1024x1024 JPEG well under the 1 MiB cap, copied unchanged.
    shutil.copyfile(ASSET, OUTPUT_FILE)
    size = os.path.getsize(OUTPUT_FILE)
    # Verify the copy landed whole: a truncated or empty write would fail
    # the picture gate silently, so check size and the JPEG magic bytes.
    with open(OUTPUT_FILE, "rb") as fh:
        magic = fh.read(3)
    if size == 0 or magic != b"\xff\xd8\xff":
        print(f"output is not a whole JPEG ({size} bytes)", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_FILE} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
