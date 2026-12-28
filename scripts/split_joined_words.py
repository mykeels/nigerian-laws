#!/usr/bin/env python3
"""Put back missing spaces between joined words, such as "ofthe" -> "of the".

Only words in scripts/joined-words.tsv are changed. That list was reviewed by
hand: add to it deliberately, and never swap it for a general spell-checker.
Links, URLs and HTML comments are left alone. Safe to run repeatedly.

    python3 scripts/split_joined_words.py [--check]
"""
import re
import sys
from pathlib import Path

from laws import law_files, read, write

LIST = Path(__file__).with_name("joined-words.tsv")
SKIP = re.compile(r"(<!--.*?-->|\]\([^)\n]*\)|https?://\S+|www\.\S+|\S+@\S+)", re.S)


def load():
    rows = (line.split("\t") for line in LIST.read_text().splitlines() if line and line[0] != "#")
    return {joined: split.split(" ") for joined, split in rows}


def fix(text, words):
    count = 0

    def split(match):
        nonlocal count
        word = match[0]
        parts = words.get(word.lower())
        if not parts:
            return word
        count += 1
        out, pos = [], 0
        for part in parts:
            out.append(word[pos:pos + len(part)])
            pos += len(part)
        return " ".join(out)

    pieces = SKIP.split(text)
    pieces[::2] = [re.sub(r"[A-Za-z]+", split, piece) for piece in pieces[::2]]
    return "".join(pieces), count


def main():
    check = "--check" in sys.argv[1:]
    words = load()
    bad = [w for w, parts in words.items() if "".join(parts) != w]
    if bad:
        sys.exit(f"joined-words.tsv entries whose letters differ: {bad}")
    files = total = 0
    for path in law_files():
        text = read(path)
        new, count = fix(text, words)
        if count:
            files, total = files + 1, total + count
            if check:
                print(f"{path}: {count} joined word(s)")
            else:
                write(path, new)
    print(f"{total} joined words in {files} files" + ("" if check else " fixed"))
    sys.exit(1 if check and total else 0)


if __name__ == "__main__":
    main()
