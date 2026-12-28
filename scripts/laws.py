"""Shared helpers for the scripts in this folder. Standard library only."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAW_PATH = re.compile(r"\d{4}/.*\.md$")
LINK = re.compile(r"\[([^\[\]]*)\]\(\./(\d{4}/.*?\.md)\)")


def law_files():
    """Paths, relative to the repo, of every law file on disk that git does not ignore."""
    out = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return sorted({f for f in out.split("\0") if LAW_PATH.match(f) and (ROOT / f).exists()})


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, text):
    (ROOT / path).write_text(text, encoding="utf-8")


def readme_links():
    """(title, path) for every law linked from the README."""
    return LINK.findall(read("README.md"))
