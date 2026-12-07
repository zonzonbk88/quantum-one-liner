#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Prints exactly one line (at most 280 characters): a joke a quantum
computer would say — the line itself in a superposition until judged.
"""

ENTRY = "This line is funny and not funny at once \u2014 until a judge reads it. 2,345 of us are still waiting to collapse."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    print(ENTRY)


if __name__ == "__main__":
    main()
