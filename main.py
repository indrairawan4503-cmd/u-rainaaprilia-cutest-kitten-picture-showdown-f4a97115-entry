#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry generator.

Writes the embedded kitten picture to /output/entry.png.

The grading sandbox has no network access, so the image bytes live in
``image_data.py`` as base64 and are decoded here at run time. The program
is deterministic: every run writes exactly the same bytes.

Usage:
    python3 main.py
"""

import base64
import os
import sys

from image_data import IMAGE_B64, IMAGE_FILENAME

OUTPUT_DIR = "/output"


def main() -> int:
    data = base64.b64decode(IMAGE_B64)

    # Primary output: the grader reads /output/entry.png.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, IMAGE_FILENAME)
    with open(out_path, "wb") as f:
        f.write(data)

    # Best-effort convenience copy next to this script. The grading
    # sandbox may mount the repo read-only, so a failure here must never
    # crash the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, IMAGE_FILENAME), "wb") as f:
            f.write(data)
    except OSError:
        pass

    print(f"Wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
