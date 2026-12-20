#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to /output/entry.txt.

The joke is a long-held grudge: the fridge remembers being
defrosted with a hair dryer years ago, never got an apology,
and now the frozen peas do the remembering and gossip about
it to everything new that moves in. A specific old injury
beats a stock line about being opened too often.
"""
import os
import pathlib

GRUDGE = "2 AM, and I still remember the hair-dryer defrost of 2021."
NO_APOLOGY = "You never apologized."
# "Every tenant" lands harder than plain gossip: the food that
# lives in the fridge hears the story when it moves in.
PEAS = "The peas remember too, and they gossip to every tenant."


def build_entry() -> str:
    # Three beats: the hour and the old injury, the missing
    # apology, and the peas as the fridge's gossiping archive.
    line = f"{GRUDGE} {NO_APOLOGY} {PEAS}"
    assert "\n" not in line
    assert line.strip() == line and line.strip()
    assert 1 <= len(line) <= 139, len(line)
    return line


def main() -> None:
    entry = build_entry()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The gate reads UTF-8 text of 1 to 139 characters from
    # /output/entry.txt; no trailing newline, so the file is
    # exactly the one complaint and nothing else.
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
