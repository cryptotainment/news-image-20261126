#!/usr/bin/env python3
"""Entry point: copy the shipped front page to /output/entry.png.

Standard library only. No network, no randomness: the output bytes are
exactly the bytes of entry.png in this repository, so two runs agree.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    shutil.copyfile(SRC, dest)
    digest = hashlib.sha256(open(dest, "rb").read()).hexdigest()
    print("wrote", dest, size, "bytes sha256", digest)


if __name__ == "__main__":
    sys.exit(main())
