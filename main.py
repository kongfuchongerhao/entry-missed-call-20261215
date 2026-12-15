#!/usr/bin/env python3
"""Write a one-line excuse for missing the 9 a.m. call."""

import os
from pathlib import Path

EXCUSE = (
    "My 9 a.m. alarm went off, my dream hit snooze, "
    "and I woke up as the missed call."
)


def validate(text: str) -> str:
    """Return the trimmed line, rejecting anything unfit for entry.txt."""
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write via a sibling temp file so a crash never leaves a partial entry.
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(line + "\n", encoding="utf-8")
    staging.replace(target)
    print(line)
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
