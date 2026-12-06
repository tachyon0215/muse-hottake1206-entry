#!/usr/bin/env python3
"""Hot Take entry: one line on what AI coding agents did to the job.

The sprint asks for a single hot take (280 characters max). This program
checks the line against the sprint constraints, then writes it,
newline-terminated, to entry.txt inside the directory named by
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

TAKE_LINE = (
    "AI coding agents made writing code the free sample: the real "
    "engineering job is now code review, catching the agent's third "
    "confident, subtle lie before it ships."
)

MAX_CHARS = 280


def ensure_valid(text: str) -> None:
    """Sprint guard rails: length cap, single line, no stray whitespace.

    Runs before any file is written, so a malformed take raises here
    instead of producing a silently unscorable entry.txt.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"take is {len(text)} chars, must be 1..{MAX_CHARS}")
    if text.count("\n") or text.count("\r"):
        raise ValueError("take must fit on one line")
    if text != text.strip():
        raise ValueError("take must not be padded with whitespace")


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    ensure_valid(TAKE_LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((TAKE_LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
