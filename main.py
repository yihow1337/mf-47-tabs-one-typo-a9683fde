#!/usr/bin/env python3
"""Write the entry line for the "47 Tabs, One Typo" bounty.

The artifact is a single line of UTF-8 text (1-200 characters) written to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt. The text
lives in entry.txt next to this file so the repo shows the joke in plain
sight; it is read and re-emitted verbatim, so every run writes equal bytes.
"""

import os
import pathlib

LINE = (
    "Tabs 1-46 confirmed that 'recieve' is misspelled; tab 47 is a petition "
    "to amend English, because the file is in production and English is not."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)

    source = pathlib.Path(__file__).with_name("entry.txt")
    text = source.read_text(encoding="utf-8").strip() if source.exists() else LINE

    out_dir.joinpath("entry.txt").write_bytes(text.encode("utf-8"))
    print(text)


if __name__ == "__main__":
    main()
