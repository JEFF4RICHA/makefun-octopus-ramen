"""Write the entry picture to /output/entry.png.

The picture: a coral-red octopus chef in a twisted headband runs a tiny
night ramen counter with all eight arms at once -- lifting noodles high,
pouring broth, cracking an egg, chopping scallions, tasting the broth
with one eye closed in bliss, holding up the next order ticket, fanning
steam, and serving a finished bowl to a delighted cat customer. Warm
lantern light against a deep teal kitchen, so the chef and the steam
read at a glance.

The image ships in this repository as entry.jpg (1024x1024). This program
copies it to the output directory as entry.png; the gate accepts a whole
PNG or JPEG of at most 1 MiB at 1024 by 1024 pixels. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
EXPECTED = (1024, 1024)


def jpeg_size(path: str) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry image is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame segment found")


def check_entry(path: str) -> None:
    """Fail locally, before the gate, if the picture breaks its caps."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry image is {size} bytes, over the 1 MiB cap")
    dims = jpeg_size(path)
    if dims != EXPECTED:
        raise ValueError(f"entry image is {dims[0]}x{dims[1]}, not 1024x1024")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    check_entry(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
