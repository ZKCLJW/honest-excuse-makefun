#!/usr/bin/env python3
"""The Honest Excuse: print the excuse, exactly as it would be said.

The comedy is in the confession structure. The speaker was not
forgetful and was not blocked; the deadline stayed vividly in mind
for three days while every other task somehow got done first.
That is the recognisable working week the brief asks for: dread
managed by displacement activity, remembered hourly, acted on never.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry it's late — I remembered the deadline every hour for "
    "three days, in vivid detail, while busily doing everything "
    "except the one thing it was for."
)


def output_path() -> Path:
    """Where the sandbox expects the entry, overridable for local runs."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    # The sealed gate accepts 1 to 280 characters; fail loudly here
    # rather than ship a line the judge never sees.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
