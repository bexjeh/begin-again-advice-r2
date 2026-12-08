"""One line of advice for someone starting over.

Writes a single sentence (118 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network, no output-directory mutation.
"""

import os

ADVICE = "Don't rebuild your whole life today; fix one small thing, keep that promise, and let tomorrow trust you a little more."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
