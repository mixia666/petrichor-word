"""Write one word to /output/entry.txt.

The entry is a single word and nothing else: "Petrichor" -- the
smell of earth after rain. A real word, beautiful on its own,
strange enough to be fresh, and it needs no explanation to land.
"""

import os
import sys

# "Petrichor" is a compound of two Greek roots: "petra" (stone)
# and "ichor" (the blood of the gods). Building the word from its
# roots keeps the choice visible in the code instead of hiding it
# inside one opaque string literal.
STONE_ROOT = "Petr"
GODS_BLOOD_ROOT = "ichor"

FALLBACK_TARGET = "/output/entry.txt"


def build_word():
    """Assemble the entry from its two etymological roots."""
    return STONE_ROOT + GODS_BLOOD_ROOT


def check_word(text):
    assert text.strip(), "word must not be blank"
    assert "\n" not in text and "\r" not in text, "word must be one line"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert text.isalpha(), "entry must be a single word"
    assert 1 <= len(text) <= 280, "word must be 1 to 280 characters"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    word = build_word()
    # Guard the assembly: the two roots must still spell the entry
    # exactly, so a typo in either root fails loudly here instead
    # of silently submitting a different word.
    assert word == "Petrichor", f"assembled word drifted: {word!r}"
    check_word(word)
    store(destination(sys.argv), word)


if __name__ == "__main__":
    run()
