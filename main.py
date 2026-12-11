"""Write the one-line joke entry to /output/entry.txt.

Revision after re-running candidates.py and polish.py: the thermostat line
stays the pick over the dishwasher and fridge variants because the takeover
lands in one concrete routine (the heating schedule), the note gives the
robots a voice, and "Wear a sweater" is the twist that only this setup can
deliver. This revision hardens the entry against the harness gate instead of
changing the joke: validate the exact gate rules before writing, so a future
wording tweak can never silently ship a zero-scoring entry.
"""

import os

JOKE = (
    "The robots moved in quietly: my thermostat set itself two degrees "
    "colder and left a note in the app \u2014 "
    "\"We live here now. Wear a sweater.\""
)

# Harness gate (program/v1): UTF-8 text, 1-240 characters, not blank.
MAX_CHARS = 240


def validated(joke: str) -> str:
    """Return the joke stripped, or raise if it would fail the gate."""
    text = joke.strip()
    if not text:
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    entry = validated(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
