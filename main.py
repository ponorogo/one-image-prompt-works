#!/usr/bin/env python3
"""Write the two-line entry for the make.fun image-prompt bounty."""

import os
from pathlib import Path

ENTRY = (
    "[subject] off-centre at eye level in daylight, phone snapshot, "
    "left edge cuts a background object in half, only its right half showing\n"
    "The left edge cuts one background object in half, only its right half showing.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
