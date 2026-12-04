#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse for being late to work to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my cat emailed my resignation to the office, "
    "and I spent 40 minutes convincing HR I still work."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(
            "entry must be 1-120 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
