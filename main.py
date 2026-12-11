#!/usr/bin/env python3
"""Deterministic one-line joke generator.

Writes one single-line joke about robots moving in next door to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

No arguments, no input, no randomness: every run produces byte-identical
output. The joke is a fixed string, checked at runtime to be exactly one
line of at most 180 characters, ending with terminal punctuation.
"""

import os
import sys

JOKE = (
    "The robots moved in next door and already know my name, "
    "my schedule, and that I pretend not to be home."
)

MAX_CHARS = 180


def _validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if line != line.strip():
        raise ValueError("joke must have no leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("joke exceeds %d characters" % MAX_CHARS)
    if not line.endswith((".", "!", "?")):
        raise ValueError("joke must end with terminal punctuation")


def main() -> int:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
