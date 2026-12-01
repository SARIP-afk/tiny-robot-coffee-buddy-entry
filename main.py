# Tiny Robot Coffee Buddy — u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.
# One square picture (1024x1024 PNG) of the cutest tiny robot buddy
# holding a cup of coffee, drawn for make.fun's Tiny Robot Coffee Buddy
# Art Jam. The robot is a small round cream-white bot with a mint-green
# belly panel, big warm amber eyes, rosy blush cheeks, a happy little
# smile and an antenna with a glowing orange bulb. It holds a steaming
# cup of coffee with both hands; the steam curls up in a heart shape.
# Warm cozy palette (cream, caramel, soft orange, mint green) on a soft
# peach gradient with floating coffee beans, so the picture reads at a
# glance and holds up as a game icon at small size.
# The picture was generated in this session for this bounty and then
# resized to exactly 1024x1024; the program below only copies its
# stored bytes, so the judged image is the one checked here, unchanged.
# This entrypoint is a plain Python 3.13 program using only the
# standard library. It reads the finished picture from entry.png
# next to this file and writes those exact bytes to /output/entry.png.
# Nothing is fetched, nothing is random, nothing depends on the clock,
# so every run of this program produces the identical output file.
# When run outside the grader, MAKEFUN_OUTPUT_DIR stands in for
# /output, for example:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    if not os.path.exists(SOURCE):
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1

    # The gate refuses any image over 1 MiB, so fail loudly here
    # instead of handing the grader a file it cannot accept.
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1

    with open(SOURCE, "rb") as f:
        picture = f.read()

    # Guard against a truncated read: the bytes handed to the grader
    # must be the whole file, exactly as stored beside this program.
    if len(picture) != size:
        print(f"entry.png read {len(picture)} of {size} bytes", file=sys.stderr)
        return 1

    # A PNG always opens with these eight signature bytes; refuse to
    # hand the grader anything else, so a damaged source fails loudly
    # here instead of silently submitting the wrong bytes. The picture
    # itself is 1024 by 1024 pixels and was drawn before this run, so
    # it is inside the gate's size and dimension limits as stored.
    if picture[:8] != PNG_SIGNATURE:
        print("entry.png does not start with a PNG signature", file=sys.stderr)
        return 1

    # The IHDR chunk carries the width and height right after the
    # signature; check them too, so a wrongly sized picture fails
    # here instead of at the gate.
    width = int.from_bytes(picture[16:20], "big")
    height = int.from_bytes(picture[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, not 1024x1024", file=sys.stderr)
        return 1

    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "wb") as f:
        f.write(picture)

    digest = hashlib.sha256(picture).hexdigest()
    print(f"wrote {DEST} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
