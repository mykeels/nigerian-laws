#!/usr/bin/env python3
"""Clean up whitespace in every law file and the README. Safe to run repeatedly."""
import re

from laws import law_files, read, write

SPACES = re.compile("[\u00a0\u2000-\u200a\u202f\u205f\u3000]")
INVISIBLE = re.compile("[\u00ad\u200b-\u200f\u2060\ufeff]")


def clean_line(line):
    had_wide = bool(SPACES.search(line))
    line = SPACES.sub(" ", INVISIBLE.sub("", line)).replace("\t", "    ")
    body = line.lstrip(" ")
    indent = line[:len(line) - len(body)]
    if had_wide:          # indentation made of non-breaking spaces would become a code block
        indent = ""
    if not body.startswith("|"):
        body = re.sub(r"(?<=\S) {2,}(?=\S)", " ", body)
    return indent + body


def clean(text):
    lines = [clean_line(l) for l in text.replace("\r\n", "\n").split("\n")]
    out = []
    for i, line in enumerate(lines):
        following = lines[i + 1].strip() if i + 1 < len(lines) else ""
        hard_break = line.endswith("  ") and line.strip() and following and not line.startswith("#")
        out.append(line.rstrip() + ("  " if hard_break else ""))
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    return text.strip("\n") + "\n"


if __name__ == "__main__":
    changed = 0
    for path in ["README.md", *law_files()]:
        old = read(path)
        new = clean(old)
        if new != old:
            write(path, new)
            changed += 1
    print(f"{changed} files cleaned")
