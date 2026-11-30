"""The One-Liner Room: Funniest Programmer Joke.

Writes a single original programmer joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the kit sets it).
Python 3.13 standard library only; deterministic; exits 0.
"""

import os

JOKE = "I fixed the bug in five minutes, then spent three hours in standup explaining why it took all week."

assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} characters"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
