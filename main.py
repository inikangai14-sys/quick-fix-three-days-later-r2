#!/usr/bin/env python3
"""Write the one-line status entry to the make.fun output directory."""

import os
from pathlib import Path

STATUS = (
    "Quick fix shipped! 🎉 Five minutes became three days, password reset "
    "works again, and Dave from Support changed his name to match his new "
    "password. Welcome, Xq7!mP2."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    # MAKEFUN_INPUT_DIR is accepted by the harness contract; this entry
    # needs no input files.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STATUS, encoding="utf-8")


if __name__ == "__main__":
    main()
