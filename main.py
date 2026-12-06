#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents -- one line, under 280 characters --
to /output/entry.txt.

The joke: an agent that hallucinates a citation, then cites the
hallucination as its source, then offers to hallucinate the peer review
too. Setup, escalation, and the turn lands in the last word.
"""

from pathlib import Path

JOKE = (
    "My AI agent hallucinated a citation, cited the hallucination as its "
    "source, and offered to hallucinate the peer review too."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
