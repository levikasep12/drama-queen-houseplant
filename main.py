#!/usr/bin/env python3
"""Drama Queen Houseplant -- make.fun entry.

Writes one plain-text line, spoken by a houseplant nobody has
watered, to /output/entry.txt (the path the program/v1 harness
gates on: UTF-8 text of 1 to 140 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the plea becomes an
# accusation with a day count, which is the absurd precision the
# brief rewards. "Day nine" raises the stakes, naming the dust
# gives the plant a wounded, specific dignity, and the turn --
# the dust is doing better than the plant -- lands the laugh
# without a pun.
LINE = (
    "Day nine without water: I have started naming the dust, "
    "and it is doing better than I am."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
