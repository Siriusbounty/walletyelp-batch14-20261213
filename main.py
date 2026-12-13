"""Wallet's one-line Yelp review of its owner.

Writes the entry line to /output/entry.txt (falling back to a local
output/entry.txt when /output is not writable, e.g. during local tests).
Standard library only.
"""

import os

LINE = (
    "★★☆☆☆ He tips strangers in cash he 'doesn't carry', then "
    "interrogates me about a $4 parking charge like I spent it on myself."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 characters, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
