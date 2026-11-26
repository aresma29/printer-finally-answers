#!/usr/bin/env python3
"""Print the printer's comeback stored in entry.txt, byte for byte."""

from pathlib import Path


def main() -> int:
    # Resolve beside this script, not from the caller's cwd.
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    line = entry_path.read_text(encoding="utf-8").strip("\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
