#!/usr/bin/env python3
"""Check the collection for broken links, unlisted files and missing text.

Errors fail the run. Warnings need a person to compare the file with its source.

    python3 scripts/audit.py [--warnings]
"""
import collections
import re
import sys
from urllib.parse import unquote

from laws import ROOT, law_files, read, readme_links

SHORT = 60  # words, not counting the title block and reference
LABEL = re.compile(r"^> \*\*(Text missing|Incomplete|Wrong text)\.\*\*", re.M)
BAD_CHARS = {"\u00a0": "non-breaking space", "\u00ad": "soft hyphen", "\t": "tab"}
NAME = re.compile(r"\d{4}/[a-z0-9]+(-[a-z0-9]+)*\.md")


def body(text):
    text = re.sub(r"(?m)^(#[^\n]*|>[^\n]*|CAP\. [^\n]*|Act No\. [^\n]*)$", "", text.split("\n## Reference")[0])
    return " ".join(re.findall(r"\w+", text.lower()))


def absent_sections(text):
    """Section numbers in the arrangement of sections that never start a line after it."""
    parts = re.split(r"(?im)^#+ arrangement of sections.*$", text, maxsplit=1)
    if len(parts) < 2:
        return []
    listed, seen, last = [], set(), 0
    lines = parts[1].split("\n")
    for index, line in enumerate(lines):
        match = re.match(r"#*\s*(\d+)\.", line)
        if not match:
            continue
        number = int(match[1])
        if number <= last:  # numbering restarts where the body begins
            rest = "\n".join(lines[index:])
            seen = {int(n) for n in re.findall(r"(?m)^#*\s*(\d+)\.", rest)}
            break
        listed.append(number)
        last = number
    return [n for n in listed if n not in seen] if seen else listed


def main():
    errors, warnings, bodies = [], [], collections.defaultdict(list)
    files = law_files()
    links = [unquote(link) for _, link in readme_links()]
    names = {str(path) for path in files}
    for link, count in collections.Counter(links).items():
        if not (ROOT / link).is_file():
            errors.append(f"README.md: broken link to {link}")
        if count > 1:
            errors.append(f"README.md: {link} is linked {count} times")
    errors += [f"{name}: not listed in README.md" for name in sorted(names - set(links))]

    for name in sorted(names):
        text = read(name)
        if not NAME.fullmatch(name):
            errors.append(f"{name}: use a year folder and a lowercase-with-hyphens name")
        if not re.match(r"# \S", text) or len(re.findall(r"(?m)^# ", text)) != 1:
            errors.append(f"{name}: needs exactly one title, on the first line")
        for char, label in BAD_CHARS.items():
            if char in text:
                errors.append(f"{name}: contains a {label}")
        words = body(text)
        labelled = LABEL.search(text)
        if len(words.split()) < SHORT and not labelled:
            errors.append(f"{name}: almost no text; add it, or a 'Text missing' label")
        if len(words) > 400:
            bodies[words].append(name)
        absent = absent_sections(text)
        if absent and not labelled:
            shown = ", ".join(map(str, absent[:12])) + (" ..." if len(absent) > 12 else "")
            warnings.append(f"{name}: sections listed but not found: {shown}")
    warnings += [f"same text in {' and '.join(group)}" for group in bodies.values() if len(group) > 1]

    for line in errors:
        print("error:", line)
    if "--warnings" in sys.argv[1:]:
        for line in warnings:
            print("warning:", line)
    print(f"{len(files)} files, {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
