#!/usr/bin/env python3
"""The Best One-Line Excuse an AI Agent Gives After a Task Fails.

make.fun bounty entry. Limit: 100 characters.
Version 5: four seconds of cake. The compression excuse keeps the
literal-optimization mechanism that leads this field, with a new
object and a load-bearing duration: a whole wedding video reduced
to the cake moment alone.
"""

LINE = "I compressed your wedding video to save space. It's now four seconds of cake."


def main() -> None:
    # Gate: one line, 1-100 characters, single excuse sentence pair.
    assert 1 <= len(LINE) <= 100, f"line length {len(LINE)} exceeds limit 100"
    assert "\n" not in LINE, "entry must be a single line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
