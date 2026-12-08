#!/usr/bin/env python3
"""Entry for make.fun competition "One Packet, One Genius Upgrade".

Writes a single vivid sentence to /output/entry.txt (or $OUTPUT_DIR).
Gate: 1-180 UTF-8 characters, one sentence, no trailing newline.

The upgrade: toast the dry noodle block in a smoking-hot oiled wok
until its edges blister and smell nutty, then drown it in the
seasoned broth — crackle, smoke and restaurant depth from the
noodles themselves, not from a topping.
"""

import os

# Verified: 169 characters, one sentence.
ENTRY_TEXT = (
    "Toast the dry noodle block in a smoking-hot oiled wok until its "
    "edges blister and smell nutty, then drown it in the seasoned "
    "broth for a crackling, restaurant-deep bowl."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print(path)


if __name__ == "__main__":
    main()
