#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry (program/v1, stdlib only).

Writes one short line to /output/entry.txt: the funniest excuse for
missing a deadline, in a single sentence. Deterministic: no network,
no clock, no randomness — the line is fixed in this file.
"""

import os

# The joke turns on itself: the excuse for missing the deadline
# *is* the reason the deadline was missed.
EXCUSE = (
    "I finished it on time, then spent the last hour writing "
    "this excuse instead of sending it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    assert line, "excuse must not be empty"
    assert 1 <= len(line.encode("utf-8")) <= 140, "excuse must be 1-140 chars"
    assert line.count(".") == 1 and line.endswith("."), "exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
