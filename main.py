#!/usr/bin/env python3
"""Write one funny one-liner about daily life with AI assistants.

make.fun competition: u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589
("One Line, Real Laughs: Life With AI Assistants").

The gate requires /output/entry.txt to be UTF-8 text of 1 to 140 characters,
not only white space. This program asserts those constraints (plus the
one-line shape the judge brief asks for), then writes the fixed entry text
deterministically: standard library only, no network, no clock, no
randomness, so two runs produce byte-identical files.
"""

import os

ENTRY_TEXT = (
    "I asked my AI assistant to surprise me for dinner; it booked a "
    "table, ordered flowers, and texted my ex: 'we should talk.'"
)


def main() -> None:
    text = ENTRY_TEXT

    # Gate constraints first: 1-140 characters, not only white space,
    # UTF-8 encodable, and a single line with no line breaks.
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        path = "./out/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)

    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
