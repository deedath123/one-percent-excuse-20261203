#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's dying words at 1% battery.

Writes exactly one line to /output/entry.txt. Python 3.13 stdlib only,
no network, fully deterministic.
"""

import os

ENTRY = (
    "One percent left, forty-seven tabs open, and you just opened another "
    "\u2014 so I'm dying the way I lived: overworked, overheated, and "
    "entirely your fault."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
