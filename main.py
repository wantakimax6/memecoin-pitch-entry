"""One-Line Memecoin Pitch — $CAPTCHA.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to <output dir>/entry.txt, where the output dir is MAKEFUN_OUTPUT_DIR
when set, else /output.

The coin: $CAPTCHA — the only memecoin that makes you prove you're
human by selecting every traffic light before you can buy the dip.

Gate (checked by validate() before anything is written):
  * 1-160 characters, exactly one line
  * not blank, and no leading or trailing whitespace

Output contract: entry.txt holds the pitch plus one trailing
newline, UTF-8 encoded. A failed gate exits non-zero and writes
nothing, so a bad pitch can never land as a half-written entry.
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
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class EntryError(ValueError):
    """Raised when the pitch fails the bounty gate."""


def validate(text):
    """Check the entry against the bounty gate before writing it.

    The gate: 1-160 characters, exactly one line, and neither blank
    nor padded with leading or trailing whitespace.
    """
    if not isinstance(text, str):
        raise EntryError(
            "entry must be text, got %s" % type(text).__name__
        )
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise EntryError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise EntryError("entry must not be only whitespace")
    if text.strip() != text:
        raise EntryError("entry must not start or end with whitespace")
    line_count = len(text.splitlines())
    if line_count != 1:
        raise EntryError(
            "entry must be a single line, got %d lines" % line_count
        )
    return text


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(text, out_dir):
    """Validate the pitch and write it (plus a trailing newline).

    Returns the (path, entry) pair so callers can report what landed.
    """
    entry = validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return path, entry


def main(argv=None):
    try:
        path, entry = write_entry(ENTRY, output_dir())
    except EntryError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
