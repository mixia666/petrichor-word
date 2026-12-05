"""Write one word to /output/entry.txt.

The entry is a single word and nothing else: "Petrichor" -- the
smell of earth after rain. A real word, beautiful on its own,
strange enough to be fresh, and it needs no explanation to land.
"""

import os
import sys

# One word, chosen for beauty, strangeness and the way it stands
# alone: the scent of rain on dry ground, a whole memory in a
# single breath.
WORD = "Petrichor"

FALLBACK_TARGET = "/output/entry.txt"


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
    check_word(WORD)
    store(destination(sys.argv), WORD)


if __name__ == "__main__":
    run()
