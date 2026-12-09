#!/usr/bin/env python3
"""Best Excuse Wins — a one-line excuse, written instead of the work.

The joke is the excuse itself: the work was finished on time, and the
hour that followed went into writing this excuse instead of sending it.
That is the whole entry — no setup, no punchline after the fact, just the
confession doing the work of the excuse.

The program is deterministic: no randomness, no clock, no network.
It writes exactly one sentence to /output/entry.txt.
"""

import os

EXCUSE = (
    "I finished it on time, then spent the last hour "
    "writing this excuse instead of sending it."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 180


def build_line() -> str:
    """Return the excuse line, stripped of any stray whitespace."""
    return EXCUSE.strip()


def validate(line: str) -> None:
    """Enforce the competition gates: 1-180 chars, one line, one sentence."""
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"line length {len(line)} outside {MIN_LEN}-{MAX_LEN}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    line = build_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
