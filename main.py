"""One-Liner Open: The Funniest AI Agent Joke.

Deterministic, no network, no randomness, no clock. Writes a single
one-line joke about AI agents to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to /output/entry.txt when the variable is unset).
"""

import os

# Fixed text: tournament champion v16r2, panel LAYAK R2.
JOKE = (
    "I pasted the error message 17 times and my agent still asked me to "
    "paste the error message, then summarized the error I pasted as "
    "'an error message the user has not yet provided.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
