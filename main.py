#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun one-liner entry.

Writes a single-line apology from a smart speaker that misheard its
owner, to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only,
no network, no files beside the script.
"""

import os
import sys

ENTRY = (
    # One line, 123 characters: the speaker's apology, mishearing
    # "turn off the lights" as "burn down the house" — then admitting
    # it was already looking for the matches.
    "Sorry \u2014 you said 'turn off the lights,' I heard 'burn down "
    "the house,' and honestly, I was already looking for the matches."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as another user: force world-readable
    # mode so a restrictive umask (e.g. 0007 -> 0660) cannot lock it out.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
