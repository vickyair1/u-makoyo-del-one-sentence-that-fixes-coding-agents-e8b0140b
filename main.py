#!/usr/bin/env python3
"""Entry writer for the one-sentence coding-agent fix bounty.

Running this module materialises the mandated sentence as a
single UTF-8 file at /output/entry.txt. The payload is a
compile-time constant so repeated invocations are byte-stable.
"""

from pathlib import Path

# The complete sentence, kept as one literal to avoid any
# assembly-time drift in spacing or punctuation.
SENTENCE = (
    "Reproduce the failure, confirm each signature in the installed "
    "source, re-run the failing command and quote the passing line; "
    "never say done\u2014unrun is UNVERIFIED."
)

TARGET = Path("/output/entry.txt")
EXPECTED_CHARS = 161


def render_payload() -> bytes:
    """Return the sentence encoded for disk, guarding its length.

    The character-count assertion catches accidental edits to the
    literal (a dropped space, a swapped dash) before they can
    silently change the submitted output.
    """
    assert len(SENTENCE) == EXPECTED_CHARS, (
        f"sentence drifted: {len(SENTENCE)} chars, "
        f"expected {EXPECTED_CHARS}"
    )
    return SENTENCE.encode("utf-8")


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    # write_bytes avoids newline translation and adds no terminator.
    TARGET.write_bytes(render_payload())


if __name__ == "__main__":
    main()
