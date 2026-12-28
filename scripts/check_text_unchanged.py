#!/usr/bin/env python3
"""Check that formatting changes did not alter the wording of any law.

Usage: scripts/check_text_unchanged.py [git-ref]    (default: HEAD)

Compares each law file on disk with its version at git-ref, following renames.
Spaces, letter case, Markdown marks and the generated block at the top of the
file (title, CAP number, notes) are ignored. Everything else must be identical.
"""
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

from laws import ROOT, law_files, read

INVISIBLE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u200e\u200f\ufeff"))
HEADING = re.compile(r"^(?:[-*+]\s+)?#{1,6}(?=\s|$)\s*")
LIST_NUMBER = re.compile(r"^(\d{1,3})(?:\.(?!\d)|(?=\s|$))\s*")   # "1", "1." and "1. Title" all count as 1
RULE = re.compile(r"-{3,}|_{3,}")
HEADER = re.compile(
    r"\A# [^\n]*\n(?:\s*\n|CAP\. [A-Z]\d+ L\.F\.N\. 2004\n|Act No\. \d+ of \d{4}\n|>[^\n]*\n)*")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout


def normalise(text):
    out = []
    for line in text.translate(INVISIBLE).replace("\u00a0", " ").split("\n"):
        line = line.strip()
        if not line or RULE.fullmatch(line):
            continue
        line = HEADING.sub("", line)
        line = LIST_NUMBER.sub(r"\1", line)
        out.append(line)
    text = re.sub(r"</?center>?|[*\\]", "", "".join(out))
    return "".join(text.split()).casefold()


def without_title(text):
    return re.sub(r"\A#[^\n]*\n", "", text)


def same(old, new):
    old_forms = {normalise(old), normalise(without_title(old)), normalise(HEADER.sub("", old))}
    new_forms = {normalise(new), normalise(HEADER.sub("", new))}
    return bool(old_forms & new_forms)


def read_old(ref, paths):
    """Contents of many files at ref, using a single git process."""
    out = subprocess.run(["git", "cat-file", "--batch"], cwd=ROOT, check=True, capture_output=True,
                         input="".join(f"{ref}:{p}\n" for p in paths).encode()).stdout
    texts, at = [], 0
    for _ in paths:
        end = out.index(b"\n", at)
        size = int(out[at:end].split()[-1])
        texts.append(out[end + 1:end + 1 + size].decode("utf-8"))
        at = end + size + 2
    return texts


def compare(job):
    path, old = job
    new = read(path)
    if same(old, new):
        return None
    strip = HEADER if HEADER.search(old) and "\n> **" in old[:400] else re.compile(r"\A#[^\n]*\n")
    a, b = normalise(strip.sub("", old)), normalise(HEADER.sub("", new))
    at = next((n for n, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return f"CHANGED {path}\n  was: {a[max(0, at-30):at+50]}\n  now: {b[max(0, at-30):at+50]}"


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    git("add", "--intent-to-add", "--", *law_files())
    renamed = {}
    fields = git("diff", "--name-status", "-z", "-M40", ref, "--").split("\0")
    i = 0
    while i < len(fields) - 1:
        if fields[i][0] in "RC":
            renamed[fields[i + 2]] = fields[i + 1]
            i += 3
        else:
            i += 2
    old_files = set(git("ls-tree", "-r", "-z", "--name-only", ref).split("\0"))
    changed = set(git("diff", "--name-only", "-z", ref, "--").split("\0"))
    pairs = [(p, renamed.get(p, p)) for p in law_files() if p in changed]
    pairs = [(p, old) for p, old in pairs if old in old_files]
    jobs = list(zip([p for p, _ in pairs], read_old(ref, [old for _, old in pairs])))
    with ProcessPoolExecutor() as pool:
        problems = [r for r in pool.map(compare, jobs, chunksize=16) if r]
    print("\n".join(problems + [
        f"{len(jobs)} changed files checked against {ref}, {len(problems)} with altered text"]))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
