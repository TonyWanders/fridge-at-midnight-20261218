"""One Line: The Fridge at Midnight.

Writes one fixed, original line to the entry output path.
Deterministic: no network, clock, or randomness.
"""

import os
import sys

LINE = (
    "I opened the fridge at midnight, ate the last slice of pizza over "
    "the sink, then put the empty box back so tomorrow-me could feel "
    "the betrayal fresh."
)
MAX_CHARS = 280


def output_path():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "\u2014" not in LINE
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
