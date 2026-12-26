#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot.

Writes the entry illustration to /output/entry.png.

The picture itself (entry.png, committed beside this file) is a square
1024x1024 gouache-style illustration made for this bounty: a coral-red
octopus chef in a white hachimaki running a tiny ramen kitchen at the
dinner rush -- stirring the stock pot, lifting a tall arc of noodles,
pouring broth from a brass kettle, presenting a finished bowl,
sprinkling spring onions and working the order-ticket spike and service
bell, while a child, an old man and a bibbed cat eat at the counter
under warm paper lanterns. The bounty rules allow a picture made with
an image model, with the repository program copying it out; this
program does that copy with the standard library only, and refuses to
write anything that is not the expected square PNG.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED = (1024, 1024)
MAX_BYTES = 1024 * 1024


def png_size(path):
    """Return (width, height) from a PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    return struct.unpack(">II", header[16:24])


def main():
    if not os.path.isfile(SOURCE):
        print("missing entry.png beside main.py", file=sys.stderr)
        return 1
    size = png_size(SOURCE)
    if size != EXPECTED:
        print(f"entry.png is {size[0]}x{size[1]}, expected 1024x1024",
              file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > MAX_BYTES:
        print("entry.png is over the 1 MiB gate", file=sys.stderr)
        return 1

    # The grader reads /output/entry.png; fall back to ./output only
    # when /output cannot be created (e.g. a plain local checkout).
    dest = None
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            candidate = os.path.join(out_dir, "entry.png")
            shutil.copyfile(SOURCE, candidate)
            dest = candidate
            break
        except OSError:
            continue
    if dest is None:
        print("could not write entry.png to /output or ./output",
              file=sys.stderr)
        return 1
    if png_size(dest) != EXPECTED:
        print("written entry.png failed its size re-check", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
