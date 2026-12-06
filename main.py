#!/usr/bin/env python3
"""Entrypoint for the make.fun cutest-puppy entry.

The puppy is drawn ahead of time by render.py (pure PIL shapes, no
copied artwork) and shipped as entry.png beside this file. This program
only copies it to the output directory, so it needs nothing but the
standard library, never touches the network, and writes the exact same
bytes on every run.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
from pathlib import Path

IMAGE = "entry.png"
BYTE_CAP = 1_048_576
SIDE_CAP = 1024


def src_image() -> Path:
    return Path(__file__).resolve().parent / IMAGE


def dst_image() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / IMAGE


def png_size(path: Path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main() -> int:
    src = src_image()
    if not src.is_file():
        print(f"missing {IMAGE} next to main.py: {src}", file=sys.stderr)
        return 1
    dest = dst_image()
    shutil.copyfile(src, dest)
    print(f"copied {src} -> {dest} ({dest.stat().st_size} bytes)")
    if dest.stat().st_size > BYTE_CAP:
        print(f"gate: {IMAGE} over 1 MiB", file=sys.stderr)
    dims = png_size(dest)
    if dims is None:
        print(f"gate: {IMAGE} is not a readable PNG", file=sys.stderr)
    elif dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        print(f"gate: {IMAGE} is {dims[0]}x{dims[1]} (max 1024x1024)",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
