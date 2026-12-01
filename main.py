#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam entry.

Emits the finished 1024x1024 PNG of a tiny cream-white robot buddy
hugging a steaming cup of coffee. The artwork itself lives in
entry.png next to this script; this program only hands those exact
bytes to the grader, after checking they are a valid in-limits PNG.

Runs with plain Python 3.13 and the standard library only. No network,
no clock, no randomness: the same input always yields the same output.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

LIMIT = 1024 * 1024
MAGIC = b"\x89PNG\r\n\x1a\n"
SIDE = 1024


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def run():
    if not os.path.isfile(PICTURE):
        return fail("entry.png is missing beside main.py")

    size = os.path.getsize(PICTURE)
    if size > LIMIT:
        return fail(f"entry.png is {size} bytes, over the {LIMIT} byte cap")

    with open(PICTURE, "rb") as handle:
        data = handle.read()

    if len(data) != size:
        return fail(f"short read: got {len(data)} of {size} bytes")

    if data[:8] != MAGIC:
        return fail("entry.png lacks the PNG magic bytes")

    wide = int.from_bytes(data[16:20], "big")
    tall = int.from_bytes(data[20:24], "big")
    if wide != SIDE or tall != SIDE:
        return fail(f"entry.png is {wide}x{tall}, expected {SIDE}x{SIDE}")

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as handle:
        handle.write(data)

    digest = hashlib.sha256(data).hexdigest()

    # Read the file back and compare: a silent short write must fail
    # loudly instead of handing the grader a truncated picture.
    with open(OUT_PATH, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != digest:
        return fail(f"{OUT_PATH} does not match entry.png after writing")

    print(f"wrote {OUT_PATH} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
