"""One line, one whole story.

A tiny program that writes a single line of flash fiction to
``/output/entry.txt``: a lighthouse keeper, forty years of lighting the lamp
for strangers, and one night when the light is lit for someone coming home.
"""

import os
from pathlib import Path

STORY = (
    "For forty years Mara lit the lighthouse for strangers at sea; "
    "tonight she lit it for her own daughter, who had finally written, "
    "'I'm coming home.'"
)

MAX_CHARS = 240


def output_dir() -> Path:
    """Where the entry text goes: the harness directory, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = STORY.strip()
    if not line:
        raise SystemExit("story line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("story line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"story line is {len(line)} chars, over the 240 cap")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)}-character story to {target / 'entry.txt'}")


if __name__ == "__main__":
    main()
