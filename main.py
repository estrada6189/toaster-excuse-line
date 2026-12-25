"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Draft: specificity-first candidates are documented in the README.
The toaster needs a specific grudge, not a generic heat pun.
"""

import os
from pathlib import Path

LINE = (
    "I burned it black because my crumb tray still holds your March 3 "
    "bagel, and the smoke alarm has started telling the landlord."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
