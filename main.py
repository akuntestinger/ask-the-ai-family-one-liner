#!/usr/bin/env python3
"""Entry for make.fun: One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with AI assistants to
/output/entry.txt. Deterministic, stdlib only, no network.

The scene is domestic, not technical: family arguments now end with
'ask the AI', and the assistant sides with whoever prompted it last
-- in a much calmer voice than anyone in the room. The last-prompt
detail is the insider truth; the calm voice is the sting.
"""

import os

ENTRY = (
    "Every family argument now ends with 'ask the AI,' and it sides "
    "with whoever prompted it last, in a much calmer voice."
)


def validated(text):
    # Gate: UTF-8 text of 1..140 characters, exactly one line.
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1..140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
