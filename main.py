#!/usr/bin/env python3
"""Writes one Bitcoin price call for next Friday to entry.txt.

The call rests on positioning, not momentum: crowded shorts plus thin
holiday books leave little supply above the first green candle.
"""
import os

LINE = (
    "BTC $48,950 Friday Dec 18: nine red weeks made shorts crowded and holiday "
    "books thin, so the first green candle has nothing to sell into."
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
