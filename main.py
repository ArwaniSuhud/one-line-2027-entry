#!/usr/bin/env python3
"""One Line, 2027 -- make.fun program/v1 entry.

Writes a single sharp sentence predicting Bitcoin, gold or AI in 2027
to /output/entry.txt. Fully deterministic: no network, no randomness,
no wall clock, no environment reads. The entry text is a fixed constant
baked into this file.
"""

import os
import stat

OUTPUT_PATH = "/output/entry.txt"

# The entry: one sentence, at most 200 characters.
ENTRY = (
    "In 2027, Bitcoin will be worth more than all the gold ever mined "
    "-- and your grandfather will finally ask you how to buy some."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > 200:
        raise SystemExit("entry text exceeds 200 characters")
    if "\n" in text or text != ENTRY:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Grader reads outputs as another user: readable by everyone.
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
