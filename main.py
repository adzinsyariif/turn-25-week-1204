#!/usr/bin/env python3
"""Write one line: how to turn $25 into more in 7 days."""
import os
from pathlib import Path

ENTRY = (
    "Day1: $14 window kit (squeegee,bucket,soap)+$11 flyers; knock 60 doors "
    "offering 30-min $30 ground-floor wash, book 5 by Day5=$150; "
    "if <2 by Day2, cut to $20 +$10 bin scrub."
)


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not out_dir.is_absolute():
        out_dir = script_dir / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
