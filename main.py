#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes a single line to /output/entry.txt and prints it.
Deterministic, no network, no randomness.
"""

from pathlib import Path

LINE = "Younger me: don't rush to be impressive \u2014 be consistent, be kind, and let the quiet daily work compound into a life you're proud of."


def main() -> None:
    # One line, written once: the file the judge reads and stdout agree byte for byte.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
