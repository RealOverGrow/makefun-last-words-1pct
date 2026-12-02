#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes the funniest last words of a phone at 1% battery to
/output/entry.txt: a single line, under 200 characters.
"""

import os

LINE = "Tell my charger I loved it. Low-power mode was a lie: " \
       "I wasn't saving battery, I was just dying slower."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
