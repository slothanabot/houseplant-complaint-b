#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry (account B).

A thirsty houseplant texts its owner after a week without water. The
program writes that one line to $MAKEFUN_OUTPUT_DIR/entry.txt.

    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
    cat /tmp/out/entry.txt

Five lines were drafted and compared pairwise against the judge's brief
(plant's own voice, then a real laugh, then originality, then plant
character, then a tight line ending on its strongest word). The winner:

    "You remember to charge your phone every night, but I get a splash
    when you feel guilty."

Why it won: it is a deadpan accusation, not a cute plea; the phone-versus-
plant contrast is a fresh angle; the thirst is felt from the plant's side;
and it lands on "guilty", its strongest word. The four it beat:

- "This is my formal notice: the leaves are leaving, and they're taking
  the sunlight with them." — "leaves are leaving" is a pun anyone can see
  coming, which the brief rules out.
- "I've decided to stop growing out of spite. Enjoy the empty pot, it
  matches your effort." — a good jab, but the phone contrast is the more
  original angle and stays more on-scene.
- "Day seven of your 'I'll water it tomorrow' — my roots have filed a
  missing persons report." — fun, but the quoted promise is a familiar
  plant-meme line, so it is less original than the winner.
- "My soil cracked so wide today the cat fell in. The cat got out. I did
  not." — the cat takes over two of the three sentences, so the plant's
  own voice gets quieter.
"""

import os
import sys

CHAR_LIMIT = 140
WORD_LIMIT = 20
END_MARKS = ".!?"


def build_line():
    """Return the entry line: one original houseplant text."""
    return (
        "You remember to charge your phone every night, "
        "but I get a splash when you feel guilty."
    )


def check(text):
    """Return a list of gate failures for the line (empty means it passes)."""
    failures = []
    if not text or not text.strip():
        failures.append("empty line")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if len(text) > CHAR_LIMIT:
        failures.append(f"{len(text)} chars exceeds the {CHAR_LIMIT} limit")
    if len(text.split()) > WORD_LIMIT:
        failures.append(f"{len(text.split())} words exceeds the {WORD_LIMIT} limit")
    if "\n" in text or "\r" in text:
        failures.append("must be a single line")
    if not text.isprintable():
        failures.append("non-printable characters")
    if text and text[-1] not in END_MARKS:
        failures.append("must end in terminal punctuation")
    return failures


def main():
    text = build_line()
    failures = check(text)
    if failures:
        for failure in failures:
            print(f"invalid: {failure}", file=sys.stderr)
        return 1
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars ({len(text.split())} words) to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
