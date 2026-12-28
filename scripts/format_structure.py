#!/usr/bin/env python3
"""Add Markdown headings and rejoin split list items. Safe to run repeatedly.

A line becomes a section heading only if it matches an entry in the law's own
arrangement of sections. The wording is never changed; confirm that with
check_text_unchanged.py.
"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from difflib import SequenceMatcher

from laws import law_files, read, write

# Laid out by hand, so the scraped-page rules below do not apply.
SKIP = re.compile(r"19(?:71|73|90|91|92)/|2011/freedom-of-information|2004/customs-excise-tariff")

ORDINAL = ("FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH|ELEVENTH|TWELFTH|"
           "THIRTEENTH|FOURTEENTH|FIFTEENTH")
ARRANGEMENT = re.compile(r"ARRANGEMENT\s*OF\s*(SECTIONS?|REGULATIONS|RULES|ARTICLES|CLAUSES|PARAGRAPHS|ORDERS?)([:.]?)", re.I)
PART = re.compile(r"(PART|CHAPTER)\s*([IVXLC]+|\d+|[A-H])(?![A-Za-z.])\s*(.*)", re.S)
PART_LOWER = re.compile(r"(Part|Chapter)\s+([IVXLC]+|\d+|[A-H])\b(?!\s+of\b)\s*(.{0,120})", re.S)
SCHEDULE = re.compile(rf"((?:{ORDINAL})\s*)?(SCHEDULES?)\s*(\[.*\])?", re.I | re.S)
LIST_OF = re.compile(r"LIST\s*OF\s*SUBSIDIARY\s*LEGISLATIONS?:?", re.I)
SUBSIDIARY = re.compile(r"(SUBSIDIARY\s*LEGISLATIONS?)\s*(NO\s*SUBSIDIARY\s*LEGISLATION\.?)?", re.I)
EXPLANATORY = re.compile(r"EXPLANATORY\s*(MEMO\w*|NOTE)", re.I)
INSTRUMENT = re.compile(r"[^a-z]{8,150}\b(?:REGULATIONS?|RULES|ORDER|BYE-LAWS|NOTICE|DIRECTIONS)(?:,?\s*\d{4})?")
MARKER = re.compile(r"\((?:[a-z]{1,2}|[ivxlc]{1,6}|\d{1,3}|[A-Z])\)|(?:[a-z]|\d{1,3})[.)]")
NUMBERED = re.compile(r"(\d{1,3})\.\s*(?=\S)(.*)", re.S)
ENDS_IN_TITLE = re.compile(r"[^a-z]*\b(?:ACT|DECREE|REGULATIONS|RULES|ORDER)(?:,?\s*\d{4})?\.?")
BODY_STARTS = re.compile(r"An\s*Act\b|\[.*Commence|COMMENCEMENT|CITATION|ENACTED|BE\s+IT\s+ENACTED|WHEREAS", re.I)


def key(text):
    return re.sub(r"(?:etc)?$", "", re.sub(r"[^a-z0-9]", "", text.lower()))


def alike(a, b):
    if not a or not b:
        return False
    if a == b:
        return True
    return (abs(len(a) - len(b)) <= 6 and len(a) > 12
            and SequenceMatcher(None, a, b, autojunk=False).ratio() > 0.9)


def words(text):
    return " ".join(text.split())


def style(marker):
    """Kind of list marker: "(1)" and "(2)" are the same kind, "(1)" and "(a)" are not."""
    return re.sub(r"[A-Za-z]+", "a", re.sub(r"\d+", "1", marker))


def continues(marker, following):
    """Whether the block after a lone marker is the text that belongs to it."""
    if following.isdigit() or MARKER.fullmatch(following) or "\n" in following:
        return False
    if following.startswith(("#", "|", ">")):
        return False
    another = re.match(rf"(?:{MARKER.pattern})(?=\s)", following)
    if not another:
        return True
    nested = marker[0] == "(" and another[0][0] != "("     # "(iii)" cannot contain "6."
    return not nested and style(another[0]) != style(marker)


def rejoin(blocks):
    out, i = [], 0
    while i < len(blocks):
        block = blocks[i]
        if MARKER.fullmatch(block) and i + 1 < len(blocks):
            following = blocks[i + 1]
            if continues(block, following):
                out.append(f"{block} {following}")
                i += 2
                continue
        out.append(block)
        i += 1
    return out


def rejoin_contents(blocks):
    """In an arrangement of sections, "1" then "Short title" becomes "1. Short title"."""
    out, i, inside, expected = [], 0, False, 1
    while i < len(blocks):
        block = blocks[i]
        bare = block.lstrip("# ")
        if ARRANGEMENT.fullmatch(bare):
            inside, expected = True, 1
        elif inside and block == str(expected) and i + 1 < len(blocks) and blocks[i + 1][0].isalpha():
            out.append(f"{block}. {blocks[i + 1]}")
            expected += 1
            i += 2
            continue
        elif inside and (BODY_STARTS.match(bare) or len(bare) > 400):
            inside = False
        out.append(block)
        i += 1
    return out


def without_gaps(blocks):
    """Make sure no heading is more than one level below the one before it."""
    out, previous = [], 0
    for block in blocks:
        found = re.match(r"(#{1,6})(?= )", block)
        if found:
            level = min(len(found[1]), previous + 1)
            block = "#" * level + block[len(found[1]):]
            previous = level
        out.append(block)
    return out


def format_law(text):
    blocks = [b.rstrip() for b in re.split(r"\n\s*\n", text.strip("\n"))]
    blocks = rejoin_contents(rejoin(blocks))
    out = []
    contents, last, in_contents, seen = {}, 0, False, set()
    base, in_part, in_chapter, in_schedule = 2, False, False, False

    def heading(level, words_):
        out.append("#" * min(level, 6) + " " + words(words_))

    for i, block in enumerate(blocks):
        if i == 0 or "\n" in block or block.startswith((">", "|", "- ", "* ")):
            out.append(block)
            continue
        bare = re.sub(r"^#+\s*", "", block)
        following = blocks[i + 1] if i + 1 < len(blocks) else ""
        if bare == "Reference":
            out.append("## Reference")
            continue

        found = ARRANGEMENT.fullmatch(bare)
        if found:
            contents, last, in_contents, seen = {}, 0, True, set()
            in_part = in_chapter = in_schedule = False
            heading(base, f"Arrangement of {found[1].title()}{found[2]}")
            continue

        numbered = NUMBERED.fullmatch(bare)
        if in_contents:
            restarts = numbered and int(numbered[1]) <= last and (
                int(numbered[1]) == 1 or alike(key(contents.get(int(numbered[1]), "")), key(numbered[2])))
            title_then_text = (contents and alike(key(contents.get(min(contents), "")), key(bare))
                               and re.match(rf"#*\s*{min(contents)}\.", following))
            part = PART.fullmatch(bare) or (block.startswith("#") and PART_LOWER.fullmatch(bare))
            label = (part[1].upper(), part[2]) if part else None
            repeated = label in seen
            seen.add(label if label else "")
            titled = contents and not numbered and ENDS_IN_TITLE.fullmatch(bare)
            if BODY_STARTS.match(bare) or restarts or repeated or titled or title_then_text or len(bare) > 400:
                in_contents = False
                in_part = in_chapter = in_schedule = False
                if titled:
                    out.append(block)
                    continue
            elif numbered:
                n = int(numbered[1])
                if n not in contents:
                    contents[n] = numbered[2]
                last = max(last, n)

        if LIST_OF.fullmatch(bare):
            heading(3, "List of Subsidiary Legislation")
            if base == 2:
                base, contents, in_contents = 3, {}, False
                in_part = in_chapter = in_schedule = False
            continue
        found = SUBSIDIARY.fullmatch(bare)
        if found and base >= 3:
            out.append(bare)
            continue
        if found:
            level = base + 1 if in_contents and base == 2 else 2
            heading(level, found[1].title())
            if level == 2:
                base, contents, in_contents = 3, {}, False
                in_part = in_chapter = in_schedule = False
            if found[2]:
                out.append(found[2])
            continue
        if EXPLANATORY.fullmatch(bare):
            heading(base, bare.title())
            continue
        found = SCHEDULE.fullmatch(bare)
        if found and (bare.isupper() or block.startswith("#") or found[2][0] == "S"):
            heading(base + in_contents, f"{found[1] or ''}{found[2]}".title())
            if found[3]:
                out.append(found[3])
            if not in_contents:
                in_schedule, in_part, in_chapter = True, False, False
            continue
        found = PART.fullmatch(bare) or (block.startswith("#") and PART_LOWER.fullmatch(bare))
        if found and len(bare) < 200:
            chapter = found[1].upper() == "CHAPTER"
            level = base + in_contents + in_schedule + (0 if chapter else in_chapter)
            heading(level, f"{found[1]} {found[2]} {found[3]}")
            in_chapter = in_chapter or chapter
            in_part = in_part or not chapter
            continue
        if base >= 3 and INSTRUMENT.fullmatch(bare) and bare.isupper() and not numbered and not in_contents:
            base = 4
            heading(3, bare)
            contents, in_part, in_chapter, in_schedule = {}, False, False, False
            continue
        if contents and not in_contents and not in_schedule:
            level = base + in_part + in_chapter
            if numbered and len(bare) < 260 and alike(key(contents.get(int(numbered[1]), "")), key(numbered[2])):
                heading(level, f"{numbered[1]}. {numbered[2]}")
                continue
            ahead = re.match(r"(\d{1,3})\.", following)
            if ahead and not numbered and alike(key(contents.get(int(ahead[1]), "")), key(bare)):
                heading(level, bare)
                continue
        out.append(bare if block.startswith("#") and numbered else block)
    return "\n\n".join(without_gaps(out)) + "\n"


def update(path):
    old = read(path)
    new = format_law(old)
    if new != old:
        write(path, new)
    return new != old


if __name__ == "__main__":
    paths = sys.argv[1:] or [p for p in law_files() if not SKIP.match(p)]
    with ProcessPoolExecutor() as pool:
        print(sum(pool.map(update, paths, chunksize=8)), "files changed")
