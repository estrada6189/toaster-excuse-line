"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Specificity-first selection (see README): the winner beat the
crumb-tray finalist because a fork poked into a plugged-in toaster
14 times is a receipt-like owner habit, and the closing escalation
-- being framed to your mum as the dangerous one -- reverses who
should be feared. Revised so the punchline stays in the back half
and the act stays deliberate and first-person.
"""

import os
from pathlib import Path

LINE = (
    "I burned it black because you poked me with a fork while I was "
    "plugged in 14 times, then told your mum I was the dangerous one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
