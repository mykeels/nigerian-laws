# Plan: add missing laws

Status: draft. Surveyed 2026-12-28 at commit `231647a`. Do [fix typo and formatting](./20261228_0750-fix-typo-and-formatting.md) phases 0-1 first, so new files follow the agreed template.

## Update after the formatting work (2026-12-28)

The formatting pass changed or corrected some of what follows. The tables below are as first surveyed, at `231647a`.

- **Already in the repo, filed under another law's name.** These were moved to their own files: Debt Management Bureau Act 2011, Administration of Criminal Justice Act 2015, Immigration Act 2015, Electoral Act 2010, Pension Reform Act 2014, Police Service Commission (Establishment) Act 2001 and Institute of Personnel Management of Nigeria Act (A 31). Don't add them again.
- **Now missing instead.** The seven laws whose files held those texts: Debt Management Office (Establishment) Act 2003, Administration of Justice Commission Act (A3), Immigration Act (I1), Electoral Act (E6), Pension Reform Act 2004, Police and other Agencies Pensions Offices Act (P20) and Institute of Medical Laboratory Science Act (I14).
- **University of Ilorin Act** (section D) is present: its filename was misspelled.
- **MARPOL:** the repo has the 1973 convention, but not the 2007 Act that ratifies it.
- **More wrong content:** `2004/corrupt-practices...c31` holds a 2003 Act, and `2004/nigerian-deposit-insurance-corporation...n102` holds the 2006 Act.
- **README:** the 77 broken links are gone. Laws with no file are listed as "(not yet added)".
- **CAP numbers:** L5 is confirmed as Land Use. N39, N91, N131 and R8 are now assigned by inference and still need a source.
- **Possible gaps:** `scripts/audit.py --warnings` lists 75 files with section numbers that appear in the arrangement but not in the body. Check these against a source.

## Summary

The repo has 546 law files. `README.md` links to 616, and 77 of those links are broken.

| Gap | Count | Section |
| --- | --- | --- |
| Listed in the README, but no file exists | 74 | A |
| File exists, but is empty or nearly empty (30 words or fewer) | 25 | B |
| File exists, but holds a fragment or the wrong law | 13 | C |
| In PLAC's LFN 2004 index, but absent from both README and files | 21 | D |
| Post-2004 Acts absent from both | see list | E |
| Subsidiary legislation | not yet countable | F |

The other 3 broken links are not missing laws: the 1973 MARPOL file and the Freedom of Information Act exist under other paths, and NEITI 2007 is listed twice.

### How this was measured, and its limits

