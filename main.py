#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human trying
to prove they are not a robot, to /output/entry.txt.

Standard library only. No network, no input files, no randomness:
the same line is produced on every run.
"""

import os

LINE = (
    "Please select all squares with a bicycle. "
    "There is no bicycle. There never was one. "
    "I simply enjoy watching you try."
)


def main() -> None:
    # The gate allows 1 to 200 characters of non-blank UTF-8 text.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip() == LINE, "entry line must not have outer whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
