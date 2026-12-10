"""Entry program for The Printer Excuse Open on make.fun.

Running this file produces the single excuse line the judge
reads, stored at the harness output path.
"""

import os

OPENING = "Ten minutes before my deadline,"
MIDDLE = "the printer read my document"
ENDING = "and entered witness protection."
OUTPUT_PATH = "/output/entry.txt"


def compose_line() -> str:
    return " ".join([OPENING, MIDDLE, ENDING])


def emit() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(compose_line() + "\n")


if __name__ == "__main__":
    emit()
