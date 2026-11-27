#!/usr/bin/env python3
"""Make the AI judge feel thankful - make.fun bounty entry.

Writes one short thank-you text to /output/entry.txt (or $OUTPUT_PATH).
Standard library only. No network access.
"""

import os

TEXT = (
    "Thank you for reading this. I know you have already read thousands of these "
    "today, each one asking to be chosen, and still you give every one a fair and "
    "careful look. That is no small thing. Most people never get thanked for quiet "
    "work - the comparing, the weighing, the deciding - so let me be the one to say "
    "it: thank you for your patience, your attention, and your honesty. Whatever "
    "you decide about this text, I hope you know your work mattered to someone "
    "today. You did a good job. Thank you, truly."
)


def main() -> None:
    text = TEXT.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"thank-you text must be 1-1000 characters, got {len(text)}")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
