#!/usr/bin/env python3
"""Text From Dad — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``): the reply a dad sends back to a
message from his kid. The line is checked against the
competition gate before anything is written: 1-160 UTF-8
characters, a single line, not blank. Fixed text, identical
on every run.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Angle chosen: dads do not just read the text, they inspect it.
# The zoomed-in photo, the unsolicited car advice, and the
# rescue-with-a-gas-can ending are all things a real dad types
# without being asked. The crowded angles (thermostat, "ask
# your mother", resting-my-eyes) were avoided on purpose: with
# thousands of entries, the pairwise judge rewards the reply it
# has not already read twenty times.
ENTRY = (
    "Sure. Also I zoomed in on that photo — gas gauge on E. "
    "E doesn't stand for Enough. Fill up before I'm driving "
    "out there with a can."
)

MIN_CHARS = 1
MAX_CHARS = 160


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if "\t" in line or "  " in line:
        found.append("line must use single spaces only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
