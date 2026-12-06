#!/usr/bin/env python3
"""make.fun news-image-20261206 entry (Python 3.13, standard library only).

The graded program: copies the pre-rendered entry.png beside this file to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR). The image is drawn at build time
by generate_image.py (Pillow, local only -- Pillow is NOT installed in the
grader, so this program must not import it); this program uses no
third-party library, no network and no randomness, so both grader runs write
identical bytes. It also prints the gate's picture limits for its own file,
so a local run shows a refusal before you submit (mirrors starter main.ts).

Run it locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

It writes <out>/entry.png. If the picture is past a gate limit it prints
the refusal to stderr but still copies the file -- the gate, not this
program, decides whether the entry is refused.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """(width, height) of a PNG or JPEG from its first bytes, else None."""
    with open(path, "rb") as fh:
        head = fh.read(4 * 1024 * 1024)
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if len(head) < 3 or head[0:2] != b"\xff\xd8":
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", head[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            (seg_len,) = struct.unpack(">H", head[at + 2:at + 4])
            at += 2 + seg_len
    return None


def picture_refusals(path):
    """Each gate limit the picture is past, one line each, else []."""
    size = os.path.getsize(path)
    dims = picture_size(path)
    name = os.path.basename(path)
    found = []
    if size > MAX_BYTES:
        found.append(
            "picture cap: %s is %s bytes (max %s)"
            % (name, f"{size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        found.append(
            "picture: %s is neither a PNG nor a JPEG whose size can be read"
            % name
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            "picture cap: %s is %sx%s pixels (max %sx%s)"
            % (name, dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT)
        )
    elif dims[0] < 1 or dims[1] < 1:
        found.append("picture cap: %s is %sx%s pixels (min 1x1)" % (name, dims[0], dims[1]))
    if not found:
        return []
    facts = (
        f"{size:,} bytes"
        if dims is None
        else f"{size:,} bytes, {dims[0]}x{dims[1]} pixels"
    )
    lines = [
        "main.py: copied %s (%s), but the gate refuses it (%d reason%s):"
        % (name, facts, len(found), "" if len(found) == 1 else "s")
    ]
    lines.extend("  " + line for line in found)
    return lines


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    for line in picture_refusals(src):
        print(line, file=sys.stderr)
    shutil.copyfile(src, dst)
    print("wrote %s (%s bytes)" % (dst, f"{os.path.getsize(dst):,}"))


if __name__ == "__main__":
    main()
