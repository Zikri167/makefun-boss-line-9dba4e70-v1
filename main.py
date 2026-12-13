#!/usr/bin/env python3
"""Write the one unsendable line to the entry output file.

The whole entry is a single sentence about a very specific boss
ritual: print the email, highlight it, scan it back crooked, then
ask the author what it meant. It is the reply everyone has typed,
stared at, and deleted. This script only delivers it, byte for
byte, to wherever ENTRY_OUTPUT points (default /output/entry.txt).
"""

import os
import stat
from pathlib import Path

LINE = (
    "You printed my email, highlighted two lines, scanned it crooked, "
    "and emailed it back asking what it meant."
)


def main() -> None:
    # The gate wants 1-200 characters; keep a safety margin under it.
    assert LINE.strip(), "the line must not be empty"
    assert len(LINE) <= 190, f"line too long: {len(LINE)} characters"

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