- Compared the README and files with [PLAC's LFN 2004 index](https://placng.org/lawsofnigeria/index.php) (542 titles), [PLAC's Acts page](https://placng.org/i/acts/) and the [National Assembly's Acts list](https://nass.gov.ng/documents/magazine) (182 entries).
- Titles were matched approximately and reviewed by eye. Confirm each one before adding it.
- No source found is a complete list of post-2004 Acts, so section E is a minimum.
- The repo's original source, lawnigeria.com, refuses automated requests (HTTP 403). Do not work around that; use PLAC and NASS.
- Whether each law is still in force has not been checked.

## A. Listed in the README, no file (74)

14 of these have no source yet. A link shows where the text appears to be; open it and confirm the title and year.

| # | Year | Law | Source |
| --- | --- | --- | --- |
| 1 | 2003 | Nigerian Communication Commission Act 2003 - CAP. N97 L.F.N. 2004 | [PLAC sn=355](https://placng.org/lawsofnigeria/view2.php?sn=355) |
| 2 | 2003 | Customs and Excise Management (Amendment) Act, 2003 | [NASS 5760](https://nass.gov.ng/documents/download/5760) |
| 3 | 2003 | Universities (Miscellaneous Provisions) (Amendment) Act, 2003 | [NASS 5942](https://nass.gov.ng/documents/download/5942) |
| 4 | 2003 | Trafficking in Persons (Prohibition) Law Enforcement and Administration Act, No. 24, 2003 | [PLAC T23](https://placng.org/lawsofnigeria/laws/T23.pdf) |
| 5 | 2003 | Ports (Related Offenses, etc.) (Amendment) Act, 2003 | [NASS 5782](https://nass.gov.ng/documents/download/5782) |
| 6 | 2003 | Nigerian Meteorological Agency (Establishment) Act, 2003 NO. 9 2003 | [NASS 5849](https://nass.gov.ng/documents/download/5849) |
| 7 | 2003 | Treaty to Establish The African Union (Ratification and Enforcement) Act, 2003 | [NASS 5801](https://nass.gov.ng/documents/download/5801) |
| 8 | 2003 | Electoral (Amendment) Act, 2003 | [NASS 5764](https://nass.gov.ng/documents/download/5764) |
| 9 | 2003 | High Court of the Federal Capital Territory, Abuja (Number of Judges) Act, 2003 | [NASS 5780](https://nass.gov.ng/documents/download/5780) |
| 10 | 2003 | Small and Medium Scale Industries Development Agency (Establishment) Act, No. 16, 2003 | [NASS 5777](https://nass.gov.ng/documents/download/5777) |
| 11 | 2003 | Petroleum Products Pricing Regulatory Agency (Establishment) Act, No. 8, 2003 | [PLAC sn=470](https://placng.org/lawsofnigeria/view2.php?sn=470) |
| 12 | 2004 | Customs and Excise Management(Disposal of Goods) Act - CAP. C46 L.F.N. 2004 | [PLAC sn=102](https://placng.org/lawsofnigeria/view2.php?sn=102) |
| 13 | 2004 | National Office for Technology Acquisitions and Promotion Act - CAP. N62 L.F.N. 2004 (formerly National Office of Industrial Property Act: See 1992, No.82 ) | [PLAC sn=324](https://placng.org/lawsofnigeria/view2.php?sn=324) |
| 14 | 2004 | Economic and Financial Crimes Commission (Establishment) Act - CAP. E1 L.F.N. 2004 | [NASS 5762](https://nass.gov.ng/documents/download/5762) |
| 15 | 2004 | Electricity Act - CAP. E7 L.F.N. 2004 (Repealed by the Electric Power Sector Reform Act) | **source needed** |
| 16 | 2004 | National Shipping Policy Act CAP. N75 L.F.N. 2004 | **source needed** |
| 17 | 2004 | Extradition Treaty between The Government of the Federal Republic of Nigeria and The Government of The Republic of South Africa (Ratification and Enforcement) Act, 2004 | [NASS 5766](https://nass.gov.ng/documents/download/5766) |
| 18 | 2004 | National Water Resources Institute Act CAP. N83 L.F.N. 2004 | [PLAC sn=344](https://placng.org/lawsofnigeria/view2.php?sn=344) |
| 19 | 2004 | Nigeria LNG (Fiscal Incentives, Guarantees and Assurances) Act - CAP. N87 L.F.N. 2004 | [PLAC sn=347](https://placng.org/lawsofnigeria/view2.php?sn=347) |
| 20 | 2004 | Consular Conventions Act - C24 L.F.N. 2004 | [PLAC sn=80](https://placng.org/lawsofnigeria/view2.php?sn=80) |
| 21 | 2004 | Nigerian Export - Import Bank Act - CAP. N106 L.F.N. 2004 | [PLAC sn=363](https://placng.org/lawsofnigeria/view2.php?sn=363) |
| 22 | 2004 | Nigerian Export Promotion Council Act - CAP. N108 L.F.N. 2004 | [PLAC sn=365](https://placng.org/lawsofnigeria/view2.php?sn=365) |
| 23 | 2004 | International Convention for The Safety of Life at Sea (Ratification and Enforcement) Act, 2004 | [NASS 5900](https://nass.gov.ng/documents/download/5900) |
| 24 | 2004 | Advance Fee Fraud and Other Fraud Related Offences Act - CAP. A 6 L.F.N. 2004 | [PLAC sn=18](https://placng.org/lawsofnigeria/view2.php?sn=18) |
| 25 | 2004 | National Committee on Geographical Names Act - CAP. N24 L.F.N. 2004 | [PLAC sn=288](https://placng.org/lawsofnigeria/view2.php?sn=288) |
| 26 | 2004 | Oil in Navigable Waters Act - CAP. O6 L.F.N. 2004 | [PLAC O6](https://placng.org/lawsofnigeria/laws/O6.pdf) |
| 27 | 2004 | Passport(Miscellaneous Provisions) Act - CAP. P1 L.F.N. 2004 | [PLAC sn=430](https://placng.org/lawsofnigeria/view2.php?sn=430) |
| 28 | 2004 | Energy Commission of Nigeria Act - CAP. E10 L.F.N. 2004 | [PLAC sn=133](https://placng.org/lawsofnigeria/view2.php?sn=133) |
| 29 | 2004 | Police (Pension Rights of Inspector-General of Police) Act - CAP. P21 L.F.N. 2004 | **source needed** |
| 30 | 2004 | Ports (Related Offences, Etc.) Act - CAP. P23 L.F.N. 2004 | [PLAC sn=450](https://placng.org/lawsofnigeria/view2.php?sn=450) |
| 31 | 2004 | Institute of Personnel Management of Nigeria Act - CAP I15 L.F.N. 2004 | [PLAC sn=210](https://placng.org/lawsofnigeria/view2.php?sn=210) |
| 32 | 2004 | Community Health Practitioners (Registration, Etc.) Act - ACT CAP. C19 L.F.N. 2004 | [PLAC sn=75](https://placng.org/lawsofnigeria/view2.php?sn=75) |
| 33 | 2004 | Regional Centre for International Commercial Arbitration Act - CAP. R5 L.F.N. 2004 | [PLAC sn=477](https://placng.org/lawsofnigeria/view2.php?sn=477) |
| 34 | 2004 | Sea Fisheries Act - CAP. S4 L.F.N. 2004 | [PLAC S4](https://placng.org/lawsofnigeria/laws/S4.pdf) |
| 35 | 2004 | National Gallery of Art (Amendment) Act, 2004 | [NASS 5795](https://nass.gov.ng/documents/download/5795) |
| 36 | 2004 | Statistics Act - CAP. S10 L.F.N. 2004 | [PLAC sn=494](https://placng.org/lawsofnigeria/view2.php?sn=494) |
| 37 | 2004 | Supreme Court (Additional Jurisdiction) Act - CAP. S16 L.F.N. 2004 | [PLAC sn=500](https://placng.org/lawsofnigeria/view2.php?sn=500) |
| 38 | 2004 | Insurance Act, No. 1, 2004 (repealing INSURANCE ACT, CAP I17 L.F.N. 2004) | [PLAC I17](https://placng.org/lawsofnigeria/laws/I17.pdf) |
| 39 | 2004 | Allocation of Revenue (Abolition of Dichotomy in the Application of The Principle of Derivation) Act, 2004 | [NASS 5784](https://nass.gov.ng/documents/download/5784) |
| 40 | 2004 | Trade Disputes Act - CAP. T8 L.F.N. 2004 | [PLAC T8](https://placng.org/lawsofnigeria/laws/T8.pdf) |
| 41 | 2004 | Treaty on Mutual Legal Assistance in Criminal Matters Between The Government of The Federal Republic of Nigeria and The Government of The Republic of South Africa (Ratification and Enforcement) Act, 2004 | [PLAC T24](https://placng.org/lawsofnigeria/laws/T24.pdf) |
| 42 | 2004 | National Boundary Commission, Etc. Act - CAP. N10 L.F.N. 2004 | **source needed** |
| 43 | 2004 | National Council for Arts and Culture Act - CAP. N25 L.F.N. 2004 | [PLAC sn=289](https://placng.org/lawsofnigeria/view2.php?sn=289) |
| 44 | 2005 | Treaty to Establish Rotterdam Convention on The Prior Informed Consent Procedure For Certain Hazardous Chemicals and Pesticides in International Trade (Ratification and Enforcement) Act, 2005 | [NASS 5776](https://nass.gov.ng/documents/download/5776) |
| 45 | 2005 | Federal High Court (Amendment) Act, 2005 | **source needed** |
| 46 | 2005 | Electric Power Sector Reform Act NO. 6 2005 | [NASS 5765](https://nass.gov.ng/documents/download/5765) |
| 47 | 2005 | Advance Fee Fraud and other Fraud Related Offences (Amendment) Act, 2005 | **source needed** |
| 48 | 2005 | United Nations Convention of Carriage of Goods by Sea (Ratification and Enforcement) Act, 2005 NO. 19 2005 | [PLAC sn=546](https://placng.org/lawsofnigeria/view2.php?sn=546) |
| 49 | 2005 | Infrastructure Concession Regulatory Commission (Establishment, etc.) Act, No. 18, 2005 | [NASS 5767](https://nass.gov.ng/documents/download/5767) |
| 50 | 2005 | Treaty Between The Federal Republic of Nigeria and The Democratic Republic of Sao tome and Principe on The Joint Development of Petroleum and other Resources in areas of The Exclusive Economic Zone of The Two (2) States (Ratification and Enforcement) Act, 2005 | **source needed** |
| 51 | 2005 | Trade Union (Amendment) Act 2005 | [NASS 5808](https://nass.gov.ng/documents/download/5808) |
| 52 | 2005 | Court of Appeal (Amendment) Act, 2005 | **source needed** |
| 53 | 2006 | International Convention on Civil Liability for Oil Pollution Damage (Ratification and Enforcement) Act, No. 7, 2006 | [PLAC PDF](https://placng.org/lawsofnigeria/laws/INTERNATIONAL%20CONVENTION%20ON%20CIVIL%20LIABILITY%20FOR%20OIL%20POLLUTION%20DAMAGE%20%28RATIFICATION%20AND%20ENFORCEMENT%29%20ACT.pdf) |
| 54 | 2006 | Nigerian Geological Survey Agency (Establishment) Act, 2006 | **source needed** |
| 55 | 2006 | National Boundary Commission (Establishment) Act, 2006 | [NASS 5769](https://nass.gov.ng/documents/download/5769) |
| 56 | 2006 | National Hajj Commission of Nigeria (NAHCON) (Establishment) Act, 2006 NO. 9 2006 | [NASS 5770](https://nass.gov.ng/documents/download/5770) |
| 57 | 2007 | Companies Income Tax (Amendment) Act, 2007 | [NASS 5758](https://nass.gov.ng/documents/download/5758) |
| 58 | 2007 | Federal Inland Revenue Service (Establishment) Act, 2007 - NO. 13 2007 | [PLAC F36](https://placng.org/lawsofnigeria/laws/F36.pdf) |
| 59 | 2007 | Federal Environmental Protection Agency Act (Repealed by the National Environmental Standards and Regulations Enforcement Agency, 2007) CAP. F10 L.F.N. 2004 | [PLAC F10](https://placng.org/lawsofnigeria/laws/F10.pdf) |
| 60 | 2007 | Federal Roads Maintenance Agency (Amendment) Act, 2007 | **source needed** |
| 61 | 2007 | National Agency for The Control of HIV and AIDS (Establishment) Act, 2007 ACT NO. 2 2007 | **source needed** |
| 62 | 2007 | Value Added Tax (Amendment) Act 2007 | **source needed** |
| 63 | 2007 | Chartered Institute of Purchasing and Supply Management of Nigeria (Establishment) Act 2007 - NO. 21 2007 | [NASS 5856](https://nass.gov.ng/documents/download/5856) |
| 64 | 2007 | Federal Judicial Officers (Administration of Pensions) Act, 2007 | [PLAC sn=195](https://placng.org/lawsofnigeria/view2.php?sn=195) |
| 65 | 2007 | Nigeria Extractive Industries Transparency Initiative (NEITI) Act, 2007 | [PLAC sn=415](https://placng.org/lawsofnigeria/view2.php?sn=415) |
| 66 | 2007 | Revised Edition (Laws of The Federation of Nigeria) Act, No. 30 2007 | **source needed** |
| 67 | 2007 | Federal Road Safety Commission (Establishment) Act, 2007 - NO. 22 2007 | [NASS 5898](https://nass.gov.ng/documents/download/5898) |
| 68 | 2008 | Certain Political, Public and Judicial Office Holders (Salaries and Allowances, etc) (Amendment) Act, No. 1, 2008 | [NASS 5855](https://nass.gov.ng/documents/download/5855) |
| 69 | 2008 | Electric Power Sector Reform Act, 2008 | [NASS 5862](https://nass.gov.ng/documents/download/5862) |
| 70 | 2010 | Constitution of The Federal Republic of Nigeria (Third Alteration) Act, 2010 | Out of scope, see decision 4 |
| 71 | 2011 | Electoral (Amendment) Act (No.2), 2011 | [NASS 5904](https://nass.gov.ng/documents/download/5904) |
| 72 | 2011 | Evidence Act No. 18, 2011 | [NASS 5945](https://nass.gov.ng/documents/download/5945) |
| 73 | 2016 | The High Court Of The Federal Capital Territory, Abuja (Number Of Judges) (Amendment) Act, 2016 | [NASS 9411](https://nass.gov.ng/documents/download/9411) |
| 74 | 2017 | Nigeria Institute of Soil Science (Establishment, etc.) Act, 2017 | **source needed** |

## B. Empty files (25)

These hold only a heading and a source link, or one stray line. They look present in the index but contain no law.

### B1. 2004 (18)

- Constitution of the Federal Republic of Nigeria (Promulgation) Act, C23 (out of scope, see decision 4)
- Harmful Waste (Special Criminal Provisions, etc.) Act, H1
- Hides and Skin Act, H3
- Motor Vehicles (Third Party Insurance) Act, M22
- National Agency for Food and Drug Administration and Control Act, N1
- National Film and Video Censors Board Act, N40
- National Population Commission Act, N67
- Nigerian Export Processing Zones Act, N107
- Nigerian Technical Aid Corps Act, N135
- Oil Terminal Dues Act, O8
- Petroleum (Special) Trust Fund Act, P14 (the 1994 file has text)
- Police Act, P19
- Prisons Act, P29
- Public Enterprises Regulatory Commission Act, P39
- River Basins Development Authorities Act, R9
- Surveyors Registration Council of Nigeria Act, S18
- Tafawa Balewa Square Management Act, T1
- Trade (EEC Preferences under the Lome Convention) Act, T10

### B2. Later years (7)

- 2007: Chartered Institute of Bankers of Nigeria Act, No. 5
- 2010: Asset Management Corporation of Nigeria Act; Constitution First and Second Alteration Acts (out of scope, see decision 4)
- 2011: Terrorism (Prevention) Act
- 2016: Advertising Practitioners (Registration) Amendment Act; Pan-African Parliament Treaty Amendment Act

PLAC PDFs for LFN 2004 Acts often follow `https://placng.org/lawsofnigeria/laws/<CAP>.pdf`, for example [P19](https://placng.org/lawsofnigeria/laws/P19.pdf). Where that returns 404, use the link in the index.

## C. Fragments and wrong content (13)

| File | Problem |
| --- | --- |
| `2004/personal-income-tax-act…p8` | 87 words: a few definitions |
| `2004/petroleum-profits-tax-act…p13` | 181 words: fragments |
| `2004/national-parks-service-act…n65` | 95 words: a note on survey bearings |
| `2004/nigerian-railway-corporation-act…n129` | 164 words: bye-laws from no. 92 on |
| `2004/public-enterprises-privatisation…p38` | 125 words: fragments |
| `2004/wireless-telegraphy-act…w5` | Licence forms only |
| `2004/nigerian-tourism-development-corporation-act…n137` | Hotel regulations only |
| `2004/deep-offshore…d3` | Only the 1999 amendment, not the principal Act |
| `2004/nigerian-film-corporation-act…n109` | Contains the Nigerian Football Association Act |
| `2004/agricultural-control-of-importation-act…a-13` | Contains the Agricultural and Rural Management Training Institute Act |
| `2004/university-of-benin-teaching-hospital…u3` | Contains the University of Benin (Transitional Provisions) Act |
| `2004/merchant-shipping-act…m11` | Contains the 2007 Act, not the LFN 2004 one. The 2007 copy also starts with jumbled section headings |
| `2016/bee-import-control…amendment-act` | Contains the principal Act, not the amendment |

There may be more. Phase 1 adds a check that compares each file's arrangement of sections with its body.

## D. In LFN 2004, absent from README and files (21)

| Law | Source |
| --- | --- |
| Central Bank of Nigeria (Establishment) Act (repo has only the 1991 Decree) | [sn=60](https://placng.org/lawsofnigeria/view2.php?sn=60) |
| Centre for Automotive Design and Development Act | [sn=61](https://placng.org/lawsofnigeria/view2.php?sn=61) |
| Civil Aviation (Fire and Security Measures) Act | [sn=70](https://placng.org/lawsofnigeria/view2.php?sn=70) |
| Criminal Procedure Act | [C41](https://placng.org/lawsofnigeria/laws/C41.pdf) |
| Criminal Procedure (Northern States) Act | [PDF](https://placng.org/lawsofnigeria/laws/CRIMINAL%20PROCEDURE%20%28NORTHERN%20STATES%29%20ACT.pdf) |
| Educational Correspondence Colleges Accreditation Act | [sn=125](https://placng.org/lawsofnigeria/view2.php?sn=125) |
| Elections (Registration, etc. of Voters) Act | [E5](https://placng.org/lawsofnigeria/laws/E5.pdf) |
| External Loans (Rehabilitation, Reconstruction and Development) Act | [sn=146](https://placng.org/lawsofnigeria/view2.php?sn=146) |
| Federal Roads Maintenance Agency (Establishment, etc.) Act | [sn=196](https://placng.org/lawsofnigeria/view2.php?sn=196) |
| Immigration and Prisons Services Board Act | [sn=199](https://placng.org/lawsofnigeria/view2.php?sn=199) |
| Institute for Peace and Conflict Resolution (Establishment) Act | [sn=222](https://placng.org/lawsofnigeria/view2.php?sn=222) |
| National Automotive Council Act | [sn=273](https://placng.org/lawsofnigeria/view2.php?sn=273) |
| National Industrial Court Act | [sn=411](https://placng.org/lawsofnigeria/view2.php?sn=411) |
| National Primary Education Commission, etc. Act | [N68](https://placng.org/lawsofnigeria/laws/N68.pdf) |
| News Agency of Nigeria Act | [sn=345](https://placng.org/lawsofnigeria/view2.php?sn=345) |
| Nigerian Accounting Standards Board Act | [sn=403](https://placng.org/lawsofnigeria/view2.php?sn=403) |
| Nigerian Institute of Animal Science Act | [sn=416](https://placng.org/lawsofnigeria/view2.php?sn=416) |
| Nigerian Maritime Labour Act | [sn=407](https://placng.org/lawsofnigeria/view2.php?sn=407) |
| Public Order Act | [P42](https://placng.org/lawsofnigeria/laws/P42.pdf) |
| University of Ilorin Act | [sn=535](https://placng.org/lawsofnigeria/view2.php?sn=535) |
| Workmen's Compensation Act | [W6](https://placng.org/lawsofnigeria/laws/W6.pdf) |

Some of these were enacted after 2004, although PLAC lists them with the 2004 laws. File each under its year of enactment.

**CAP numbers still unidentified:** C5, C14, C42, C43, E3, E23, I2, I5, I24, M12, M18, N8, N33, N36, N103, N125, P4. PLAC has PDFs for C42, I24 and P4, so start there. L5, N39, N91, N131 and R8 are also unused, but L4, N38, N90, N130 and R7 are each used twice, so those are probably mislabelled, not missing.

## E. Post-2004 Acts absent from README and files

### E1. Principal Acts

Sources: PLAC's Acts page (P), the NASS list (N, with its download ID), or as linked.

| Year | Acts |
| --- | --- |
| 2006-2007 | Electoral Act 2006 (N 5794); Institute for Democratic and Legislative Studies Act 2007 (N 5803) |
| 2010-2011 | Electoral Act 2010 (P, N 5804); Tertiary Education Trust Fund Act 2011 (N 5952); Debt Management Bureau Act 2011 (P, N 5956); Customary Court of Appeal of the FCT (Jurisdiction on Chieftaincy Matters) Act 2011 (P, N 5962) |
| 2014 | National Health Act (N 7990); Pension Reform Act (N 9244, year to confirm) |
| 2015 | Administration of Criminal Justice Act (P); Cybercrimes (Prohibition, Prevention, etc.) Act (P); Immigration Act (P); National Tobacco Control Act (P); Trafficking in Persons (Prohibition) Enforcement and Administration Act (P); National Agency for the Great Green Wall Act (P); Federal University Otuoke Act (N 7870); Certified Secretaries and Reporters Act (P); [Violence Against Persons (Prohibition) Act](https://en.wikipedia.org/wiki/Violence_Against_Persons_(Prohibition)_Act_2015) |
| 2017 | Anti-Torture Act (P, N 10051); Credit Reporting Act (P, N 9420); Compulsory Treatment and Care for Victims of Gunshots Act (P); North East Development Commission Act (P); National Senior Citizens Centre Act (P); Legislative Houses (Powers and Privileges) Act (P); National Institute for Cancer Research and Treatment Act (P); National Intelligence Agency Pensions Act (P); Air Force Institute of Technology Act (P); FCT Water Board Act (P); Chartered Institute of Project Managers Act (P); Chartered Institute of Local Government and Public Administration Act (P); Railway Loan (International Bank) Repeal Act (P); Nigeria-Spain Double Taxation Agreement Act (P, year to confirm) |
| 2018-2019 | Federal Competition and Consumer Protection Act 2018 (P); Nigerian Correctional Service Act 2019 (P); Finance Act 2019 (P) |
| 2020-2021 | [Companies and Allied Matters Act 2020](https://en.wikipedia.org/wiki/Companies_and_Allied_Matters_Act,_2020); Nigeria Police Act 2020 (P); Petroleum Industry Act 2021 (P) |
| 2022 | Electoral Act; Money Laundering (Prevention and Prohibition) Act; Terrorism (Prevention and Prohibition) Act; Proceeds of Crime (Recovery and Management) Act; Copyright Act; Nigeria Startup Act; Civil Aviation Act; Nigerian Meteorological Agency Act; Advertising Regulatory Council of Nigeria Act; Pharmacy Council of Nigeria Act; Nigerian Law Reform Commission Act; Nigerian Council for Management Development Act; Raw Materials Research and Development Council Act; Chartered Institute of Social Work Practitioners Act (all P) |
| 2023 | Electricity Act; Nigeria Data Protection Act; Students Loans (Access to Higher Education) Act; National Social Investment Programme Agency Act (all P) |
| 2024-2025 | Nigeria Tax Act 2025 (N 11249); Nigeria Tax Administration Act 2025 (N 11250); Nigeria Revenue Service Act 2025 (N 11251); Joint Revenue Board Act 2025 (N 11247); [Investments and Securities Act 2025](https://sec.gov.ng/documents/1319/Investments_and_Securities_Act_2025_x9rSXtI.pdf); North-Central, North-West, South-East, South-South and South-West Development Commission Acts (P); Nigeria Police Force Training Institutions Act 2025 (N 11298); African Union Convention on Internally Displaced Persons Act 2025 (N 11297) |
| 2026 | Electoral Act 2026 (P, N 11248) |

### E2. Amending and repealing Acts

- 2006: National Park Service (N 5863)
- 2007: Electoral (N 5763); National Automotive Council (N 5853)
- 2010: Electoral (P)
- 2011: Pension Reform (N 5895); Personal Income Tax (P, N 5958); Industrial Training Fund (N 5953)
- 2012: Money Laundering (N 5948)
- 2013: Terrorism (P, N 5951); Court of Appeal (P, N 5961); Transfer of Convicted Offenders (P, N 5950)
- 2015: Electoral (P)
- 2016: Agricultural and Rural Management Training Institute (N 9430)
- 2017: National Institute for Legislative Studies (P); Niger Delta Development Commission (P)
- 2022: Environmental Health Officers (P)
- 2024: Cybercrimes (P); Federal Medical Centres (N 11292) and its No. 3 Act (N 11291)
- 2025: Federal Colleges of Education (N 11289); Nigeria Police Trust Fund (N 11290); Export Prohibition Repeal (N 11293)

Pre-2004 Acts on the NASS list, such as the Environmental Health Officers Act 2002 (N 5859) and the Police Service Commission Act 2001 (N 5775), need checking against their LFN 2004 versions.

### E3. Believed to exist, not confirmed

These come from general knowledge, not from the sources above. Find an official copy before listing them:

- BOFIA 2020; Finance Acts 2020, 2021 and 2023; Climate Change Act 2021
- National Health Insurance Authority Act 2022; Arbitration and Mediation Act 2023; Business Facilitation Act 2022 (done, see below)
- Nigerian Financial Intelligence Unit Act 2018; Discrimination Against Persons with Disabilities Act 2018
- National Minimum Wage Acts 2019 and 2024; Student Loans Act 2024; National Anthem Act 2024

### E4. Out of scope

Annual Appropriation Acts (federal, FCT and NDDC). The README says spent laws are left out.

## F. Subsidiary legislation

Of the 546 files, 302 say "No Subsidiary Legislation", 73 mention some, and 171 say nothing. That statement was copied from lawnigeria.com and may only mean that the site had none.

1. Check the 171 silent files, then sample 30 of the 302, against the PLAC PDFs.
2. If the sample shows errors, check all 302.
3. Keep subsidiary legislation in its parent Act's file under `## Subsidiary Legislation`, as the repo does now.
4. Treat post-2004 regulations from bodies such as CBN, SEC, NAFDAC and NCC as a separate later project.

## Phases

### Phase 1: tooling

- [x] `scripts/audit.py`: report broken README links, unlisted files, almost empty files, duplicate bodies, and sections listed but absent from the body.
- [x] `scripts/import_law.py`: turn a PLAC PDF into the standard template, recording source URL and retrieval date. It checks that no letters or digits are lost, and that sections match the arrangement.
- [x] Install a PDF text extractor: PyMuPDF, in `scripts/.venv`. Some PDFs mix text pages with picture pages. Tesseract reads the clean prose pages; tables and forms are transcribed by hand or marked as not transcribed.
- [ ] Add a `status` field: in force, repealed (by what), or unknown.

### Phase 2: repair what looks present but isn't (B and C, 38 files)

- [ ] Start with the Police Act, NAFDAC Act, Personal Income Tax Act and Petroleum Profits Tax Act.
- [ ] Then the rest of B and C.

Progress, 2026-12-28. 24 of the 38 files were filled, and 3 were replaced by links to the constitution repository. The 24 came from PLAC PDFs:

- **B1:** H1, H3, M22, N1, N40, N67, N107, N135, O8, P14, P19, P29, P39, R9, S18, T1
- **C:** P8, P13, N65, N129, P38, W5, N137, A13
- **Still incomplete, and labelled:** H1 (the PDF drops the start of section 2 (3)) and S8 (the PDF drops the start of general exemption (6))
- **Forms and tables typed from the scans, 2026-12-30:** P19, P29, P39 and the whole duty table in S8. Some pages of PLAC's PDFs sit hidden behind others (P19 page 151, P39 pages 44 and 51, S8 pages 49, 52, 53 and 58); extract every image on a page to see them.

Second batch, 2026-12-28. Ten more files, so only M11 is left. The repo's copy of the Merchant Shipping Act 2007 held about 6% of the Act and had no warning, so it was replaced with the full text from PLAC's M11 PDF:

- **T10, D3, N109, U3:** from PLAC's web pages (`view2.php?sn=`), found through its index. The D3 file held the 1999 amendment decree, which now has its own file in `1999/`.
- **Asset Management Corporation 2010:** from AMCON's copy of the Official Gazette. The 2015, 2019 and 2021 amendments are not in the repo.
- **Terrorism (Prevention) 2011:** from ICNL, compared with the signed copy on the National Assembly site. Labelled as repealed by the 2022 Act.
- **Advertising Practitioners, Bees and Pan-African Parliament amendments 2016:** typed from the National Assembly's signed scans.
- **Chartered Institute of Bankers 2007:** the empty "No. 5" file was a duplicate of the C8 file, which holds the full 2007 Act, so it was removed.

The National Assembly's full list of Acts is at <https://nass.gov.ng/documents/magazine>. Its files download from `/documents/download/N`.

Still to do:

- **M11** (the earlier Merchant Shipping Act, repealed in 2007): no text found. PLAC's M11 PDF and FAO's `nig92406.pdf` both hold the 2007 Act. The 1962 Act is in Gazette supplement No. 89 of 12 November 1962, but the gazettes.africa copy refuses access (401).
- **Merchant Shipping Act 2007, regulations:** pages 212 to 731 of PLAC's M11 PDF hold the subsidiary legislation, with many tables and some picture pages. Not imported.
- **Completeness check of the 534 unlabelled laws, 2026-12-28.** Each law's list of sections was compared with its text.
  - Replaced with full text: Companies and Allied Matters Act (C20), Stamp Duties Act (S8), African Charter Act (A9), Tobacco Smoking (Control) Act (T6), University of Abuja (Amendment) Act 2016.
  - Labelled, still to fix: FCT Abuja Area Courts Act 2010 (sections 31 to 36), Nigerian Civil Aviation Authority Act (N94, wrong text).
  - Standards Organisation of Nigeria Act 2015: sections 5 to 37 typed from the Gazette scan at FAO.
  - The check finds missing sections, not missing words inside a section.
- Read the 24 against their PDFs. The PDFs have scanning errors of their own, such as "feel" for "feet" and "subsection (I)" for "subsection (1)". These were left as they are.

### Phase 3: major laws in current use

- [x] CAMA 2020: all 870 sections and 15 schedules, from the Gazette copy published by the Corporate Affairs Commission. The copies at ICNL and The Nigerian Lawyer are the 2019 bill, not the Act, so they were not used. The Business Facilitation (Miscellaneous Provisions) Act 2022 amended it, and is in its own file; the 2020 text is kept as enacted.
- [x] Business Facilitation (Miscellaneous Provisions) Act 2022: all 11 sections and the Schedule, from the Gazette copy published by SabiLaw. It amends 21 Acts; those files are not marked as amended yet, apart from CAMA 2020.
- [ ] Evidence Act 2011
- [ ] The four 2025 tax Acts, Petroleum Industry Act 2021, Electricity Act 2023
- [ ] Electoral Act 2026, Data Protection Act 2023, Police Act 2020, FCCPA 2018, Cybercrimes Act and its amendment

### Phase 4: finish LFN 2004 (A and D)

- [ ] Section A in table order, then section D.
- [ ] Identify the unidentified CAP numbers.

### Phase 5: remaining post-2004 Acts (E), then subsidiary legislation (F)

### Every imported law

1. Confirm title, year and Act or CAP number against the source.
2. Compare the section count with the arrangement of sections.
3. Read it against the source, especially numbers, penalties and dates. OCR text needs a full read.
4. Add it to the README under its year, and mark laws it repeals. Keep the repealed text.
5. If the text is not from a Gazette copy, put this directly under the title: `> **Unofficial copy.** Source: <PLAC or National Assembly>, <URL>, retrieved <date>. Not checked against the Official Gazette.`
6. If the law is repealed, put this directly under the title: `> **Repealed** by <law>, <year>.` Label it in the README too.
7. Run the audit and the linter. Commit in small batches by letter or year.

## Decisions made (2026-12-28)

1. **Repealed laws:** keep them, labelled as repealed, with the repealing law named where known. Update the README, which currently says they are left out.
2. **Unofficial copies:** PLAC and National Assembly copies are acceptable when no Gazette copy is found, but must be clearly labelled as unofficial (see "Every imported law").
3. **Appropriation Acts:** leave them out, including supplementary, amendment, FCT and NDDC budgets. Add a README note saying so, with a link to where they are published. Finance Acts stay in scope because they change tax law.
4. **Constitution:** leave out the Constitution and all its alterations. They are kept in [nigerian-constitution](https://github.com/mykeels/nigerian-constitution), and the README links there.

## Decisions needed

1. **Year folders:** file by year of enactment, with LFN 2004 Acts staying in `2004/` (recommended)?

**Terms of use, checked 2026-12-28:** PLAC posts a copyright line but no terms against reuse. Section 3 (b) of the Copyright Act 2022 says official legislative texts are not eligible for copyright, "except their compilations". So copy individual laws to fill gaps, but don't mirror PLAC's whole collection.

## Done when

- The audit reports no broken links, unlisted files or empty files.
- Every title in PLAC's LFN 2004 index has a file or a recorded reason for its absence.
- Every section E1 Act has a file or is marked "source needed".
