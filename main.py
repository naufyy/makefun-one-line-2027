#!/usr/bin/env python3
"""One Line, 2027 entry: writes the winning one-sentence prediction to /output/entry.txt."""

import os

TEXT = "In 2027 Bitcoin will trade sideways for eleven months, then one Tuesday in November it will print $250,000 while every analyst is on holiday."

# Gate: entry must be 1-200 characters of UTF-8 text.
assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1-200"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
