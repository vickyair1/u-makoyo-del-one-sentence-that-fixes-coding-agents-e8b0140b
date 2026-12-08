"""One Sentence That Fixes Coding Agents: writes the entry text to /output/entry.txt."""

import os

TEXT = "Reproduce the failure, confirm each signature in the installed source, re-run the failing command and quote the passing line; never say done—unrun is UNVERIFIED."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
