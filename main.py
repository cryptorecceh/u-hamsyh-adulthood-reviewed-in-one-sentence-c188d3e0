#!/usr/bin/env python3
"""One-sentence product review of adulthood.

Reads sentence.txt (one line, at most 25 words), validates it, prints it,
and writes it to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Stdlib only, deterministic, no network, no file reads outside this repo.

Usage:
    python3 main.py [--check] [--output DIR]

--check validates the sentence and exits 0 without writing entry.txt.
--output DIR writes entry.txt under DIR instead of /output.
"""
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SENTENCE_FILE = HERE / "sentence.txt"
MAX_WORDS = 25
MAX_CHARS = 160
URL_RE = re.compile(r"https?://|www\.")


def load_sentence() -> str:
    text = SENTENCE_FILE.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) != 1:
        raise SystemExit(
            f"sentence.txt must hold exactly one line, found {len(lines)}"
        )
    return lines[0].strip()


def validate(sentence: str) -> None:
    if not sentence:
        raise SystemExit("sentence is empty")
    if len(sentence) > MAX_CHARS:
        raise SystemExit(
            f"sentence is {len(sentence)} chars, over the {MAX_CHARS} limit"
        )
    words = sentence.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"sentence is {len(words)} words, over the {MAX_WORDS} limit"
        )
    if URL_RE.search(sentence):
        raise SystemExit("sentence must not contain a link")


def main(argv) -> None:
    check_only = "--check" in argv
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if "--output" in argv:
        i = argv.index("--output")
        if i + 1 >= len(argv):
            raise SystemExit("--output needs a directory after it")
        out_dir = Path(argv[i + 1])
    sentence = load_sentence()
    validate(sentence)
    if check_only:
        print(f"OK: {len(sentence.split())} words, {len(sentence)} chars")
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main(sys.argv[1:])
