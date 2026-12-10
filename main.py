#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Dev Horror Story".

Writes one horror story for developers, a single sentence, to
/output/entry.txt. Length is inside the brief's 1-200 character limit.
"""

import os

ENTRY = (
    "Friday, 6 PM: I deployed straight to production, deleted the only "
    "backup to free up disk, and discovered the database had never been "
    "restored — until tonight, when it finally had to be."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
