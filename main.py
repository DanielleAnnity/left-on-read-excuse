"""Left on read, one sentence: the excuse, written to /output/entry.txt.

Set OUTPUT_DIR to send it to another folder when running locally.
"""

import os
import pathlib

SENTENCE = (
    "Sorry, I screenshotted your text to the group chat for advice, "
    "and they're still arguing over whether your smiley was friendly or a threat."
)
GATE = 240  # the scorer's upper bound in characters
STOCK = ("wifi", "dead phone", "battery", "fell asleep", "in my head")  # the brief's worn-out excuses


def shareable(text: str) -> bool:
    """No links, handles or line breaks, and under the gate: the brief's 'clean and shareable'."""
    banned = ("http", "www.", "@", "\n")
    one_sentence = text.count(". ") == 0 and text.endswith(".")
    fresh = not any(stock in text.lower() for stock in STOCK)
    return not any(token in text for token in banned) and one_sentence and fresh and 0 < len(text) <= GATE


def emit() -> pathlib.Path:
    if not shareable(SENTENCE):
        raise ValueError("sentence carries a link, handle or line break, or is too long")
    home = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    home.mkdir(parents=True, exist_ok=True)
    path = home / "entry.txt"
    path.write_bytes(SENTENCE.encode("utf-8"))
    return path


if __name__ == "__main__":
    emit()
