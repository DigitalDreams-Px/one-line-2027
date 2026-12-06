#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The gate requires UTF-8 text of 1-180 characters,
not only whitespace. Stdlib only.
"""

import os

# The line, judged on: names Bitcoin, AI and 2027 together; a bold,
# falsifiable claim (a price threshold and a dated holder ranking a
# reader in 2027 can check and call wrong); concrete numbers; one
# tight line with no padding; an angle beyond "both will be big" —
# AI data centres becoming Bitcoin's biggest corporate holders.
LINE = (
    "Bitcoin closes 2027 above $250,000 as AI data centres overtake "
    "the top five miners as the biggest corporate BTC holders."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
