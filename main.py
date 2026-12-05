#!/usr/bin/env python3
"""News-image entry for 5 December 2026: copy the front-page image to /output/entry.png.

Standard library only. Outside the grader's container, MAKEFUN_OUTPUT_DIR
stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")


def picture_refusals(path, max_bytes, max_width, max_height):
    """Each gate limit the picture at `path` is past, one line each."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(min(size, 4 * 1024 * 1024))
    dims = picture_size(head)
    found = []
    if size > max_bytes:
        found.append(
            "picture cap: entry.png is {:,} bytes (max {:,})".format(size, max_bytes)
        )
    if dims is None:
        found.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size can be read"
        )
    elif dims[0] > max_width or dims[1] > max_height:
        found.append(
            "picture cap: entry.png is {}x{} pixels (max {}x{})".format(
                dims[0], dims[1], max_width, max_height
            )
        )
    elif dims[0] < 1 or dims[1] < 1:
        found.append(
            "picture cap: entry.png is {}x{} pixels (min 1x1)".format(dims[0], dims[1])
        )
    if not found:
        return []
    facts = (
        "{:,} bytes".format(size)
        if dims is None
        else "{:,} bytes, {}x{} pixels".format(size, dims[0], dims[1])
    )
    return [
        "main.py: copied entry.png ({}), but the gate refuses it ({}):".format(
            facts, "1 reason" if len(found) == 1 else "{} reasons".format(len(found))
        )
    ] + ["  " + line for line in found]


def picture_size(b):
    """A PNG's or a JPEG's (width, height) from its first bytes, else None."""
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(b) >= 24 and b[:8] == png_sig and b[12:16] == b"IHDR":
        return (int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big"))
    if len(b) < 3 or b[0] != 0xFF or b[1] != 0xD8 or b[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(b) and b[at] == 0xFF:
        marker = b[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return (
                int.from_bytes(b[at + 7 : at + 9], "big"),
                int.from_bytes(b[at + 5 : at + 7], "big"),
            )
        elif marker == 0xD9 or marker == 0xDA:
            return None
        else:
            at += 2 + int.from_bytes(b[at + 2 : at + 4], "big")
    return None


# --- run ---
os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print("main.py: copied entry.png to {}".format(DST))

# Gate limits (reference/gate.json): at most 1 MiB, at most 1024x1024 px.
# The gate refuses a picture past them, not this program; naming each breach
# on stderr here lets a local run show it before submitting.
for line in picture_refusals(SRC, max_bytes=1048576, max_width=1024, max_height=1024):
    print(line, file=sys.stderr)
