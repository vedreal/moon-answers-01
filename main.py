#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line, in the voice of the Moon replying at last to the wishes,
howls and late-night promises of everyone staring up at it, to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 240
characters, not only white space; this program validates exactly that
gate before writing.

The line was picked from 10 fresh candidates written for this entry. The
other nine were: the Moon never getting a night off; wishes about people
staring at someone else; being blamed for bad decisions ("I am a rock. A
shiny rock."); teenagers promising forever under its light ("It never
lasts. I do."); wishes already granted to someone else; phone photos of
the Moon; never once being wished a good evening; being blamed for moods
("Take it up with the ocean."); and the answer always being no, but the
howling was liked. The chosen line won on the judge's criteria: it answers
the wishes directly, the badness is the joke (the Moon refuses to help and
outsources the tides), and the punchline lands on the last word.
"""

import os

# The entry: the Moon answers back. Picked from 10 fresh candidates as the
# funniest by the judge's criteria — it answers the wishes directly, the
# joke is the Moon's weary refusal, and the punchline lands on the last word.
ENTRY = (
    "Yes, I heard you. No, I am not doing anything about it. "
    "I am the Moon. I do not even move the tides myself \u2014 I outsource."
)

GATE_MIN = 1
GATE_MAX = 240


def validate(text):
    """Check the sealed gate: 1-240 chars of UTF-8 text, not only whitespace."""
    text.encode("utf-8")
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires "
            f"{GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
