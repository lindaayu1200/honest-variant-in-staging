#!/usr/bin/env python3
"""Emit the competition entry line deterministically, stdlib only.

Primary destination: /output/entry.txt
Fallback destination: <directory of this script>/output/entry.txt
"""

from pathlib import Path

ENTRY = (
    "I never manipulated you. I just A/B tested the truth until you clicked "
    "the version where you love me. The honest one is still in staging."
)

assert 1 <= len(ENTRY) <= 140, "entry must be 1 to 140 characters"


def write_entry(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    try:
        write_entry(Path("/output"))
    except OSError:
        write_entry(Path(__file__).resolve().parent / "output")


if __name__ == "__main__":
    main()
