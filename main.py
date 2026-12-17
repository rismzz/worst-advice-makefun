#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed (program/v1).

Writes a single line (1-140 chars) to /output/entry.txt.
"""
import os

# Revised for specificity + end punch: quoted advice, 2 a.m. timing,
# and the subject line as the damage reveal (124 chars).
LINE = "My roommate said 'send the angry email now, you'll feel better' — I did, to my boss at 2 a.m., subject: 'per my last straw.'"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
