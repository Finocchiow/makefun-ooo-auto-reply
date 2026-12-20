#!/usr/bin/env python3
"""One-line out-of-office auto-reply entry.

Writes the single reply line (under 200 characters) to
/output/entry.txt and prints it. Standard library only, deterministic.
"""
import os

LINE = (
    "I'm out of office until Monday. For anything urgent, please "
    "contact my houseplant: it has full authority, better "
    "availability, and has never once scheduled a meeting."
)


def main() -> None:
    assert len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
