"""The One-Liner Room: Funniest Programmer Joke.

Writes a single original programmer joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the kit sets it).
Python 3.13 standard library only; deterministic; exits 0.
"""

import os
import sys

JOKE = "I fixed the bug in five minutes, then spent three hours in standup explaining why it took all week."

MAX_JOKE_CHARS = 140


def validate_joke(text: str) -> str:
    """Return the joke unchanged, or raise ValueError if it is unusable.

    A one-liner entry must be non-blank and fit the room's 140-character
    limit; anything else is a build error, not something to write silently.
    """
    if not text or not text.strip():
        raise ValueError("joke must not be blank")
    if len(text) > MAX_JOKE_CHARS:
        raise ValueError(
            f"joke is {len(text)} characters, over the {MAX_JOKE_CHARS} limit"
        )
    return text


def resolve_output_dir() -> str:
    """Resolve where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out_dir


def main() -> int:
    try:
        joke = validate_joke(JOKE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
