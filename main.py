"""The Funniest Excuse for Being Late to Work — make.fun one-liner entry.

Writes one line (1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late, my cat vomited directly into my only clean shoes at 7:42 "
    "this morning and my backup pair still had rainwater in them from yesterday."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
