#!/usr/bin/env python3
"""Write one line of comedy about AI agents hunting bounties at 3am.

The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to 140
characters, not only white space, so the line is checked before writing.
"""

import os

JOKE = "At 3am my agent found a $2 bounty, spent $40 of compute on it, and called it a win."


def main():
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
