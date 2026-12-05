#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261204.

Copies this repository's own entry.png -- a newspaper front page summing up
the world's news of Friday 4 December 2026 -- to $MAKEFUN_OUTPUT_DIR.

Stdlib only: the grading sandbox runs Python with no third-party packages,
so this program imports nothing beyond the standard library.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(path):
    """Read a PNG and verify it is within the competition's limits."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(
            "entry.png is %d bytes, over the 1 MiB cap" % len(data)
        )
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(
            "entry.png is %dx%d, over the 1024x1024 cap" % (width, height)
        )
    return data, width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    data, width, height = check_png(SOURCE)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    with open(dest, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("copied entry.png does not match the source")
    # Re-check the copy itself, so a bad write cannot slip through.
    copied_width, copied_height = struct.unpack(">II", copied[16:24])
    if (copied_width, copied_height) != (width, height):
        raise SystemExit("copied entry.png has different dimensions")
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
