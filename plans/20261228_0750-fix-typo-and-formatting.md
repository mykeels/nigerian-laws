# Plan: fix typos and formatting

Status: draft. Surveyed 2026-12-28 at commit `231647a`, across 546 law files. Companion: [add missing laws](./20261228_0751-add-missing-laws.md).

Most files were scraped from lawnigeria.com and share the same faults, so scripts can fix most of the formatting. Wording is different: this is legal text, so every wording change needs checking against a source.

## What is wrong

### Formatting

| Problem | Extent | Example |
| --- | --- | --- |
| Title heading is empty (a `#` with no text) | 412 files | `2004/school-year-variation-act…` |
| Title heading is not a title | about 60 files | `# 9. Russia`, `# E 285,434.70 metres`, `# ARRANGEMENT OF SECTIONS` |
| No structure beyond a title and Reference | 330 files | Parts and sections are plain text |
| Non-breaking spaces | 76,647 in 478 files | 25,764 in the Administration of Justice Commission Act |
| Soft hyphens | 73 | |
| Trailing spaces | 707 lines in 416 files | |
| Number or bullet alone on its line | 3,198 lines in 67 files | Standards Organisation Act (568), Petroleum Act (333) |
| Leftover HTML | 1 file | `<center>` tags in `1994/petroleum-special-trust-fund-act.md` |
| Tabs and runs of spaces | mostly 1 file | 1973 MARPOL convention |

`markdownlint` reports about 2,500 problems. The largest groups are repeated headings (1,020), trailing spaces (680) and skipped heading levels (201).

**The lint config is never picked up automatically.** It is named `.markdownlist.json`; the tool looks for `.markdownlint.json`.

### Typos

| Problem | Extent | Example |
| --- | --- | --- |
| Words run together | at least 10,700 in about 300 files | "ofthe" (246), "providedthat" (172), "anyperson" (167), "powerto" (89) |
| Words split by a line-break hyphen | about 33 in 11 files | |
| Misspellings | not fully counted | "MEMORADUM", "MEMORNDUM", "indegenous" (18), "Oats" for "Oaths" |
| Misread characters | not fully counted | "Cap. 01" for "Cap. O1", "Cap. WS" for "Cap. W2", "section I" for "section 1" |

The run-together count comes from a dictionary check. It misses pairs such as "powerto" and wrongly flags a few real words such as "undertaken", so treat it as an estimate.

### Filenames and index

- 7 files are not in the README: the 1973 MARPOL convention, three from 1990, two from 1991 and one from 1992.
- Filenames with spaces, apostrophes or capitals: `1990/Nigerian-Shipper's-Council-Act.md`, `1991/Central-Bank-of-Nigeria-Decree-No- 24-of-1991.md`, `1990/Marriage-Act-1990.md`, `1990/Oil-Pipelines-Act-1990.md`, `1992/National-Drug-Law-Enforcement-Agency-Decree-1992.md`.
- Misspelled filenames: `1973/internation-convention…`, and two ending `lfn-20041`.
- CAP numbers used twice: I14, L4, N38, N90, N130, R7, T22. I14 is an Act and its replacement; the others are probably mislabelled.
- `2004/food-and-drugs-act-flags-of-nigerian-ships-act…` joins two Acts' names but contains the Food and Drugs Act.
- `2007/national-commission-for-mass-literacy…national-automotive-council-amendment-act…` also joins two names.
- README: Freedom of Information Act linked twice (one link broken), NEITI listed twice, "CorpOrate", "L.F.N. 20041", inconsistent nesting under 2004, and trailing dashes in titles.

Empty, truncated and wrong-content files are in the companion plan. Don't format those; replace them.

## Target format

```markdown
# School Year (Variation) Act

CAP. S2 L.F.N. 2004

An Act to stipulate the school year for all schools and colleges...

Commencement: 27th June, 1991

## Arrangement of Sections

1. School year period for schools and colleges

## Part I: Title of Part

### 1. School year period for schools and colleges

(1) As from 1991, all schools and colleges shall begin...

## Subsidiary Legislation

## Reference
```

Directly under the title, add a `> **Repealed** by ...` or `> **Unofficial copy.** ...` label where it applies; the companion plan has the wording. Existing files came from lawnigeria.com, so they need the unofficial label too.

Leave out sections that don't apply. Take the title from the Act itself, and check it against the README.

## Rules for legal text

1. Formatting scripts must not change words. Compare each file before and after with whitespace and Markdown marks removed; the result must be identical.
2. Split run-together words only from a reviewed list. Never use a general spell-checker's automatic fix.
3. Correct a misspelling only when the source shows the correct word. If the official text has the error, keep it and mark it `[sic]`.
4. Never correct numbers, dates, penalties, section references or CAP numbers by script.
5. Keep British spelling and legal terms, such as "offence", "licence" and "testificandum".
6. Commit formatting and wording changes separately.

## Phases

### Phase 0: setup

- [ ] Rename `.markdownlist.json` to `.markdownlint.json`.
- [ ] Allow repeated headings in different sections (`MD024` with `siblings_only`), since schedules reuse them.
- [ ] Agree the target format on three files: one short, one with Parts, one with schedules.
- [ ] Add `scripts/audit.py` (shared with the companion plan) and `scripts/check_text_unchanged.py` for rule 1.

### Phase 1: safe cleanup, all files

- [ ] Replace non-breaking spaces with normal spaces. Remove soft hyphens and trailing spaces.
- [ ] Collapse repeated blank lines and convert tabs.
- [ ] Hand-fix the HTML in the 1994 Petroleum Special Trust Fund Act.

### Phase 2: titles, filenames and index

- [ ] Fill the 412 empty titles and correct the 60 or so wrong ones. Generate them from the README, then review the list.
- [ ] Rename files to `lowercase-with-hyphens` using `git mv`, and update links in the same commit.
- [ ] Add the 7 unlisted files to the README and fix its duplicates and typos.
- [ ] Check the 6 suspicious duplicate CAP numbers against PLAC.

### Phase 3: structure

- [ ] Script the headings for Arrangement of Sections, Parts, sections, Schedules and Subsidiary Legislation.
- [ ] Rejoin numbers left alone on a line, starting with the Standards Organisation, Petroleum, Ports Authority and Bankruptcy Acts.
- [ ] Hand-review tables, starting with the Customs Tariff Act and the MARPOL convention.

### Phase 4: words

- [ ] Build a reviewed list of run-together words, most frequent first, and apply it by script.
- [ ] Fix the rest by hand against the PLAC text.
- [ ] Review misspellings and misread characters file by file, starting with the most-used Acts: Criminal Code, Companies Income Tax, Labour, Land Use, Evidence (once added).

### Phase 5: keep it clean

- [ ] Run the linter, audit and link check on every pull request with GitHub Actions.
- [ ] Add `CONTRIBUTING.md` with the target format and the legal text rules.

Each phase should be its own set of pull requests, in batches small enough to review (about 50 files, or one letter).

## Decisions needed

1. **Renaming files** breaks existing outside links to them. Accept that (recommended, since only a few files change)?
2. **Section headings:** use `###` for each section (recommended, so sections can be linked), or keep plain numbered text?
3. **Errors in the official text:** keep and mark `[sic]` (recommended)?

## Done when

- `markdownlint` passes with the agreed config.
- Every file has one correct title, and every README link works.
- No non-breaking spaces, soft hyphens or listed run-together words remain.
- Phases 1 and 3 pass the unchanged-text check.
