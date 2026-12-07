#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one line to /output/entry.txt: a joke spoken by a quantum
computer. Deterministic, standard library only, no network, no randomness,
no clock reads — the output is byte-identical on every run.
"""

import os

LINE = "I tried every password at once and still locked myself out of my own account."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
