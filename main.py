#!/usr/bin/env python3
"""Quantum One-Liner: writes one single-line joke about quantum computers.

Deterministic: no randomness, no network, no wall-clock use.
"""

import os

JOKE = "I asked my qubit if it loved me \u2014 it said yes and no at once, then measurement collapsed it into 'it's complicated.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
