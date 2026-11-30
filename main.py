"""One-Line Language Roast: a single-line roast of COBOL.

The program writes exactly one line of at most 160 characters to
entry.txt inside the output directory, as the competition requires.
"""

import os


LINE = (
    "COBOL is 65 years old, still processes your paycheck, and the only "
    "people who can read it retired years ago \u2014 job security through "
    "unreadability."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("roast line must be a single line")
    if not 1 <= len(text) <= 160:
        raise SystemExit("roast line must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
