#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — entry 2.

Copies robot.png to /output/entry.png after gate validation:
whole PNG, 1024x1024, <= 1048576 bytes. Self-check: the output must be
byte-identical to the source image.
"""

import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1048576


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print(f"FAIL: source image missing: {SRC}")
        return 1

    # Gate: whole PNG, 1024x1024, <= 1 MiB
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"FAIL: robot.png is {size} bytes, over {MAX_BYTES}")
        return 1
    with open(SRC, "rb") as f:
        header = f.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        print("FAIL: robot.png is not a PNG")
        return 1
    from PIL import Image
    with Image.open(SRC) as im:
        im.verify()
    with Image.open(SRC) as im:
        if im.size != (1024, 1024):
            print(f"FAIL: dimensions {im.size}, expected (1024, 1024)")
            return 1

    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)

    # Byte-identity self-check
    src_hash = sha256(SRC)
    out_hash = sha256(OUT)
    if src_hash != out_hash:
        print(f"FAIL: output hash {out_hash} != source hash {src_hash}")
        return 1

    print(f"OK: /output/entry.png 1024x1024 {size} bytes sha256={out_hash}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
