#!/usr/bin/env python3
"""Write one GPS joke line to entry.txt in the make.fun output directory."""

import os

LINE = (
    "Continue straight for 2.4 miles. I have no idea where you are, "
    "but giving you an exact distance makes it sound like I do."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(output_path)
    print(LINE)


if __name__ == "__main__":
    main()
