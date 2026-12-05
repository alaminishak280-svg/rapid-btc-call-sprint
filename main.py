#!/usr/bin/env python3
"""Rapid BTC Call Sprint - one-line Bitcoin price call.

Writes a single committed sentence calling where Bitcoin goes next
after the drop below $46,000, to /output/entry.txt (or to the path
given as argv[1] for local testing).

Standard library only. No network, no model calls, fully deterministic.
"""

import os
import sys

CALL = (
    "Bitcoin reclaims $50,000 before it touches $40,000: "
    "the $42,000 flush was forced selling into an RSI of 11, "
    "not a broken market."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    # Gate (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1 to 160 characters, not only white space.
    text = CALL
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only white space"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
