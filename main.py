"""Laugh Track: The Crypto Trading Joke Contest.

Writes one line about crypto and trading life to /output/entry.txt.
Pure Python standard library; output is byte-identical on repeat runs.
"""

import os
from pathlib import Path

# One-line crypto trading joke (89 characters, within the 1-200 gate):
# a trader buys the dip, the dip keeps dipping, and the punchline lands last.
# Gate check: len(LINE) == 89, single line, valid UTF-8, no trailing newline.
LINE = "I bought the dip. The dip bought a shovel. Now I own a timeshare at the bottom of a hole."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
