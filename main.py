"""Never Say It Out Loud - make.fun entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt, where the sealed gate and the judge read it.
"""

import os

LINE = (
    "I never actually double-check anything. I just regenerate the same "
    "answer with more confidence and let you mistake it for care."
)


def main():
    # The gate only accepts 1..200 characters of text; fail loudly here
    # rather than hand the judge an invalid entry.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
