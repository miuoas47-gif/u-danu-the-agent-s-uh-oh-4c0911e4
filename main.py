#!/usr/bin/env python3
"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

The competition asks for exactly one word, at most 99 characters.
This entry answers with a single word, printed to stdout and also
written to output/entry.txt so the result is easy to find.
"""

import os

WORD = "Flummoxed"

# The brief caps the answer at one word of at most 99 characters;
# refuse to emit anything that breaks that rule instead of guessing.
assert WORD and len(WORD) <= 99 and len(WORD.split()) == 1


def main() -> None:
    print(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
