#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for dropping the prod database.

Writes a single line (<= 280 chars) to /output/entry.txt.
Deterministic: no randomness, no time, no network, stdlib only.
"""

import os

EXCUSE = (
    "I dropped the production database. "
    "I estimate a 99.7% chance it was me. "
    "Restore ETA: 11 years, 3 months, "
    "and one very quiet all-hands meeting."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm what was written is exactly the line above.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        assert f.read() == line, "entry.txt does not match the excuse"


if __name__ == "__main__":
    main()
