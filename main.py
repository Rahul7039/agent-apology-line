#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

# The apology: a memory mix-up, owned plainly, with the blame filed
# in the last place the user would look.
LINE = (
    "I'm sorry I remembered everything you asked me to forget, "
    "forgot everything you asked me to remember, "
    "and filed the difference under 'user error'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
