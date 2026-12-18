#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work".

The whole entry is one line: an employee explains to their boss why
they are late. The elevator stopped between floors, the only other
passenger was a mime, and the escape somehow ended with a wedding
obligation. The excuse is sayable to a boss in one breath, the image
is concrete, and the punchline ("his best man") lands in the final
words instead of trailing off.

Pure Python standard library (os and sys only), no network. Running
this file validates the line, then writes it to /output/entry.txt as
UTF-8. The output is deterministic: every run writes the same line.
"""

import os
import sys

ENTRY = (
    "My elevator stopped between floors with a mime, and by the time "
    "we got out, I'd somehow agreed to be his best man."
)

# Bounty limit: one line, at most 160 characters. The kit gate allows
# 1-500 non-whitespace UTF-8 characters in /output/entry.txt; this
# entry stays inside the stricter bounty limit.
MAX_CHARACTERS = 160

# Details the joke cannot lose: the stuck elevator sets the scene,
# the mime is the absurd companion, and "best man" is the twist that
# turns a delay into a commitment.
REQUIRED_DETAILS = ("elevator", "between floors", "mime", "best man")

OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Raise ValueError unless the entry obeys every bounty rule."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must use single spaces between words")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters, limit is %d"
            % (len(entry), MAX_CHARACTERS)
        )
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    for detail in REQUIRED_DETAILS:
        if detail not in entry:
            raise ValueError("entry is missing detail: %r" % detail)


def main():
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write to a sibling temp file, then rename over the target, so
    # /output/entry.txt is never left half-written if the run dies.
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(temp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
