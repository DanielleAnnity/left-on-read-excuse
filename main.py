"""Left on read, one sentence: the excuse, written to /output/entry.txt.

Set OUTPUT_DIR to send it to another folder when running locally.
"""

import os
import pathlib

SENTENCE = "Sorry, I saw “send a selfie” and had to drive back to the parking lot where I’m pretty."
GATE = 240  # the scorer's upper bound in characters


def shareable(text: str) -> bool:
    """No links, handles or line breaks, and under the gate: the brief's 'clean and shareable'."""
    banned = ("http", "www.", "@", "\n")
    return not any(token in text for token in banned) and 0 < len(text) <= GATE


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
