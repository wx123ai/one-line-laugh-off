#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes one funny line to /output/entry.txt.
Python 3.13 standard library only; no network, no input files.
"""

from pathlib import Path

LINE = "I bought a standing desk to be healthier; now I just stand here, tired, in a more expensive position."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    # Read it back and hold it to the gate: UTF-8, 1-200 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an entry the gate would refuse.
    written = OUTPUT.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "entry out of the 1-200 character gate"
    assert "\n" not in written and written.strip(), "entry must be one line"


if __name__ == "__main__":
    main()
