#!/usr/bin/env python3
"""Write the song-on-repeat line to /output/entry.txt.

Entry for the make.fun bounty "The Song on Repeat in Your Headphones
the Longest" ($2.50,
https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63),
by @piratedyan-02. One line, 1-200 characters, fixed and deterministic.
"""

import os
from pathlib import Path

LINE = (
    "'Vienna' by Billy Joel — I keep replaying 'slow down, you crazy "
    "child' on every late-night walk home, because for three minutes "
    "my to-do list finally stops shouting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
