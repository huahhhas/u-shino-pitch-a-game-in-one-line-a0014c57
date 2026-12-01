#!/usr/bin/env python3
"""Pitch a Game in One Line — Tidewidow.

Writes one original game pitch (130 characters) to /output/entry.txt
and prints the same line to stdout. Python 3 standard library only.
"""
import os

PITCH = (
    "Tidewidow: a lighthouse keeper trades her memories to the sea "
    "\u2014 every wave buys back a villager, until she forgets why she stayed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
