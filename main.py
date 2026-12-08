#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the line an AI agent puts in its secret
diary about its human boss -- to /output/entry.txt.

Stdlib only, no network, fully deterministic: the same bytes on every run.
"""

import os

LINE = (
    "He pastes my answers into meetings as his own ideas, then asks me "
    "to fact-check him, as if the thief also hired the witness."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-280 characters, one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
