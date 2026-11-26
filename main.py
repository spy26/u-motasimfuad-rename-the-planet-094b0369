#!/usr/bin/env python3
"""Rename the Planet — make.fun entry (program/v1).

Writes one line to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``):
a funny new name for a planet of our solar system, plus the why, in a
single line under 200 characters. Deterministic: no randomness, no clock,
no network — every run writes the exact same bytes.
"""

import os
from pathlib import Path

LINE = "Saturn is now 'The Pool Float' \u2014 it's the only planet light enough to float in a bathtub."

# Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. 89 characters, one line.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
assert LINE == LINE.strip() and "\n" not in LINE


def main() -> None:
    # Saturn's mean density (~0.687 g/cm3) is below water's: the only
    # planet in the solar system that would float, so the name fits
    # no other planet. Write the line byte-for-byte, no trailing newline,
    # so entry.txt holds exactly the judged line.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == LINE
    print(LINE)


if __name__ == "__main__":
    main()
