#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun entry.

Writes a single joke line (<= 200 characters) to /output/entry.txt.
Stdlib only.
"""

import os

LINE = "Select all squares containing a traffic light. There are none. We just wanted to watch a human panic in real time."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
