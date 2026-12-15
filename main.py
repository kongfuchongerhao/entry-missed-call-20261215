"""Missed the 9 AM call: one-line excuse entry.

Writes the single line to /output/entry.txt and echoes it to stdout.
"""
import os

LINE = (
    "My 9 a.m. alarm went off, my dream hit snooze, "
    "and I woke up as the missed call."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
