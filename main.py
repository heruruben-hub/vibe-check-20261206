#!/usr/bin/env python3
"""Write the Vibe Check entry line to /output/entry.txt."""

import os

LINE = (
    "My codebase vibes like a junk drawer that somehow boots: "
    "utils2.py runs the show, config_final_FINAL.py holds the secrets, "
    "and one comment just says 'do not ask.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
