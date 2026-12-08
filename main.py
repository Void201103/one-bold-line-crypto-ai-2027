#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, falsifiable prediction about crypto and
AI in 2027 to /output/entry.txt. The prediction is fixed text: the entry
is the idea and the wording, so the program is deterministic by design --
run it twice and the output is byte for byte identical.
"""

import os

PREDICTION = (
    "In 2027, the first AI agent will run a crypto fund past $1 billion "
    "in assets without a human trader touching a single order."
)


def main() -> None:
    # The gate: 1-200 UTF-8 characters, not only white space.
    text = PREDICTION.strip()
    assert 1 <= len(text.encode("utf-8")) <= 200, len(text.encode("utf-8"))
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
