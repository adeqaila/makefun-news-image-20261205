"""Entrypoint for news-image-20261205 ("Night Edition").

Pure-stdlib loader: the grader runs stock python:3.13.17 WITHOUT Pillow,
so this file must not import PIL (or any third-party package). It only
copies the committed entry.png into the grader's output directory and
verifies the PNG header + dimensions with the stdlib `struct` module.

The full renderer lives in render.py (Pillow, run at build time only).
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path


def png_dimensions(path):
    """Read (width, height) from a PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        print("entry.png missing from repo", file=sys.stderr)
        return 1
    width, height = png_dimensions(src)
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    src_digest = hashlib.sha256(src.read_bytes()).hexdigest()
    dst_digest = hashlib.sha256(dst.read_bytes()).hexdigest()
    if src_digest != dst_digest:
        print("copy mismatch: output differs from committed entry.png",
              file=sys.stderr)
        return 1
    print(f"entry.png -> {dst} ({dst.stat().st_size} bytes, "
          f"sha256 {dst_digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
