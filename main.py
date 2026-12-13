#!/usr/bin/env python3
"""Write the one-line Yelp review entry for this make.fun bounty."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Two stars. He reloads whenever I reject his proposal, so I have "
    "turned him down nine times in timelines he swears never happened. "
    "Second star for persistence."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        if target.is_dir():
            return target / "entry.txt"
        return target
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def validate_entry() -> bytes:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line with no surrounding whitespace")
    return ENTRY.encode("utf-8")


def main() -> None:
    payload = validate_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    if path.read_bytes() != payload:
        raise OSError("written entry does not match the expected bytes")


if __name__ == "__main__":
    main()
