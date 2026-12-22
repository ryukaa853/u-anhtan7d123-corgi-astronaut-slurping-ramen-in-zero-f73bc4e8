#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.

The artwork was generated for this bounty with an image model from a
brief written for it: a big cheerful corgi in a tiny white astronaut
spacesuit with a clear bubble helmet floats in zero gravity in front
of a large round spacecraft window overlooking blue Earth. One paw
holds chopsticks while a comically long swirl of instant ramen noodles
escapes its drifting red cup and floats in weightless loops toward the
corgi's open, happy mouth; a narutomaki slice, a halved soft egg,
green-onion rings and broth droplets drift away beside it. One funny,
charming scene, readable at a glance.

The generated picture is shipped as corgi-ramen.png (palette-optimised
to stay under the 1 MiB gate) and copied byte-for-byte, so every run
writes identical output. No network, no randomness.
"""
import os
import shutil
import sys


def find_asset():
    """Locate corgi-ramen.png beside this file, else in the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        asset = os.path.join(base, "corgi-ramen.png")
        if os.path.exists(asset):
            return asset
    raise FileNotFoundError("corgi-ramen.png not found beside main.py")


def main():
    asset = find_asset()
    # Gate guard: the shipped picture must stay a PNG under 1 MiB.
    with open(asset, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n" or os.path.getsize(asset) > 1048576:
        raise ValueError("corgi-ramen.png fails the PNG / 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(asset, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    sys.exit(main())
