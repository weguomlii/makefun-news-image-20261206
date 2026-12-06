#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261206 bounty.

What it does: copies the front page this repository ships
(``entry.png``, drawn at build time by ``generate_image.py``)
into the output directory the grader provides.

Why it is written this way: the grader runs Python 3.13 with the
standard library only, no network, and no third-party packages, so
this program imports nothing beyond the standard library. Pillow,
which drew the picture, is deliberately absent here; the picture is
already rendered and committed, and copying it is all the program
has to do. Because the copy is deterministic, the grader's two runs
produce byte-identical output.

Usage (local check):

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

That writes ``out/entry.png``. If the picture broke a size rule the
program says so on stderr, but still copies it: the gate, not this
program, decides whether the entry is refused.
"""

import os
import shutil
import struct
import sys

BYTE_CAP = 1_048_576
SIDE_CAP = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8"


def read_png_size(blob):
    """Width and height from a PNG header, or None if not a PNG."""
    if len(blob) < 24 or blob[:8] != PNG_MAGIC or blob[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", blob[16:24])


def read_jpeg_size(blob):
    """Width and height from a JPEG header, or None if not a JPEG."""
    if len(blob) < 3 or blob[:2] != JPEG_MAGIC:
        return None
    pos = 2
    while pos + 9 <= len(blob) and blob[pos] == 0xFF:
        marker = blob[pos + 1]
        if marker == 0xFF:
            pos += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            pos += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", blob[pos + 5:pos + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            (segment,) = struct.unpack(">H", blob[pos + 2:pos + 4])
            pos += 2 + segment
    return None


def picture_size(path):
    """(width, height) of the PNG or JPEG at ``path``, else None."""
    with open(path, "rb") as handle:
        head = handle.read(4 * 1024 * 1024)
    return read_png_size(head) or read_jpeg_size(head)


def gate_problems(path):
    """One line per size rule the picture at ``path`` breaks, else []."""
    size = os.path.getsize(path)
    dims = picture_size(path)
    name = os.path.basename(path)
    problems = []
    if size > BYTE_CAP:
        problems.append(
            "picture cap: %s is %s bytes (max %s)"
            % (name, f"{size:,}", f"{BYTE_CAP:,}")
        )
    if dims is None:
        problems.append(
            "picture: %s is neither a PNG nor a JPEG whose size can be read"
            % name
        )
    elif dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        problems.append(
            "picture cap: %s is %sx%s pixels (max %sx%s)"
            % (name, dims[0], dims[1], SIDE_CAP, SIDE_CAP)
        )
    elif dims[0] < 1 or dims[1] < 1:
        problems.append(
            "picture cap: %s is %sx%s pixels (min 1x1)" % (name, dims[0], dims[1])
        )
    if not problems:
        return []
    facts = (
        f"{size:,} bytes"
        if dims is None
        else f"{size:,} bytes, {dims[0]}x{dims[1]} pixels"
    )
    lines = [
        "main.py: copied %s (%s), but the gate refuses it (%d reason%s):"
        % (name, facts, len(problems), "" if len(problems) == 1 else "s")
    ]
    lines.extend("  " + problem for problem in problems)
    return lines


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.exists(source):
        print("main.py: entry.png is missing next to this program", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    for line in gate_problems(source):
        print(line, file=sys.stderr)
    shutil.copyfile(source, target)
    print("wrote %s (%s bytes)" % (target, f"{os.path.getsize(target):,}"))


if __name__ == "__main__":
    main()
