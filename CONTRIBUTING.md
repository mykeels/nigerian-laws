# Contributing

Corrections and missing laws are welcome. This is legal text, so accuracy comes before tidiness.

## Format

```markdown
# School Year (Variation) Act

CAP. S2 L.F.N. 2004

> **Unofficial copy.** Source: lawnigeria.com (see Reference). Not checked against the Official Gazette.

## Arrangement of Sections

1. School year period for schools and colleges

## Part I: Title of Part

### 1. School year period for schools and colleges

(1) As from 1991, all schools and colleges shall begin...

## Reference
```

- Put each law in the folder for the year it was enacted. Laws of the Federation 2004 go in `2004/`.
- Name files in lowercase with hyphens, and list every file in `README.md`.
- For an Act outside the 2004 laws, write `Act No. N of YYYY` instead of the CAP number.
- Say where the text came from under "Reference".

Add these labels under the title where they apply:

| Label | Use when |
| --- | --- |
| `> **Unofficial copy.** Source: ...` | The text is not from the Official Gazette |
| `> **Gazette copy.** Source: ...` | The text is from a copy of the Official Gazette |
| `> **Repealed** by ...` | The law is no longer in force |
| `> **Text missing.** ...` | The file has no text of the law yet |
| `> **Incomplete.** ...` | Part of the law is missing |
| `> **Wrong text.** ...` | The file holds a different law |

Repealed laws stay in the collection. Annual Appropriation Acts are left out. The Constitution and its alterations belong in [nigerian-constitution](https://github.com/mykeels/nigerian-constitution).

## Rules for legal text

1. Formatting must not change words.
2. Split joined words only after checking each one. Don't run a general spell-checker over the laws.
3. Correct a misspelling only when a source shows the right word. Name the source in the pull request.
4. If the source has the error too, keep it and write `[sic]` after its first use.
5. Never correct numbers, dates, penalties, section references or CAP numbers by script.
6. Keep British spelling and legal terms, such as "offence", "licence" and "testificandum".
7. Put formatting changes and wording changes in separate commits.

`plans/suspected-misspellings.tsv` lists likely errors that still need a source.

## Checks

All checks run locally; nothing runs on GitHub. Before opening a pull request, check the Markdown. You need Node:

```sh
npx markdownlint-cli@0.45.0 "**/*.md"
```

The maintainer also keeps these Python scripts locally. They are not in the repository.

| Command | What it does |
| --- | --- |
| `python3 scripts/audit.py --warnings` | Finds broken links, unlisted files and missing text |
| `python3 scripts/split_joined_words.py --check` | Finds joined words from the reviewed list |
| `python3 scripts/clean_whitespace.py` | Cleans up spaces and blank lines |
| `python3 scripts/format_structure.py` | Adds headings and rejoins split list items |
| `python3 scripts/check_text_unchanged.py [git-ref]` | Confirms that changed files have the same wording as before |

Audit warnings are leads, not proof. "Listed but not found" can mean that a section is missing, or that its number is written differently.

Some Markdown rules are off in `.markdownlint.json` because legal texts break them: long lines, repeated headings, headings that end with a full stop, list numbers that don't start at 1, and ruled lines.
