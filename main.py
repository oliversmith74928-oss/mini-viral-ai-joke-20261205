"""Viral AI One-Line Jokes — one original one-line joke.

Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; deterministic; no clock, no randomness,
no network.
"""
import os

JOKE = "I asked an AI to tell me a joke, so it read my search history out loud."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
