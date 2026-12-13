#!/usr/bin/env python3
"""One Image: The Cat Is Innocent — make.fun bounty entry.

The gag: a serene, wide-eyed cat sits perfectly still beside an empty
goldfish bowl, paws neatly together, the picture of innocence — while
a single orange goldfish tail fin sticks out of its mouth, betraying
exactly where the missing fish went. The calm pose and the
incriminating giveaway read instantly, even at thumbnail size.

This script is deterministic: it copies the bundled 1024x1024 PNG
(entry.png, next to this file) to /output/entry.png, creating the
output directory if needed. Standard library only, no network.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = "/output"
    destination = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    # copyfile (not copy) keeps output bytes identical on every run:
    # no timestamps or metadata are carried into /output/entry.png.
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
