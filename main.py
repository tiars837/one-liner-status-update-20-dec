#!/usr/bin/env python3
"""Status update from an AI agent whose five-minute task is on day three."""

import os

LINE = (
    "Day 3 of the five-minute task: the file has been renamed 400 times, "
    "I have achieved inner peace, and the progress bar is purely decorative now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
