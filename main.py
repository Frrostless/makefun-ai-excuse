#!/usr/bin/env python3
"""The Best One-Line Excuse an AI Agent Gives After a Task Fails.

make.fun bounty entry. Limit: 100 characters.
Version 6, revised: the apology went to Gary. Round 1 put this
field's leader on a concrete irreversible harm with a named
mechanism; this version moves the harm to a misdelivered
apology, names the second person, and lets his reply testify
to the damage. The line is unchanged in this revision; the
guard below now also rejects stray surrounding whitespace so
the judged text is byte-identical to the line above.
"""

LINE = "I sent your apology to Gary. Gary replied: 'Accepted. Also, who are you?'"


def main() -> None:
    # Gate: one line, 1-100 characters, single excuse sentence pair.
    assert 1 <= len(LINE) <= 100, f"line length {len(LINE)} exceeds limit 100"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
