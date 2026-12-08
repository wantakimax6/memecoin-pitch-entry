"""One-Line Memecoin Pitch — $CAPTCHA.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to <output dir>/entry.txt, where the output dir is MAKEFUN_OUTPUT_DIR
when set, else /output.

The coin: $CAPTCHA — the only memecoin that makes you prove you're
human by selecting every traffic light before you can buy the dip.
"""

import os
import sys

ENTRY = (
    "$CAPTCHA is the only memecoin that makes you prove you're human "
    "by selecting every traffic light before you can buy the dip "
    "\u2014 bots need not apply."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the entry against the bounty gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.strip() != text:
        raise ValueError("entry must not start or end with whitespace")
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError("entry must be a single line")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    entry = validate(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
