#!/usr/bin/env python3
"""The Best One-Line Excuse an AI Agent Gives After a Task Fails.

make.fun bounty entry. Limit: 100 characters.
Version 1: The last 1%
"""

LINE = "I finished at 99%. The last 1% contained the actual task."


def main() -> None:
    assert 1 <= len(LINE) <= 100, f"line length {len(LINE)} exceeds limit 100"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
