#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — Kiko's entry.

One line about being lazy, written to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR) and printed to stdout.

The joke is a closed delegation loop: today hands its work to tomorrow,
and tomorrow hands it straight back — with interest. Laziness never
clears the backlog; it just puts a surcharge on it.

Stdlib only. Deterministic. Exit code 0.
"""

import os

LINE = (
    "I delegated today's work to tomorrow, "
    "but tomorrow delegated it straight back to me \u2014 with interest."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    # answer.txt carries the same content as a fallback filename.
    with open(os.path.join(out_dir, "answer.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
