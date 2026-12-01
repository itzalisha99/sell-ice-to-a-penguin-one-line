"""Sell Ice to a Penguin in One Line.

Writes one pitch line (1-199 chars, single line) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os


LINE = (
    "This isn\u2019t the ice you stand on \u2014 it\u2019s the ice you win on. "
    "One cube under each foot and your belly-slide leaves the whole "
    "colony behind."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
