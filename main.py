#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes a single original game pitch (<=140 characters) to /output/entry.txt.
The pitch: UNDO — you play as the game's own Undo button. Every rewind
costs a memory, and the final boss is everything you forgot. The hook is
concrete (rewind a mistake), original (you ARE the UI button), and clear
in one read: mechanic, cost, and villain in a single sentence.
"""

import os

PITCH = (
    "UNDO: you are the game's Undo button \u2014 rewind any mistake, "
    "but each rewind erases a memory, and the final boss is "
    "everything you forgot."
)


def main(out_dir: str | None = None) -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 140, f"pitch is {len(text)} chars, must be 1-140"
    assert text.strip() == text and "\n" not in text, "pitch must be one line"
    # MAKEFUN_OUTPUT_DIR exists only so the entry can be tested locally
    # without touching the shared /output mount; the sandbox always uses
    # /output when it exists.
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
