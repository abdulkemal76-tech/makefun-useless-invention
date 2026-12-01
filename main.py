#!/usr/bin/env python3
"""The Useless Invention Pitch Tank - one-line pitch.

The program writes a single pitch line to /output/entry.txt.
The pitch sells the Waterproof Towel: a towel that repels every
drop, stays bone dry, and has never dried a single thing.
"""

import os

PITCH = (
    "Investors, meet the Waterproof Towel: it repels every drop, "
    "stays bone dry, and has never dried a single thing \u2014 "
    "but it looks fantastic doing it."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200, "pitch must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
