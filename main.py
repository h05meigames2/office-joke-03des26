#!/usr/bin/env python3
"""One-line office joke entry for make.fun's One-Line Office Joke Laugh-Off.

Writes exactly one original one-line joke about office life to
/output/entry.txt. Deterministic: stdlib only, no network, no randomness.
"""

import os

JOKE = (
    "Our manager rescheduled the deadline meeting to explain "
    "why the deadline meeting keeps missing its own deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
