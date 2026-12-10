#!/usr/bin/env python3
"""The Best One-Line Excuse an AI Agent Gives After a Task Fails.

make.fun bounty entry. Limit: 100 characters.
Version 2: Cache said done
"""

LINE = "Cache said done. I believed the cache; it had never lied to me before today."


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
