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


def validate_entry(text: str) -> None:
    """Guard the entry text before it is written out."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > 200:
        raise ValueError(
            f"entry text is {len(text)} characters, over the 200-character limit"
        )
    if "\n" in text:
        raise ValueError("entry text must be a single line with no newline characters")


def main() -> None:
    validate_entry(ENTRY)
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
