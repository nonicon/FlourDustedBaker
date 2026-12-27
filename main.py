"""Flour-Dusted Baker: entry program for the robot baker one-image contest.

The artwork ships beside this program as ``entry.jpg`` (a 1024x1024 JPEG).
This program copies those finished bytes to ``entry.png`` in the output
directory, which the contest gate accepts as a whole PNG or JPEG image.
Only the Python standard library is used, so the program runs unchanged
in the grader's pinned, package-free environment, with no network access
and no image library required at grade time.
"""

import os
import shutil
import struct
import sys


def jpeg_dimensions(data):
    """Return the (width, height) of a JPEG byte string, or None."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    index = 2
    while index + 9 < len(data):
        if data[index] != 0xFF:
            return None
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[index + 5 : index + 9])
            return width, height
        length = struct.unpack(">H", data[index + 2 : index + 4])[0]
        index += 2 + length
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Clean only the contents of the output directory, never the
    # directory itself: in the grader it is a mount point.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(source, "rb") as handle:
        data = handle.read()
    dimensions = jpeg_dimensions(data)
    if dimensions != (1024, 1024):
        raise SystemExit(f"entry.jpg must be 1024x1024, got {dimensions}")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.jpg exceeds the 1 MiB contest limit")

    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    print(f"Wrote {destination} ({len(data)} bytes, 1024x1024 JPEG).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
