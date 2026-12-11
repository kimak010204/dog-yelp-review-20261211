#!/usr/bin/env python3
"""Write a one-line Yelp-style review of living with a human, from the dog."""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 He tells guests I'm 'not allowed on the couch,' "
    "then lifts the blanket for me at 9:40 when they leave. "
    "Rules are theatre. The warm spot is real."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Guard the campaign contract: exactly one line, 1-199 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 199, len(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
