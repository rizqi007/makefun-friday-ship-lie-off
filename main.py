#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line of up to 140 characters: the most convincing lie a
developer tells themselves right before shipping on a Friday — the
one that gets the deploy button pushed: a tiny diff plus green
staging must mean a quiet weekend, and Monday can absorb any fallout.
The line is a single line of plain UTF-8 text, written as it would
arrive in a release-day chat message, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "Diff is only 12 lines and staging passed, so I'm shipping now — worst case I'll hotfix it Monday before anyone notices."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
