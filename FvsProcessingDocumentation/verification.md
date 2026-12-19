# Verification of ModelStructure_FVS.Rmd against the codebase

This file tracks the verification of each factual statement of `FvsProcessingDocumentation/ModelStructure_FVS.Rmd` against the source code of this repository. The sections follow the headings of the document, with the rendered section number and the lines of the Rmd that the section covers (line numbers of the Rmd after the corrections made for sections 2 and 3 of OpenQuestions.md; the statements in the rows were checked at commit `4ee54d7` plus the description fixes of lines 339, 341 and 1272, and some have since been corrected). The document is not changed by this work; discrepancies are recorded here.

## Method and legend

Each statement is checked by reading the cited or relevant source files (and, where noted, by running code). Results:

- **V**: verified; the code agrees with the statement.
- **X**: contradicted; the code disagrees with the statement (an error in the document).
- **P**: partly correct, imprecise or incomplete; the note says what differs.
- **N**: not checkable against the codebase (history, people, external documents, opinion).
- **D**: a statement about the document itself (cross-reference, structure), checked within the document.

On 2026-12-18 the fitted coefficient values were removed from the Rmd (the user's decision of 2026-12-17, `OpenQuestions.md` section 1), and on 2026-12-18 the constants of the fire behavior models (the user's decision of 2026-12-18). The rows that quoted such values were changed to name the terms or the symbols only; the evidence columns keep the file and lines of the values. On 2026-12-18 the Rmd line numbers of all rows and the `OpenQuestions.md:N` references were renumbered to the files of that date (commit caa0d784); the `OpenQuestions.md:N` references were renumbered again for section 5.

On 2026-12-19 the wording of the Rmd was revised to remove generic software jargon (mainly in the rFVS section of chapter 8 and in chapter 11); the statements that the rows check were not changed, except where a row says so.

Section status: *not started*, *in progress*, *done*.

## Progress summary

<!-- SUMMARY -->

Sections: 633 done, 0 in progress, 0 not started (of 633).

Statements checked: 1261 — V 1079, X 23, P 77, N 44, D 38.

Contradicted statements (X):

- UPDATE Subroutine - Tree List Update Arrays, row 2 (Rmd 563–647): OMORT(,,) and ONTCUR(,,): REAL(2,3,MAXSP), "accumulated mortality by size/species" and "current stand totals by size/species"
- SETUP Subroutine - Indexing Arrays, row 2 (Rmd 765–829): IREF(): CONTRL, INTEGER(MAXTRE), "reference index work array"
- SETUP Subroutine - Indexing Arrays, row 3 (Rmd 765–829): SETUP uses ISP, DBH ("secondary sort within species") and PROB ("to identify zero-prob records")
- CUTS Subroutine - Thinning Arrays, row 3 (Rmd 842–936): ONTREM(,,): REAL(2,3,MAXSP), "removal accumulator by size/species"
- 2.1.1 Programming Language, Comments, and Debugging, row 7 (Rmd 955): INITRE calls DBPRSE or DBALL "to schedule debug requests to the activity table", and DBCHK checks "the activity table"
- File Opening and I/O Management, row 4 (Rmd 1150–1176): JONEWF unit 92, permanent copy of the GENRPT file
- Keyword and Option Processing, row 4 (Rmd 1281–1337): ICFLAG: local, "transformed activity code for logic control"
- Tree Data Reading, row 4 (Rmd 1348–1434): ISCT: "Species sort control: start index, count, pointer"
- 3.1.1 Input and output file subroutines, row 3 (Rmd 1614): "If there are over 200 different reports saved in the file, then the file is converted to a permanent file and saved for post-projection pro
- 3.1.1 Input and output file subroutines, row 12 (Rmd 1624–1758): JOMPDK unit 9, MPB plot scratch file
- 3.1.1 Input and output file subroutines, row 15 (Rmd 1624–1758): JONEWF unit 92, local in GENRPT
- 3.3.2 Keyword record processing auxiliary subroutines, row 12 (Rmd 1910): On STOP, KEYRDR calls GRSTOP, an entry of ERRGRO, "to close database connections, close any open file units, set an appropriate return code,
- 3.5.1 Stand and tree data input subroutines, row 2 (Rmd 2173): "If an SQL statement fails or a token cannot be replaced, a message is written … and the error severity is set so that FVS stops processing 
- 3.7.1 Final initialization subroutines, row 7 (Rmd 4165): FVS calls NATCRZ to write the cycle 0 information for the National Cruise Program
- 3.7.1 Final initialization subroutines, row 9 (Rmd 4169): The maximum number of tree records is 3000 "(2000 in the ORGANON-FVS variants)"; MAXTP1 is 3001 "(2001 in ORGANON-FVS variants)"
- Event Monitor and Harvest, row 2 (Rmd 4301–4384): ONTREM(): OUTCOM, REAL(MAXTRE), "trees removed by thinning (TPA)"
- Growth and Mortality, row 4 (Rmd 4393–4471): OMORT(): REAL(MAXTRE), "mortality trees per acre by tree"
- Regeneration Establishment, row 2 (Rmd 4614–4667): MAXTRE: "3000 in all variants"
- 4.2.1.2.2 Growth estimation and calibration, row 5 (Rmd 8371): "Diameter growth is estimated and then scaled to a 10-year basis for rescaling in subroutine UPDATE"
- 4.2.1.2.3.14 The SMHGDG equations of OP, PN and WC, row 4 (Rmd 8883): "AVHT … (5/FINT)·AVH + ((FINT − 5)/FINT)·ATAVH, where ATAVH is the average height at the end of the cycle"
- 4.3.2 Mortality auxiliary subroutines, row 2 (Rmd 10838–10838): MULTS is used by MORTS to retrieve MORTMULT multipliers
- 7.1 Event monitor logic and structure, row 4 (Rmd 13266–13299): Table 7-1: codes 109 (BTOPHT), 1001 ("constant number 1 … stored in the first location of array PARMS"), 6 (GT), 0
- 7.1 Event monitor logic and structure, row 7 (Rmd 13302–13341): Table 7-2: 1002 (10, "second location of PARMS"), 107 (BBA), 205 (ABA), 1001 (1, first location), 10904, 0

All of these have been corrected in `ModelStructure_FVS.Rmd` since the check; the two rows of section 7.1 on 2026-12-18.

---

### Front matter (title, citation, abstract)

Rmd lines 1–43. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2–6 | Title, authors (Dixon and Crookston), "Revised: October 5, 2018" | D | The date in the YAML (October 5, 2018) does not match the citation at line 38 ("2016 … Revised: June 29, 2016"). |
| 2 | 38 | Citation: internal report, FMSC Fort Collins, 128 p. | N | Publication facts; the page count is that of the original report, not of this document. |
| 3 | 40 | The document covers the base model, including the regeneration establishment and event monitor extensions | P | The document now also has full chapters on ORGANON, the Database, Fire and Fuels, Economics and Cover extensions. In the code, the event monitor is part of the base model (`base/evmon.f`, `base/algevl.f` and others in every source list), not a separate extension directory. |
| 4 | 40 | The document discusses common programming tasks of maintenance and enhancement | D | Sections such as "Steps in adding a new event monitor variable to FVS" exist. |

### About the Authors

Rmd lines 44–49. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 46 | Biography of G. E. Dixon (degrees, positions, retirement 2008) | N | Personal history. |
| 2 | 48 | Biography of N. L. Crookston (degrees, positions, retirement 2015) | N | Personal history. The event monitor source names him as its author (`vbase/evtstv.f:9`, "NL CROOKSTON - AUG 1982 - MOSCOW, ID"), which is consistent with the statement. |

### Acknowledgement

Rmd lines 50–53. Status: *done*.

No factual statements about the code.

### About this Guide

Rmd lines 54–57. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 56 | The document is a technical guide for model developers and a supplement to the two user's guides | N | Purpose of the document. Editorial: "This document a technical supplement" is missing "is". |

### How to use this Guide

Rmd lines 58–65. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 60 | The EFVS Guide and the Keyword Guide can be downloaded from the FMSC web site | N | External documents. |
| 2 | 62 | Variant overview documents are on the same web site | N | External documents. |
| 3 | 64 | Suppose, the exercise guides and FVSOnline; FVSOnline replaces Suppose and can run on a local machine | N | External software; not in this repository. |
| 4 | 64 | Suppose is legacy software (maintenance ended April 2020, on request); FVSOnline replaces it; the Complete Package includes the FVS graphical user interface | V | Corrected on 2026-12-19 (the text said that Suppose is available from the FMSC web site). FVS software page of the Forest Service (https://www.fs.usda.gov/fvs/software), read through a web fetch. |

## 1 Introduction

Rmd lines 66–71. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 68 | FVS is used extensively in the United States | N | Usage. The code also has two Canadian variants, BC and ON (`bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt`). |
| 2 | 68 | User's guides (Dixon 2002, Van Dyck and Smith-Mateja 2000) and variant overviews (e.g. Keyser and Dixon 2008) exist | N | External documents. |
| 3 | 68 | This document covers the base model, the regeneration establishment and event monitor extensions, with some mention of other extensions such as the database extension | P | Out of date: the document has full chapters on the Database (11), Fire and Fuels (12), Economics (13) and Cover (14) extensions and on ORGANON (9). |
| 4 | 70 | Chapters 3, 4 and 5 are in the order that FVS processes a stand | V | `base/fvs.f`: initialization (INITRE to EVTSTV(-1), lines 88–359), the cycle loop (labels 40–41, lines 363–421), then the final summary (lines 426–468). |
| 5 | 70 | The roadmap lists the chapters | P | The roadmap omits chapters 12 (Fire and Fuels), 13 (Economics), 14 (Cover), 15 (Literature Cited) and the appendices. All links in the paragraph resolve in the rendered page. |
| 6 | 70 | There are two ORGANON-FVS variants | V | OC and OP; each source list includes 26 `organon/` files (`bin/FVSoc_sourceList.txt`, `bin/FVSop_sourceList.txt`). |
| 7 | 70 | The database extension includes SQLite input and output | V | `dbsqlite/` (with `sqlite3.c`) is in all 25 source lists. |

## 2 General Flow Overview

Rmd lines 72–111. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 74 | The processing sequence is discussed in section 3.4 of the EFVS guide | N | External document. |
| 2 | 76 | FVS can process one stand or many stands in one run | V | `base/main.f90`: MAIN calls FVS in a loop until the return code is not 0; each call of FVS processes one stand (`base/fvs.f`). |
| 3 | 76 | A parallel run processes all stands to a common stopping year, stops, and resumes later | V | A major stop point (`--stoppoint=code,year,file`) stores each stand in the stop point file and ends it; the next call starts the next stand (`base/cmdline.f:426-456`); `--restart=file` resumes the stored stands (`base/cmdline.f`, fvsRestart). |
| 4 | 78 | The PPE was removed about 2012 and replaced by stop and restart | P | No PPE source is compiled in the US variants. A PPE stub, `base/exppe.f` ("ENTRY EXTERNAL REFERENCES FOR THE PARALLEL PROCESSING EXTENSION"), is still in the BC and ON source lists. The date is not checkable (no history in the clone). |
| 5 | 80 | A multiple stand serial run repeats the single stand sequence for each stand | V | `base/main.f90` loop; `base/fvs.f` starts each stand with ICYC = 0 and INITRE (`base/fvs.f:88-96`). |
| 6 | 82 | There are three phases: initialization, cycling, summarization | V | `base/fvs.f`: lines 88–359, 363–421, 426–468. |
| 7 | 99 | In the IE build, the insect and pathogen models other than root disease, and ORGANON, are stubs | P | The IE source list links the stubs `exbm.f`, `exbrus.f`, `exbudl.f`, `exdfb.f`, `exdftm.f`, `exmpb.f` and `exorganon.f`, and the full root disease model (`rd/`). It also links the full dwarf mistletoe model (`mistoe/`, with `misintie.f`), which is a pathogen model, so "other than root disease" should also exclude dwarf mistletoe. |
| 8 | 99 | Figure 2-2 shows the routines of the projection cycle at the top level although GRINCR and GRADD call them | D | Figure data `figures/fvs_sequence_data.js` (ieFlow); the box checks against the IE source were done when the figure was built (0 errors). |

### Subroutine summary tables and arrays

Rmd lines 112–115. Status: *done*. Introductory sentence only.

#### Subroutine Summary Tables

Rmd lines 116–117. Status: *done*. Heading only.

The include lists of these tables were compared with the INCLUDE statements of the IE build (file found through `bin/FVSie_sourceList.txt`). The tables list a subset of the includes; a row is marked V when every listed include is present.

##### Main Control Flow Functions

Rmd lines 118–149. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 122–132 | FVS: main driver of the projection; includes PRGPRM, ARRAYS, PLOT, CONTRL, OUTCOM, PDEN, ECON, WORKCM; returns IRTNCD | V | `base/fvs.f:1` `SUBROUTINE FVS(IRTNCD)`; the eight includes are exactly those of lines 23–44. |
| 2 | 122–133 | INITRE: initializes the run and processes keywords and options | V | `vbase/initre.f:5-6` ("PROCESSES OPTIONS AND INITIATES THE PROGNOSIS RUN"); 17 includes. |
| 3 | 122–134 | TREGRO: growth routine called each cycle; includes PRGPRM, CONTRL; calls GRINCR and GRADD | V | `base/tregro.f:11-14`, calls GRINCR (`base/tregro.f:43`) then GRADD (line 52). Its header comment says "CALLED FROM \*\*MAIN\*\*"; the caller is subroutine FVS (`base/fvs.f:376`). |

##### Growth and Mortality Processing Functions

Rmd lines 150–184. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 152–184 | GRINCR: computes growth and mortality; includes PLOT, ARRAYS, CONTRL, PDEN; outputs DG (YR basis), HTG, WK2 | V | `base/grincr.f:15-39` (9 includes, the four listed among them). |
| 2 | 152–184 | GRADD: adds the increments; includes ARRAYS, COEFFS, CONTRL; outputs updated DBH, HT and DG scaled to the cycle length | V | `base/gradd.f:17-35`; DBH and HT are updated by UPDATE, which GRADD calls (`base/gradd.f:180`). |
| 3 | 152–184 | UPDATE: adds the increments, deducts mortality, computes volumes; includes ARRAYS, COEFFS, CONTRL; outputs HT, DBH, PROB, WK6, OMORT | V | `base/update.f:15-30`; assigns HT, DBH, PROB, WK6, OMORT; calls VOLS (`base/update.f:108`). |
| 4 | 152–184 | MORTS: variant-specific mortality; output WK2 | V | One `morts.f` per variant (IE: `ie/morts.f`). |

##### Stand Density and Statistics Functions

Rmd lines 185–219. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 187–219 | DENSE: stand density statistics; includes PLOT, ARRAYS; outputs BA, TPROB, RELDEN, RMSQD, AVH, PCT, RELDSP, DR016, RELDM1, OLDBA, PCCF, PTPA, PTPAA, BAAA, PRDA, PTBAA, PTBALT | V | `base/dense.f:15-39`. All outputs are assigned in DENSE except PCT, set by PCTILE (`base/dense.f:244`, `273`), and PTBAA and PTBALT, set by PTBAL (`vbase/ptbal.f:153`), which DENSE calls (`base/dense.f:280`). |
| 2 | 187–219 | NOTRE: trees per acre from the sampling design; includes PRGPRM, ARRAYS; uses BAF, FPA, BRK, PI | V | `base/notre.f` header and includes (lines 16–25). |
| 3 | 187–219 | SETUP: index pointers for the species sort; outputs IND1, ISCT, ITRN | V | `base/setup.f` header ("SET UP THE INDEX POINTERS FOR IND1"); IND1, ISCT and ITRN are assigned. |
| 4 | 187–219 | STATS: statistics of the input data (means, standard deviations, confidence intervals) | V | `base/stats.f` header; calls TVALUE for Student's t. The header says "CALLED FROM \*\*MAIN\*\*". |

##### Thinning and Management Functions

Rmd lines 220–239. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 222–239 | CUTS: thinning; includes ARRAYS, CONTRL, PLOT; outputs WK3 removed trees, WK4 current trees per acre, WK5 and WK6 removed merchantable cubic and board foot volume, PROB, ONTREM | V | `vbase/cuts.f:16-43` (includes) and `216-221` (WK3–WK6 definitions). |

##### Distribution and Utility Functions

Rmd lines 240–274. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 242–274 | PCTILE(N, INDEX, CHAR, PERCNT, TOT): percentiles; INDEX in descending order; TOT is the sum | V | `base/pctile.f:1-25`. |
| 2 | 242–274 | DIST: diameters at the percentile points (ATTR 1–5) and the largest diameter (ATTR 6); INS | V | `base/dist.f:6-13` (90, 70, 50, 30 and 10 percentiles, in that order). |
| 3 | 242–274 | COMP: species-tree class composition; ATTR(MAXSP,3), CMP(4), ICMP(4) | V | `base/comp.f` declarations. |
| 4 | 242–274 | COMCUP: compresses the tree list and removes zero-PROB records; updates ITRN, IREC1 | V | `base/comcup.f`: deletes records with PROB ≤ 1E-5 through TREDEL, then compresses when a COMPRESS request is found. |

#### Main Control Flow Arrays

Rmd lines 275–276. Status: *done*. Heading only.

The array tables were checked with a parser of the COMMON blocks and declarations of the `.F77` files of the IE source list (scratchpad script `ver/commons.py`, 1,687 variables): the common block, the type and the dimensions of each row were compared with the source, and the description with the definition comment of the include file and the code.

##### FVS Subroutine - Main Simulation Driver

Rmd lines 277–366. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 281–360 | Common blocks and types of ICYC, NCYC, IY, NPLT, MGMID, ITRN, IREC1, FINT, BA, TPROB, RELDEN | V | All 11 match the declarations (`common/CONTRL.F77`, `common/PLOT.F77`; NPLT CHARACTER\*26 and MGMID CHARACTER\*4 in /PLTCHR/). |
| 2 | 339 | ICYC: 0 at inventory time, 1 to NCYC in the cycles, NCYC + 1 for the final output | V | `base/fvs.f:92`, `367`, `431` (uncommitted fix). |
| 3 | 341 | IY: cycle boundary years | V | `common/CONTRL.F77:191-192` (uncommitted fix). |
| 4 | 338 | IRTNCD: 0 OK, 1 error, 2 run ended | V | `common/GLBLCNTL.F77` comment: 0 continue, 1 error, 2 STOP on the keyword file or end of the restart file; also −1 when no start-up has happened. |
| 5 | 344–345 | ITRN: total number of tree records; IREC1: projectable records input, set in INTREE | V | `common/CONTRL.F77:157`, `187`. |
| 6 | 346 | FINT: cycle length in years | V | Set by GRINCR (`base/grincr.f:65-66`). The source comment (`common/PLOT.F77:81`, "INITIALIZED IN INITRE, UPDATED IN DISPLY") is out of date. |
| 7 | 347–349 | BA, TPROB, RELDEN (CCF) | V | `common/PLOT.F77:62`, `187`, `153`; computed in DENSE. |

##### INITRE Subroutine - Initialization Arrays

Rmd lines 367–461. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 371–455 | Common blocks and types of DBH, HT, PROB, ISP, ICR, SITEAR, SDIDEF, ASPECT, SLOPE, ELEV, IND1, ISCT, WK1–WK7 | V | All match (`common/ARRAYS.F77`, `common/PLOT.F77`, `common/CONTRL.F77`). |
| 2 | 371–455 | Descriptions: ASPECT in radians, SLOPE as a proportion, ELEV in hundreds of feet, ICR in percent, ISP numeric species code | V | `common/PLOT.F77:50`, `179`, `79`; `common/ARRAYS.F77:123`, `177`. |
| 3 | 371–455 | The table is about INITRE and gives IND1 and ISCT as outputs | P | IND1 and ISCT are set by SETUP (`common/CONTRL.F77:166`), which subroutine FVS calls after INITRE (`base/fvs.f:158`), not INITRE. The tree arrays (DBH, HT, PROB, ISP, ICR) are read by INTREE, which INITRE calls (`vbase/initre.f:664`). |
| 4 | 371–455 | SITEAR: site index by species (base age 50 or variant-specific) | V | `common/PLOT.F77:171`. |

#### Growth and Mortality Arrays

Rmd lines 462–463. Status: *done*. Heading only.

##### GRINCR Subroutine - Growth Increment Calculation

Rmd lines 464–558. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 468–552 | Common blocks and types of DBH, HT, ISP, ICR, DG, HTG, WK2, IMC, PCT, BA, RELDEN, AVH; DEBUG local | V | All match. |
| 2 | 533 | DG is on the YR basis: 10 years in most variants, 5 years in NC, OC, OP and SN | V | `DATA YR` in each variant's `blkdat.f`: 5.0 in nc, oc, op, sn; 10.0 in the other 21. |
| 3 | 534–535 | HTG: height increment for the cycle; WK2: mortality in trees per acre for the cycle | V | `common/ARRAYS.F77:121`; mortality from MORTS. |
| 4 | 536 | IMC: 1 desirable, 2 acceptable, 3 live cull | V | `common/ARRAYS.F77:132`. |
| 5 | 537 | PCT: percentile in the basal area distribution | V | `common/ARRAYS.F77:201`; set through PCTILE in DENSE. |
| 6 | 540 | AVH: top height, the average height of the 40 trees per acre with the largest DBH | V | `base/dense.f:281-297`. The definition comment (`common/PLOT.F77:61`, "CURRENT AVERAGE STAND HEIGHT") is less precise. |

##### UPDATE Subroutine - Tree List Update Arrays

Rmd lines 559–653. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 563–647 | Common blocks and types of HT, HTG, DBH, DG, PROB, WK2, CFV, BFV, MCFV, WK6, FINT, IMC | V | All match. |
| 2 | 563–647 | OMORT(,,) and ONTCUR(,,): REAL(2,3,MAXSP), "accumulated mortality by size/species" and "current stand totals by size/species" | X | Both are REAL(7) in /OUTCOM/ (`common/OUTCOM.F77:25`): "MORTALITY/ACRE/YEAR WITH DISTRIBUTION" and "CURRENT NUMBER OF TREES WITH DISTRIBUTION" (lines 107–110). The distribution is the percentile points loaded by PCTILE and DIST; OMORT(7) is the total (`base/update.f:93`). No array of the include files is dimensioned (2,3,MAXSP). |
| 3 | 563–647 | HT is increased by HTG; PROB is reduced by WK2; DBH is increased by DG/BRATIO | V | `base/update.f:72-76` (mortality capped at PROB). |
| 4 | 563–647 | WK6: mortality volume (cubic feet) | P | WK6 is the mortality volume per year, WKI × CFV / FINT (`base/update.f:74`); the FINT row of the same table says so correctly. |
| 5 | 563–647 | BFV: board foot volume per tree (Scribner) | P | BFV is TVOL(2), Scribner, unless the board foot method METHB of the species is 9, when it is TVOL(10), International ¼-inch (`vvolume/fvsvol.f:505-509`). |
| 6 | 563–647 | CFV, BFV, MCFV are computed in VOLS | V | `common/ARRAYS.F77:52-57`; UPDATE calls VOLS (`base/update.f:108`). |

#### Stand Density and Statistics Arrays

Rmd lines 654–655. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 654 | Heading | D | — |

##### DENSE Subroutine - Density Calculation Arrays

Rmd lines 656–760. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 660–754 | Common blocks and types of DBH, PROB, HT, ISP, ICR, BA, TPROB, RELDEN, RMSQD, AVH, PCT, RELDSP, SDIDEF, LBKDEN, DG | V | All 15 match. |
| 2 | 660–754 | Descriptions: RMSQD quadratic mean diameter, RELDSP CCF by species, LBKDEN backdating flag, DG used for backdating | V | `common/PLOT.F77:157`, `160`; `common/CONTRL.F77:211`; LBKDEN is tested 11 times in `base/dense.f`. |
| 3 | 660–754 | SDIDEF is an array of DENSE | P | `base/dense.f` does not reference SDIDEF. |

##### SETUP Subroutine - Indexing Arrays

Rmd lines 761–835. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 765–829 | Common blocks and types of IND1, IND2, ITRN, IREC1, KOUNT, IBEGIN | V | All match. ISCT(,1) and ISCT(,2) are given as INTEGER(MAXSP); they are the two columns of ISCT(MAXSP,2), which is correct. |
| 2 | 765–829 | IREF(): CONTRL, INTEGER(MAXTRE), "reference index work array" | X | IREF is INTEGER(MAXSP) (`common/CONTRL.F77:26`): "INDEX TO ORDER OF OCCURRENCE OF SPECIES IN SPECIES ORDERED SORT LIST (IND1). SET IN INTREE" (line 164). |
| 3 | 765–829 | SETUP uses ISP, DBH ("secondary sort within species") and PROB ("to identify zero-prob records") | X | `base/setup.f` uses only IREC1, IREF, KOUNT, IBEGIN and IND2, and sets IND1, ISCT and ITRN (lines 26–64). It does not reference ISP, DBH or PROB, and it does not sort by diameter. (The ISP comment "CONVERTED TO NUMERIC CODE IN SETUP", `common/ARRAYS.F77:177`, is also out of date.) |
| 4 | 765–829 | ITRN: total number of tree records, set in SETUP | V | `base/setup.f:62`, `ITRN = LAST`. |

#### Thinning and Management Arrays

Rmd lines 836–837. Status: *done*. Heading only.

##### CUTS Subroutine - Thinning Arrays

Rmd lines 838–942. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 842–936 | Common blocks and types of DBH, HT, PROB, ISP, CFV, BFV, WK3, WK4, WK5, WK6, IND1, PCT, BA, RELDEN | V | All match. |
| 2 | 842–936 | WK3 removed trees per acre; WK4 current trees per acre; WK5 and WK6 removed merchantable cubic and board foot volume, WK6 can be preloaded with the proportion to cut | V | `vbase/cuts.f:196`, `216-221`. |
| 3 | 842–936 | ONTREM(,,): REAL(2,3,MAXSP), "removal accumulator by size/species" | X | ONTREM is REAL(7) in /OUTCOM/ (`common/OUTCOM.F77:25`), "NUMBER OF TREES REMOVED IN THINNING WITH DISTRIBUTION" (line 111). |
| 4 | 842–936 | BFV: board foot volume (Scribner) | P | Scribner unless METHB = 9 (International ¼-inch); see the UPDATE table. |
| 5 | 842–936 | PCT is used by CUTS | V | `common/ARRAYS.F77:201` (temporary storage for summary distributions in CUTS). |

### 2.1 Overall Model Design and Control

Rmd lines 943–946. Status: *done*. Introductory sentence only.

#### 2.1.1 Programming Language, Comments, and Debugging

Rmd lines 947–964. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 949 | History: FORTRAN IV, FORTRAN V, FORTRAN 77; PC version about 1985 | N | History. |
| 2 | 949 | The code contains Fortran 90, 95 and 2003 constructs | V | Free-form `base/main.f90` and `base/version.f90`; `bind(c)` (Fortran 2003) in `base/apisubs.f` and `base/cmdline.f`. |
| 3 | 949 | FVS is fully compatible with a compiler that supports the 2003 standard | N | Not testable here; the build uses gfortran with `-cpp` preprocessing (`bin/makefile`), and C sources are also compiled (SQLite, FOFEM, API glue). |
| 4 | 949 | Supported on Windows, Linux and Unix systems such as macOS; build approaches on the wiki | P | `bin/makefile` supports GNU make with gfortran/gcc and a MinGW cross-prefix (`mingw64=1`, lines 47–49). The wiki is external. |
| 5 | 951 | Comments describe each subroutine and document the date it was last changed | P | 195 of the 197 `base/*.f` files carry an `$Id$` keyword, which git does not expand; 93 have a date or revision comment. The date of the last change is generally not recorded in the code. |
| 6 | 953 | Debug output is written to the main output file and is turned on by DEBUG, by subroutine or globally, by cycle or for all cycles | V | Debug WRITE statements use JOSTND; DEBUG processing at `vbase/initre.f:1067-1087`. |
| 7 | 955 | INITRE calls DBPRSE or DBALL "to schedule debug requests to the activity table", and DBCHK checks "the activity table" | X | The debug requests are not in the activity (option) table of /OPCOM/. DBALL and DBPRSE call DBADD, which stores the requests in the debug stack (/DBSTK/ and /DBCHR/, `common/DBSTK.F77`); DBCHK reads the same stack (`base/dball.f`, `base/dbadd.f`, `base/dbchk.f`). |
| 8 | 955 | A local logical DEBUG is set true when debug is on for the subroutine and cycle | V | `base/dbchk.f` header: "LDEBG IS RETURNED TRUE IF YES". |
| 9 | 957 | VARMRT is variant-specific, called only from MORTS, and receives DEBUG | V | `varmrt.f` in ne, ca, cs, cr, ec, ws, ls, sn and canada/on; called only from MORTS, `CALL VARMRT(SUMTRE,DEBUG,SUMKIL)` (e.g. `sn/morts.f:561`); VARMRT does not call DBCHK. |
| 10 | 957 | FINDAG is called from several routines and receives DEBUG | V | `ie/findag.f:1-2` (DEBUG is an argument; no DBCHK call); called from CRATET (calibration), REGENT and COMCUP in IE. |
| 11 | 959 | DBCHK takes a lot of time, so DEBUG is passed into tree loops | N | Performance claim; consistent with the code pattern. |
| 12 | 961 | NODEBUG is processed by DBINIT | V | `vbase/initre.f:2435-2438`. |
| 13 | 963 | DEBUG keyword: field 1 cycle (below 0 or above MAXCYC becomes 0, all cycles); field 2 blank calls DBALL, else DBPRSE; INITRE then calls DBCHK; field 3 sets JOSTND | V | `vbase/initre.f:1067-1087` (the line citations of the document are exact). |

#### 2.1.2 Passing Data throughout the program

Rmd lines 965–984. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 967 | PLOT holds plot-level variables (slope, aspect, elevation, basal area); ARRAYS holds tree arrays (DBH, HT, PROB) | V | `common/PLOT.F77`, `common/ARRAYS.F77`. |
| 2 | 967 | Labeled COMMON blocks are the same across all variants | P | One copy of each COMMON include serves all variants, with two exceptions: `ak/common/ESCOMN.F77` (AK) and `canada/bc/ESHAP.F77` (BC). The dimensions differ by variant through PRGPRM and ESPARM, which have 25 copies each. |
| 3 | 967 | Variable definitions are given as comments in each COMMON block | P | Most blocks have them; some have empty definitions, e.g. `common/DBSTK.F77` (ALLSUB, ITOP, MAXLEN, MAXTOP, SUBNAM have no text). |
| 4 | 969 | COMMON blocks support stop and restart | V | PUTSTD and GETSTD write and read the COMMON variables (see chapter 8). |
| 5 | 971 | CICOM is used in the CI variant | P | CICOM is in the CI, TT and BC source lists and is included by `ci/*.f` and by `fire/ci/fmcba.f` and `fire/tt/fmcba.f`, so the TT fire model also uses it. |
| 6 | 971 | EMCOM is used in the EM variant | P | Included by `em/*.f` and `fire/em/fmcba.f`; also listed in the BC and ON source lists. |
| 7 | 971 | GGCOM is used in variants that use the GENGYM logic | P | GGCOM is in all 25 source lists and is included by routines of IE, UT, TT and CR (and others), not only by GENGYM routines (CR `gemdg.f`). |
| 8 | 971 | TWIGCOM is used in variants that use the Twigs logic | V | In the CS, LS, NE, ON and BC lists; included by `ne/balmod.f`, `ne/grinit.f`, `ne/badist.f` and `canada/on/crown.f`. |
| 9 | 971 | ORGANON is used in the two ORGANON variants | V | Only in the OC and OP lists. |
| 10 | 971 | The variant-specific COMMON blocks are very small | P | CICOM 22, EMCOM 18, GGCOM 46 and TWIGCOM 17 lines, but ORGANON.F77 has 226 lines. |
| 11 | 973 | PRGPRM and ESPARM set the dimensions, the number of species and "the FVS sequence numbers for which species will automatically regenerate (sprout)" | P | PRGPRM sets MAXTRE, MAXSP, MAXCYC and others (`ie/common/PRGPRM.F77`). ESPARM sets only NDBHCL and NSPSPE, the number of sprouting species; the species sequence numbers are ISPSPE in /ESCOMN/, set by DATA statements in the variant's `blkdat.f` (e.g. `bm/blkdat.f:82`). |
| 12 | 977 | Some code, especially in the insect and disease extensions, is implicitly typed | V | Files without IMPLICIT NONE: mistoe 1, rd 1, wsbwe 2, dfb 1, dbsqlite 1, organon 1; none in base and vbase. |
| 13 | 979 | "Two other techniques are used…" | D | Only one technique (EQUIVALENCE) is then described. EQUIVALENCE is still used: base 11 files, vbase 1, estb 5, strp 5, rd 3, wsbwe 4, dftm 4, lpmpb 1, covr 1. |
| 14 | 981 | Work arrays are in WORKCM, dimensioned by MAXSP or MAXTRE | V | `common/WORKCM.F77`: IWORK1(MAXTRE), WORK1(MAXTRE), WORK2(MAXSP), WORK3(MAXTRE), with their uses documented. |
| 15 | 983 | The 2-character variant code is VARACD in CONTRL.F77 | V | `common/CONTRL.F77:7`, `39` (in /CONCHR/), definition at line 349. |

#### 2.1.3 General Model Architecture

Rmd lines 985–994. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 987 | Stand and tree data can come from a database or from the keyword and tree files; the keyword file is still required, except when a restart file is used | V | DBSSTANDIN and DBSTREESIN (`vdbsqlite/`); `--restart=file` replaces `--keywordfile` (`base/cmdline.f`, fvsSetCmdLine and fvsRestart). |
| 2 | 991 | Activities are scheduled by year, by cycle, or by an IF-THEN-ENDIF condition | V | `base/opnew.f:19` ("IDT = THE DATE, CYCLE, OR A ZERO (ALL CYCLES)"); events through EVIF/EVPOST. |
| 3 | 991 | Activities are tagged "DONE", "NOT DONE" or "CANCELLED" | P | The activity listing shows "DELETED OR CANCELED" and "NOT DONE" (`base/oplist.f:80-81`); a done activity is shown with the year it was done (`base/opdon2.f:8`). The code spells "CANCELED". |
| 4 | 993 | Tree data is in /ARRAYS/; PROB(i) is the trees per acre of record i | V | `common/ARRAYS.F77:209`. |

#### 2.1.4 Code Organization and Linking Considerations

Rmd lines 995–1002. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 997 | About 25 variants, used or under development in the United States | P | There are 25 source lists (`bin/FVS*_sourceList.txt`), of which 23 are US variants (including HI) and 2 Canadian (BC, ON). |
| 2 | 999 | For each extension there is a base subroutine named EX…, e.g. EXFIRE, holding the external references; to link an extension, replace the EX routine with the extension's code | V | `base/ex*.f`: exbgc, exbm, exbrus, exbudl, exclim, excov, exdbs, exdbsqlite, exdfb, exdftm, execon, exestb, exfert, exfire, exmist, exmpb, exorganon, exppe, exrd, exsv. The IE list links exbm, exbrus, exbudl, exdfb, exdftm, exmpb and exorganon and the full fire, mistletoe, root disease, cover, economics and database models. |
| 3 | 999 | EXTREE is the only EX-named base routine that is not a container of external references | V | Among `base/ex*.f`, only `base/extree.f` (example trees) is not a stub. Added on 2026-12-18: the paragraph now says that every source list of this repository links the FFE (all 25 name `fire/base/fmin.f`, none names `base/exfire.f`). |
| 4 | 1001 | The default maximum number of tree records is 3000 | P | MAXTRE is 3000 in 22 of the 25 PRGPRM files; it is 4000 in BC and 6000 in ON (and in HI). |
| 5 | 1001 | MAXTRE should not be below about 1000 and should be a multiple of 3 for record tripling | P | Advice (N). The BC value, 4000, is not a multiple of 3. |

#### 2.1.5 Accessing Tree Records

Rmd lines 1003–1079. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1005 | The tree list holds up to 3000 records by default | P | See 2.1.4 row 4 (BC 4000, ON 6000). |
| 2 | 1007 | ITRN, in /CONTRL/, is the number of tree records; records are indexed 1 to ITRN | V | `common/CONTRL.F77:187`. |
| 3 | 1011–1024 | QMD loop example | D | Illustrative code; not from a source file. |
| 4 | 1026 | Three arrays of /ARRAYS/ (IND, IND1, IND2) support looping by size and species | V | All three are in /ARRAYS/ (`common/ARRAYS.F77:9`). |
| 5 | 1028 | IND is sorted by descending diameter | V | `common/ARRAYS.F77:135-136`. |
| 6 | 1030 | IND1 is divided into one sector per species; ISCT(i,1) and ISCT(i,2) point to the first and last record of species i, and are 0 when there are none | V | `base/setup.f:33-54`; ISCT is zeroed by LNKINT and SPESRT (`base/lnkint.f:23-24`, `base/spesrt.f:30-31`). |
| 7 | 1032–1078 | Species loop example from DGF | V | Matches `ie/dgf.f:443-520` (CONSPP, the tree loop through IND1, the ln(DDS) equation and the bound −9.21); the document copy omits some intermediate statements. |

### 2.2 The Main FVS Routine

Rmd lines 1080–1139. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1082 | PROGRAM MAIN is in `base/main.f90`; it handles `--version` and `--build-info` before any initialization, using the FVSVERSION module | V | `base/main.f90`; the makefile derives the version, remote, organization, branch, hash and date from git (`bin/makefile:69-87`). |
| 2 | 1082 | MAIN calls fvsSetCmdLine, which is in the CMDLINE source | V | `base/cmdline.f:39`. |
| 3 | 1082 | MAIN calls FVS, which processes everything, and MAIN is the only unit that executes STOP | V | No compiled file other than `base/main.f90` has a STOP statement (the STOP statements in `wsbwe/bweerr.f`, `dfb/dfbincr.f`, `dftm/tmschd.f` and `metric/rd/rdincr.f` are in files that no source list compiles). |
| 4 | 1082 | At the end MAIN calls fvsGetICCode, the highest condition code set by ERRGRO and RCDSET, and stops with 10, 20, 30, 40 or 50 for codes 1 to 5, or 0 | V | `base/errgro.f:660` (ENTRY fvsGetICCode), `base/rcdset.f:23`, `base/main.f90` (STOP 10 … STOP 50). |
| 5 | 1082 | The top-level organization was introduced about 2010 for the shared library | N | History. |
| 6 | 1084–1128 | The list of initialization tasks of FVS, in order | V | `base/fvs.f`: restart branch (lines 79–87; code 7 to label 19, other codes to label 41), INITRE (96), cycle boundaries (104–131), extension option lists and activity schedule (141–154), SETUP (158), NOTRE (162), RDMN1/MPSDLP/DFBINV (166–174), stop point 7 (185), SDICLS and CRATET (196–197), ESFLTR (201), CWIDTH and VOLS (207–211), percentile distributions (234–259), EXTREE (284), cover (288–301), STATS (307), DBSREFERENCE, GHEADS, DISPLY, PRTRLS, SVSTART, FVSSTD (311–337), root disease and blister rust (346–352), LSTART false (355), EVTSTV(-1) (359). |
| 7 | 1130–1134 | Cycling and summarization phases; FVS returns to MAIN, which calls it for the next stand until no stands are left | V | `base/fvs.f:363-468`; `base/main.f90` loop. |
| 8 | 1136 | LSTART is true during initialization and false after it | V | `base/fvs.f:90`, `355`. |

## 3 Projection Initialization Phase

Rmd lines 1140–1143. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1142 | Initialization: defaults, keywords, tree data input, dubbing, expansion to per-acre values, calibration; a bare-ground run may have no tree data | V | `base/fvs.f:88-359` (INITRE, NOTRE, CRATET); SETUP sets ITRN = 0 when IREC1 is 0 (`base/setup.f:26-28`). |

### Initialization arrays

Rmd lines 1144–1147. Status: *done*. Introductory sentence only.

#### File Opening and I/O Management

Rmd lines 1148–1179. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1150–1176 | IREAD unit 15, ISTDAT 2, JOLIST 3, JOSTND 16, JOSUM 4 (all /CONTRL/) | V | `ie/blkdat.f:58` (`DATA IREAD,ISTDAT,JOLIST,JOSTND,JOSUM,JOTREE/15,2,3,16,4,8/`). |
| 2 | 1150–1176 | JOSUME unit 13, in /ECON/ | V | `ie/blkdat.f:241`; opened in `base/filopn.f:231`. |
| 3 | 1150–1176 | JOSCRT unit 93, the GENRPT scratch file, local | P | `base/genrpt.f:26`. JOSCRT is in the COMMON block /GENRCM/ declared in GENRPT (line 15), not a local variable; the file is `<keyword file>_genrpt.txt` (line 39). |
| 4 | 1150–1176 | JONEWF unit 92, permanent copy of the GENRPT file | X | No variable JONEWF exists in the code (no match in any `.f` or `.F77` file), and no file is opened on unit 92. |
| 5 | 1150–1176 | KOLIST unit 30, FVSSTAND/National Cruise file, in /FVSSTDCM/ | P | KOLIST is in /FVSSTDCM/ (`common/FVSSTDCM.F77:16`); its default is 27 (`ie/blkdat.f:243`); NATCRZ sets 30 (`vbase/natcrz.f:95`), and the TREELIST/FVSSTAND options can set it from a field (`vbase/prtrls.f:202-207`). |
| 6 | 1150–1176 | JOCALB unit 13, calibration statistics (CALBSTAT) | P | GRINIT sets JOCALB = 0 (`ie/grinit.f:220`); the CALBSTAT keyword sets it to JOSUME (13) or to field 1 (`vbase/initre.f:2963-2964`). |

#### Parameter Initialization

Rmd lines 1180–1276. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1184–1270 | Common blocks and types of LSTART, LFLAG, ICYC, NCYC, IY, SITEAR, SDIDEF, BAMAX, IFOR, KODFOR, ITYPE, KODTYP, ASPECT, SLOPE | V | All 14 match. |
| 2 | 1251 | ICYC during initialization (uncommitted fix) | V | `base/fvs.f:92`, `176-181`, `203`. |
| 3 | 1249–1250 | LSTART: initialization flag; LFLAG: "control flag for initialization" | V | `common/CONTRL.F77:266` (LSTART); LFLAG "SIGNALS INITRE TO WRITE A HEADING" (line 233), set true at `base/fvs.f:91` and false after calibration. |
| 4 | 1249–1270 | BAMAX: maximum basal area; IFOR forest subscript; KODFOR forest code; ITYPE habitat subscript; KODTYP habitat code | V | `common/CONTRL.F77:68`; `common/PLOT.F77:95`, `132`, `122`, `133`. |

#### Keyword and Option Processing

Rmd lines 1277–1343. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1281–1337 | TABLE in /KEYCOM/, CHARACTER\*8(ISIZE), ISIZE = 150 | V | `common/KEYCOM.F77:6-11`. |
| 2 | 1281–1337 | IEVACT, IEVNTS(MAXEVT,3), IPHASE, LOPEVN in /OPCOM/ | V | `common/OPCOM.F77`; IEVACT is (MAXEVA,6). |
| 3 | 1281–1337 | MYACTS and IACTK are local | V | Local arrays of the option routines (e.g. `base/mults.f:36`). |
| 4 | 1281–1337 | ICFLAG: local, "transformed activity code for logic control" | X | ICFLAG is in /CONTRL/ (`common/CONTRL.F77`), defined as the "INDEX TO CUTTING ALGORITHM IN CURRENT CYCLE" (1 no thinning, 2 automatic, 3–9 the thinning types; lines 117–121). |

#### Tree Data Reading

Rmd lines 1344–1440. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1348–1434 | Common blocks and types of DBH, HT, PROB, ISP, ICR, IMC, NORMHT, IND1, IND2, ISCT, ITRN, IREC1, IREC2, ABIRTH | V | All 14 match. |
| 2 | 1348–1434 | NORMHT: normal height of top-killed trees, in hundredths of a foot | V | `common/ARRAYS.F77:195`; `base/htgstp.f:168` (`NORMHT(I)=IFIX(H*100.+.5)`). |
| 3 | 1348–1434 | IREC2: first dead record; dead records from IREC2 to MAXTRE | V | `common/CONTRL.F77:159`. |
| 4 | 1348–1434 | ISCT: "Species sort control: start index, count, pointer" | X | ISCT(MAXSP,2) holds the first (,1) and the last (,2) position of each species in IND1 (`common/CONTRL.F77:166`; `base/setup.f:38-40`); there is no count or pointer column. The other tables of the document describe it correctly. |
| 5 | 1348–1434 | ABIRTH: tree age or birth year | V | `common/ARRAYS.F77:46`. |

#### Model Calibration

Rmd lines 1441–1532. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1445–1526 | Common blocks and types of WK2, DG, HTG, RHCON, DGCON, LBKDEN, BA, TPROB, RELDEN, RMSQD, AVH, PCT, RELDSP | V | All 13 match. |
| 2 | 1445–1526 | WK2: ln(basal area increment) during calibration | P | DGF stores ln(DDS), the change in squared inside-bark diameter (proportional to basal area increment), in WK2 (see the code of 2.1.5). The definition comment says WK2 passes the DBH from DGDRIV to DGF during calibration (`common/ARRAYS.F77:226-227`). |
| 3 | 1445–1526 | DG: 10-year periodic increment | P | DG is on the YR basis: 5 years in NC, OC, OP and SN (`DATA YR` in `blkdat.f`). |
| 4 | 1445–1526 | RHCON small-tree height constants; DGCON large-tree diameter constants | V | `common/COEFFS.F77:93`, `65`. |

#### Final Initialization

Rmd lines 1533–1599. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1537–1593 | Common blocks and types of CFV, BFV, MCFV, WK3, CRWDTH, INS(6), LSTATS, IFST | V | All 8 match. |
| 2 | 1537–1593 | CRWDTH computed each cycle in CWIDTH; INS example-tree indices; IFST reload flag; LSTATS set by STATS | V | `common/ARRAYS.F77:61`; `common/CONTRL.F77:142-144`; `vbase/initre.f:1324`. |
| 3 | 1537–1593 | BFV: board foot volume (Scribner) | P | Scribner unless METHB = 9 (International ¼-inch), `vvolume/fvsvol.f:505-509`. |

### 3.1 Opening the necessary input and output files

Rmd lines 1600–1611. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1602 | Without a keyword file on the command line, FVS prompts for 6 file names | V | `base/filopn.f`: prompts for the keyword (line 115), tree data (170), main output (183), tree list (199), summary (212) and auxiliary/CHEAPO (226) files. |
| 2 | 1602 | FVSOnline (fvsOL) runs FVS through rFVS and gives the keyword file name | N | External software. |
| 3 | 1604 | DSNIN defaults to FVS_Data.db and DSNOUT to FVSOut.db | V | `dbsqlite/dbsblkd.f:15-16`. |
| 4 | 1608 | For a bare-ground run, the tree file name should be NUL and the NOTREES keyword "must also be included" | P | If no projectable tree record is read and NOTREES was not given, INITRE writes warning 8 and invokes NOTREES automatically (`vbase/initre.f:280-290`). A blank tree file name opens no file (`base/filopn.f:174-178`). |
| 5 | 1610 | Default output names when "NUL" or a blank is entered | P | A blank name gives the default (`.out`, `.trl`, `.sum`, `.chp`; `base/filopn.f:188`, `204`, `217`, `230`); FILOPN has no special handling of "NUL" (it is passed to the open as a name). |
| 6 | 1610 | With the keyword file on the command line, the names use the suffixes .out, .trl, .chp and .tre | V | `base/filopn.f:46`, `68`; the tree file `.tre` is formed in INTREE (`base/intree.f:174`). The summary file uses `.sum` (Table 3-2). |

#### 3.1.1 Input and output file subroutines

Rmd lines 1612–1801. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1614 | fvsSetCmdLine calls GENRPT to initialize the multiple report file | V | `base/cmdline.f:61`. GENRPT's initialization only sets JOSCRT = 93 and the counters; the file `<keyword>_genrpt.txt` is opened at the first GETID or GETLUN call (`base/genrpt.f:26-57`). |
| 2 | 1614 | At the end of each stand the reports are written to the output in sequence | V | Entry GENPRT (`base/genrpt.f`), called at the end of FVS (`base/fvs.f`). |
| 3 | 1614 | "If there are over 200 different reports saved in the file, then the file is converted to a permanent file and saved for post-projection processing" | X | GENRPT has no such logic: GENPRT copies each report to JOSTND and then closes the file with `status='delete'` (`base/genrpt.f:94`), whatever the number of reports. |
| 4 | 1616 | fvsSetCmdLine calls FILOPN to open the keyword and output files; FILOPN uses MYOPEN | V | `base/cmdline.f:212`; `base/filopn.f:231` and others. |
| 5 | 1618 | MYOPEN once had system-dependent code; FVS uses modern Fortran since about 2005 | N | History. |
| 6 | 1620 | openIfClosed is in the FILOPN source, is used by PRTRLS, and opens with POSITION='append' using the keyword file prefix and the given suffix | V | `base/filopn.f:279`, `300`; `vbase/prtrls.f:212`. |
| 7 | 1622 | Base unit numbers are in BLKDAT; establishment units in ESBLKD | V | E.g. `ie/blkdat.f:58`; JOREGT 17 in `estb/esblkd.f` and `strp/esblkd.f`. |
| 8 | 1622 | CLIN uses OPEN(NEWUNIT=…) | V | `clim/base/clin.f:118`. |
| 9 | 1624–1758 | Table 3-1, base and FFE units: ISTDAT 2, JOLIST 3, JOSUM 4, JOSCRN 6, JOTREE 8, JOSUME 13, IREAD 15, JOSTND 16, JCOUT 30, JSNOUT 35, JLOUT(1–3) 36–38, JSVOUT 90, JSVPIC 91, JOSCRT 93, JSTASH 71, JDSTASH 72, JOREGT 17, FNO 101, JCVNOH 24 | V | DATA statements and assignments (`ie/blkdat.f`, `fire/base/fmin.f`, `fire/base/fminit.f`, `base/svkey.f`, `base/svinit.f`, `base/genrpt.f:26`, `base/cmdline.f`, `estb/esblkd.f`, `estb/esaddt.f`, `covr/cvinit.f`). Added on 2026-12-18: the description of unit 30 (JCOUT) now says that MOREOUT sets the unit but FMHIDE, the only routine that writes to it, is never called (`fire/base/fmhide.f`, `fire/base/fmin.f:956-961`). |
| 10 | 1624–1758 | Table 3-1, root disease units: IRUNIT 18, IOUNIT 22, IRGEN(2) 24, IMCOUT 26, IBBOUT 27 | V | `rd/rdblk1.f`, `rd/rdinit.f:182` (ITEMP3), `rd/rdin.f`, `rd/rdinca.f`. |
| 11 | 1624–1758 | Table 3-1, insect and blister rust units: JOMPB 7, JODFTM 10, JODFEC 11, JODFB 19, JODFBX 21, JBMCYC 25, JOWSBW 26, JBMTRE 27, JBMBKP 28, JBMLPY 29, JOMPBX 29, JBMVOL 30, JOWE 40, JOBWP1–8 41–48, ICIN 55, IDTOUT 56, IDCOUT 57 | P | The values match the sources (`lpmpb/mpblkd*.f`, `dftm/tminit*.f`, `dfb/dfbint.f`, `dfb/dfbin.f`, `wwpb/bminit.f`, `wwpb/bmppin.f`, `wsbwe/bweint.f`, `wpbr/brblkdso.f:87`), but none of the directories lpmpb, dftm, dfb, wsbwe, wpbr and wwpb is in any current source list; every variant links the EX stubs. |
| 12 | 1624–1758 | JOMPDK unit 9, MPB plot scratch file | X | No variable JOMPDK exists in the code. |
| 13 | 1624–1758 | JOCALB unit 13 | P | GRINIT sets 0; the CALBSTAT keyword sets JOSUME (13) or field 1 (`vbase/initre.f:2963-2964`). |
| 14 | 1624–1758 | KOLIST unit 27 in /FVSSTDCM/; KOLIST unit 30 local in NATCRZ (CRUZFILE) | P | Unit 27: `ie/blkdat.f:243`. Unit 30 is set in `vbase/natcrz.f:57`, `95` (file `.ncp`), but no source list compiles `vbase/natcrz.f`; BC and ON compile `canada/bc/natcrz.f`, which has no KOLIST, and NATCRZ is called only from `canada/on/cuts.f`, which no source list compiles (ON compiles `vbase/cuts.f`). The unit is therefore not used by any build. |
| 15 | 1624–1758 | JONEWF unit 92, local in GENRPT | X | No variable JONEWF exists, and GENRPT opens only unit JOSCRT. |
| 16 | 1624–1758 | JOSCRT local in GENRPT | P | In COMMON /GENRCM/ declared in GENRPT (`base/genrpt.f:15`). |
| 17 | 1624–1758 | BGC extension units 60–78 | N | The BGC extension's source is not in this repository (only the stub `base/exbgc.f`). |
| 18 | 1762–1797 | Table 3-2: default suffixes .key, .out, .tre, .trl, .sum, .chp | V | See rows 5 and 6 of section 3.1. |
| 19 | 1800 | Database connections are made when DATABASE – END is processed | V | DBSIN is called from the keyword processing (Database Extension). |

#### 3.1.2 Input and output file auxiliary subroutines

Rmd lines 1802–1813. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1806 | REVISE returns the date of the last git commit at build time from FVSVERSION, or "unknown" | V | `vbase/revise.f` (`REV = FVSVER_DATE`); `base/version.f90:48`; `bin/makefile:88`, `105`. |
| 2 | 1808 | UNBLNK removes blanks and returns the length | V | `base/unblnk.f`. |
| 3 | 1810 | RCDSET sets the error severity (10, 20 or 30); its second argument says whether the run ends | P | RCDSET(IC, LRETRN) sets the condition code ICCODE to IC when IC is larger (FILOPN passes 3), and sets return code 1 when LRETRN is false (`base/rcdset.f`). The values 10–50 are the exit statuses that MAIN derives from ICCODE 1–5. |
| 4 | 1812 | KEYFN, an entry in KEYRDR, saves the keyword file name, used for output names and the CASES table | V | `base/keyrdr.f:173`; KeywordFile column of the CASES table (`dbsqlite/dbscase.f:220`, `267`). |

### 3.2 Initializing parameters to their starting values

Rmd lines 1814–1819. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1816 | FVS calls INITRE at the start of each stand | V | `base/fvs.f:96`. |
| 2 | 1818 | Three steps: defaults, keywords, dependent defaults | V | GRINIT (`vbase/initre.f:179`), the keyword loop, SITSET (`vbase/initre.f:469`). |

#### 3.2.1 Parameter initialization subroutines

Rmd lines 1820–1827. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1822 | INITRE calls the variant-specific GRINIT for the defaults | V | `vbase/initre.f:179`; one `grinit.f` per variant. |
| 2 | 1826 | INITRE calls the variant-specific SITSET for the dependent defaults (site index, SDI) | V | `vbase/initre.f:466-469`; one `sitset.f` per variant. |

#### 3.2.2 Parameter initialization auxiliary subroutines

Rmd lines 1828–1841. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1832 | BLKDAT is a variant-specific BLOCK DATA with the species codes | V | `ie/blkdat.f:1` (`BLOCK DATA BLKDAT`). |
| 2 | 1834 | ESBLKD is a BLOCK DATA for the establishment model, not variant-specific | P | `BLOCK DATA ESBLKD`; there are two versions, `estb/esblkd.f` (full model) and `strp/esblkd.f` (partial model), which differ. |
| 3 | 1836 | DBSINIT, called by INITRE, turns off the database tables and clears the case identifier, without opening a connection | V | `vbase/initre.f:196`; the IE DBSINIT sets CASEID = "" and all table switches to 0. |
| 4 | 1838 | FMINIT loads at run time; MISINTCR is the mistletoe initialization of CR | V | `fire/base/fminit.f`; `mistoe/misintcr.f` in `bin/FVScr_sourceList.txt:717`. |
| 5 | 1838 | INITRE calls ESINIT, MPBINT, DFBINT, TMINIT, BWEINT, CVINIT, RDINIT, MISIN0, MISINT, BRINIT, ISSTAG, FMINIT, SVINIT, ECINIT, DBSINIT, CLINIT, and OPINIT and RANSED | V | `vbase/initre.f:180-197`, in this order after GRINIT. |
| 6 | 1840 | OC and OP initialize ORGANON variables in GRINIT | V | `oc/grinit.f:57` (ORGANON.F77), `340` ("INITIALIZE ORGANON VARIABLES"). |

### 3.3 Processing keyword record requests

Rmd lines 1842–1845. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1844 | Keyword processing is echoed unless NOECHO is used | V | NOECHO is option 5651 in `vbase/initre.f`; the echo writes test LKECHO. |

#### 3.3.1 Keyword record processing subroutines

Rmd lines 1846–1851. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1848 | INITRE checks the fields; a rejected record is echoed by KEYDMP and ERRGRO writes the error; with PARMS no field checking | V | KEYDMP and ERRGRO calls throughout `vbase/initre.f`; PARMS records go to OPNEWC. |

##### 3.3.1.1 Keyword records that can be dealt with once

Rmd lines 1852–1859. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1854 | BAMAX, DEFECT and CWEQN are dealt with once by INITRE | V | Sections at `vbase/initre.f:2756`, `4187`, `710`; none calls OPNEW. |
| 2 | 1858 | NUMCYCLE, TIMEINT, CYCLEAT, NOTRIPLE, NUMTRIP, RANNSEED, NOTREES, STATS, STRCLASS and NOAUTOES are dealt with once | V | `vbase/initre.f` sections at lines 830, 560, 5661, 2452, 2739, 2711, 2951, 1321, 3737 (calls KSSTAG), 2848 (calls ESNOAU); none calls OPNEW. |
| 3 | 1858 | INVYEAR, TFIXAREA, LOCATE, MODTYPE, TREEFMT and SPCODES are dealt with once; COMMENT is handled in KEYRDR | V | `vbase/initre.f:1009`, `843`, `4038`, `3743`, `670`, `2398`; COMMENT has no INITRE option section. |

##### 3.3.1.2 Keyword records that transfer control to another part of FVS for processing

Rmd lines 1860–1865. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1862 | COMPUTE transfers control to EVUSRV; FMIN to FMIN | V | `vbase/initre.f:1299` (EVUSRV), `3727` (FMIN). |
| 2 | 1864 | Extension keyword processors: BGCIN, BMPPIN, BRIN, BWEIN, CVIN, CLIN, DBSIN, DFBIN, DFTMIN, ESIN, FMIN, MISIN, MPBIN, ORIN, RDIN | P | INITRE calls the 13 others. BGCIN is retired ("BGC EXTENSION HAS BEEN RETIRED", `vbase/initre.f:4055-4056`). BMPPIN is called only from `metric/ppbase/ppin.f` (the PPE); the stand-level WWPB keywords are read by BMIN (`vbase/initre.f:4867-4872`). |

##### 3.3.1.3 Keyword records that need to be scheduled

Rmd lines 1866–1871. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1870 | COMPRESS and RESETAGE are scheduled | V | `vbase/initre.f:2908` (OPNEW), `3289` (OPNEW or OPNEWC). |
| 2 | 1868 | TREELIST does not support PARMS | V | The TREELIST section calls only OPNEW (`vbase/initre.f:1017`). |

###### 3.3.1.3.1 Scheduling the Option

Rmd lines 1872–1875. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1874 | INITRE calls KEYRDR; OPNEW posts checked records and OPNEWC posts PARMS records, with an option code, year and parameters; codes are listed in OPLIST | V | `base/opnew.f`, `base/opnewc.f`; `base/oplist.f` (ITRSL1 table). |

###### 3.3.1.3.2 Retrieving and Processing the Option

Rmd lines 1876–1885. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1878 | Processing routines hold their codes in MYACTS and use OPFIND, with the entries OPGET and OPDONE | V | `base/opfind.f:1`, `45`, `166`; e.g. `base/mults.f:36`. |
| 2 | 1878 | Dispositions "DONE", "NOT DONE", "DELETED OR CANCELLED" | P | The listing strings are "DELETED OR CANCELED" and "NOT DONE" (`base/oplist.f:80-81`); a done activity shows its year. |

#### 3.3.2 Keyword record processing auxiliary subroutines

Rmd lines 1886–2073. Status: *done*. All 101 `file:line` citations of the section resolve, and the cited lines were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1890 | DUNN is variant-specific and translates Dunning site codes (Region 5) entered with SITECODE | V | `dunn.f` in ca, ie, nc, so, ws; called from the SITECODE section when field 2 is 7 or less (`vbase/initre.f:3397-3407`). |
| 2 | 1894 | FFIN processes the FERTILIZ keyword | V | `base/ffin.f:8-9`. |
| 3 | 1896 | FNDKEY uses TABLE, loaded in BLOCK DATA KEYWDS, in /KEYCOM/ | V | `base/keywds.f:1`; `common/KEYCOM.F77`. |
| 4 | 1898 | FORKOD sets IFOR and KODFOR (both in /PLOT/), with a default when the code is missing or invalid | V | `common/PLOT.F77:95`, `132`. |
| 5 | 1900 | GETSED gives a seed that is passed to RANSED, an entry in RANN | V | `base/rann.f:51`. |
| 6 | 1902 | RANNSEED: field 1 of 0 calls GETSED, an even seed is increased by 1, a blank field restarts from the stored seed; ESIN processes it inside ESTAB with ESRNSD "in the same way"; the generators are independent | V | All citations match (`vbase/initre.f:2711-2718`, `base/rann.f:51-61`, `estb/esin.f:542-546`, `strp/esin.f:516-520`, `estb/esrann.f:50-58`). |
| 7 | 1902 | "The stored seed is 55329 … and INITRE restarts the generator from it at the start of each stand" | P | RANSED with a seed also stores it in SS (`base/rann.f:59`), so after a RANNSEED a later stand restarts from that seed, not from 55329. ESRNSD stores the seed in ESS0 only, not in ESSS (`estb/esrann.f:56-57`), so a later blank RANNSEED in ESTAB restarts from 55329: the two are not handled exactly "in the same way". |
| 8 | 1904 | HABTYP sets ITYPE and KODTYP (in /PLOT/) with a default | V | `common/PLOT.F77:122`, `133`. |
| 9 | 1906 | KEYDMP writes a rejected keyword record | V | Called with ERRGRO in the INITRE rejection branches. |
| 10 | 1908 | KEYOPN opens a file for the OPEN keyword | V | The OPEN section of INITRE calls KEYOPN. |
| 11 | 1910 | KEYRDR reads in character and real formats and detects PARMS | V | `base/keyrdr.f` (KODE < 0 for PARMS, `vbase/initre.f:131-140`). |
| 12 | 1910 | On STOP, KEYRDR calls GRSTOP, an entry of ERRGRO, "to close database connections, close any open file units, set an appropriate return code, and return" | X | KEYRDR does not call GRSTOP: it writes STOP and returns KODE = 3 (`base/keyrdr.f:59-63`); INITRE then sets return code 2 and returns (`vbase/initre.f:141-144`). GRSTOP (`base/errgro.f:656-658`) only sets the return code to ICCODE, and it is called only from `metric/ppbase/ppin.f`, which no source list compiles. |
| 13 | 1912 | COMMENT is handled in KEYRDR before any other keyword and is not in the keyword table | V | `base/keyrdr.f:83-98`; not in `base/keywds.f`. |
| 14 | 1914–1916 | KSSTAG processes STRCLASS; fields 1–7 and defaults (LPRNT on, GAPPCT 30, SSDBH 5, SAWDBH 25, CCMIN 5, TPAMIN 200, PCTSMX 30); ISSTAG sets them; RQSSTG is never called | V | `base/ksstag.f:32-76`; `base/isstag.f:30-37`, `46-51`; no CALL RQSSTG in the compiled sources. |
| 15 | 1918–1920 | LBAGLR reads AGPLABEL; LBDSET writes the default label set; LBSPLR reads SPLABEL | V | AGPLABEL and SPLABEL sections of INITRE call LBAGLR and LBSPLR. |
| 16 | 1924–1926 | SDEFLN processes BFFDLN and MCFDLN; SDEFET schedules MCDEFECT and BFDEFECT | V | The four INITRE sections call SDEFLN or SDEFET. |
| 17 | 1928 | SPDECD decodes a species number, alpha code, group name, or 0 for all | V | Used by DEFECT, SPCODES, CWEQN and the species keywords. |
| 18 | 1930 | SVKEY processes the SVS keyword | V | The SVS section of INITRE calls SVKEY. |
| 19 | 1932–1934 | TRNASP multiplies the aspect by 0.0174533; TRNSLO divides the slope by 100 | V | `base/trnasp.f`, `base/trnslo.f` (TRNSLO also sets a negative slope to 0, as the STDINFO table says). |
| 20 | 1936 | LOCATE stores TLAT, TLONG, ISTATE, ICNTY; FORTYP's California test; EVTSTV sets LAT, LONG, STATE, COUNTY when ICYC ≤ 1; NE and CS FORKOD set TLAT and TLONG by forest | V | `vbase/initre.f:4040-4048`, `vbase/fortyp.f:1117-1129`, `vbase/evtstv.f:299-308`, `ne/forkod.f:185-208`, `cs/forkod.f:171-186`. |
| 21 | 1938 | MODTYPE: field 1 to IMODTY in CR only; field 2 unused; field 3 forest type, above 999 constant (LFLAGV); FORTYP checks it | V | `vbase/initre.f:3745-3791`, `cr/ccfcal.f:136-142`, `vbase/setcubicdflts.f:143`, `vbase/fortyp.f:139-172`, `190`. |
| 22 | 1940 | STDIDENT and MGMTID: NPLT 26 characters, ITITLE, MGMID (A4, default NONE); written by GHEADS, OPLIST and DBSCASE | V | `vbase/initre.f:977-1007`, `2792-2801`; `ne/grinit.f:208`, `221`; `vbase/gheads.f:39-40`, `82`; `base/oplist.f:121`; `dbsqlite/dbscase.f:256-273`. |
| 23 | 1942–1966 | STDINFO fields 1–9, their variables and the cited lines | V | `vbase/initre.f:884-975` and the cited lines. |
| 24 | 1970–1996 | Defaults of IFOR, ELEV and SLOPE for the 24 variants | V | All 72 values match the IFOR, ELEV and SLOPE assignments of each variant's `grinit.f`. |
| 25 | 2008–2015 | SITECODE processing (single species, group, all species, Dunning codes); SITSET of NE; STNDSI | V | `vbase/initre.f:3317-3410`, `ne/sitset.f:184-203`, `base/grincr.f:191-196`. |
| 26 | 2017–2047 | DESIGN: equation {3.3.2.1}, defaults BAF 40 (62.5 in AK), FPA 300, BRK 5.0, IPTINV and NONSTK −9999, SAMWT, GROSPC | V | `base/notre.f:43-69`; the BAF, FPA, BRK and GROSPC defaults of all 24 `grinit.f` files; `vbase/initre.f:324-381`, `797-828`. |
| 27 | 2049–2072 | GROWTH fields IDG, FINT, IHTG, FINTH, FINTM; IFINT and IFINTH are set by GRINIT and DBSSTANDIN, not by the keyword | V | `vbase/initre.f:851-882`, `common/CONTRL.F77:134-141`, and the cited NE lines. |
| 28 | 1955 | STDINFO field 9: code 0 (natural origin, the default) or 1 | V | Corrected on 2026-12-19 (the text read "0 for natural origin and 1"). `vbase/initre.f:911-922`. |

### 3.4 Processing event monitor instructions

Rmd lines 2074–2079. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2076 | The event monitor limits are set by a PARAMETER statement at the beginning of OPCOM | V | `common/OPCOM.F77:9-11` (MAXEVT, MAXPRM, MXCACT, MXEXPR, MXLREG and others). |
| 2 | 2078 | MXEXPR is 2000; EVCOMP keeps the first 2000 characters; ALGEXP gives FVS05; PARMS expressions give FVS04 | V | `common/OPCOM.F77:11`, `23`; `base/evcomp.f:48-64`; `base/algexp.f:153`, `180`; `base/opnewc.f:92-96`; `base/evtact.f:192-197`. Crookston (1990) and the keyword guide are external. |

#### 3.4.1 Processing an IF-THEN-ENDIF expression

Rmd lines 2080–2106. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2082 | An event is an IF record, a logical expression, THEN, the activities, and ENDIF | V | EVIF, EVTHEN and EVEND (below). |
| 2 | 2084–2092 | Coding rules for expressions, from Crookston (1990) | N | External document; the rules are consistent with the expression compiler ALGEXP/ALGCMP but were not tested one by one. |
| 3 | 2094–2102 | Example 1 of Crookston (1990) | N | External document. |
| 4 | 2105 | AGPLABEL and SPLABEL relate activity groups to stand policies; THEN and ALSOTRY groups are alternatives | V | LBAGLR and LBSPLR; ENTRY EVALSO in `base/evtact.f:43`. |

##### 3.4.1.1 IF-THEN-ENDIF subroutines

Rmd lines 2107–2118. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2109–2111 | INITRE calls EVIF on IF; EVIF closes an open sequence with EVEND when LOPEVN is true, checks the maximum number of events (ERRGRO), calls EVCOMP and sets LOPEVN | V | `base/evif.f:44`, `51`, `72`, `78`. |
| 2 | 2115 | THEN calls EVTHEN, an entry of EVTACT, which stores the event-activity links in IEVACT | V | `base/evtact.f:78`, `107`. |
| 3 | 2117 | ENDIF calls EVEND, an entry of EVTACT, which increments the event number | V | `base/evtact.f:246`, `266` (`IEVT=IEVT+1`); `vbase/initre.f:2947`. |

##### 3.4.1.2 IF-THEN-ENDIF auxiliary subroutines

Rmd lines 2119–2132. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2121–2131 | ALGSPP checks species codes; EVKEY is used by ALGKEY for user-defined variables; EVMKV creates a variable; KEYDMP; UPCASE | V | `base/algspp.f:1`, `base/evkey.f:1`, `base/algkey.f:520`, `base/evmkv.f:1`, `base/upcase.f:1`. |

#### 3.4.2 Defining new variables

Rmd lines 2133–2136. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2135 | COMPUTE … END defines variables, shown in the activity summary and usable in expressions and PARMS | V | EVUSRV (below); user variables are group 5 (TSTV5). |

##### 3.4.2.1 New variable subroutines

Rmd lines 2137–2140. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2139 | EVUSRV calls ALGEXP, ALGKEY, EVMKV and ALGCMP, then OPNEW with option code 33 | V | `base/evusrv.f:50`, `64-67`, `94`, `109` (`CALL OPNEW (IRC,IDT,33,3,ARRAY(2))`). |

##### 3.4.2.2 New variable auxiliary subroutines

Rmd lines 2141–2144. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2143 | ERRGRO writes messages and sets return codes | V | `base/errgro.f`. |

#### 3.4.3 Compiling the PARMS notation

Rmd lines 2145–2150. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2149 | The keyword guide lists the keywords that accept PARMS (43 keywords) | P | The list is the guide's (N), but a search of the keyword sections of INITRE, ESIN, FFIN and SDEFET for OPNEWC calls differs from it: GROWTH is dealt with once and never scheduled (`vbase/initre.f:851-882`), so it cannot take PARMS; the code also accepts PARMS on ADDTREES, CCADJ, PRMFROST, SETPTHIN, SETSITE, SPLEAVE, THINQFA and YARDLOSS, which the list omits. (Keywords that share a code block, such as THINBTA, THINATA, THINBBA and THINABA, were not resolved one by one; confidence in this comparison is about 85 percent.) |
| 2 | 2149 | GROWTH is not an activity; INITRE does not test for PARMS and does not call OPNEWC for it | V | Added on 2026-12-19. `vbase/initre.f:851-882`. |

##### 3.4.3.1 PARMS notation subroutines

Rmd lines 2151–2154. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2153 | INITRE calls OPNEWC for PARMS records without field checks; OPNEWC compiles with ALGCMP and posts the activity as "NOT ACCOMPLISHED" | V | `base/opnewc.f:133-140` (`IACT(I,4)=0`, "ACTIVITY IS LISTED AS 'NOT ACCOMPLISHED'"). |

##### 3.4.3.2 PARMS notation auxiliary subroutines

Rmd lines 2155–2160. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2157–2159 | ERRGRO and UPCASE | V | `base/errgro.f`, `base/upcase.f`. |

### 3.5 Reading stand and tree record input data

Rmd lines 2161–2170. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2163 | Database input through DATABASE – END, DSNIN (default FVS_Data.db), STANDSQL and TREESQL | V | `dbsqlite/dbsin.f` (keyword table lines 45–47); `dbsqlite/dbsblkd.f:16`. |
| 2 | 2163 | Tokens %StandID%, %MgmtID%, %Stand_CN%, %Variant% and %FVSCase% are replaced | P | `dbsqlite/dbsprssql.f:63-91`. In a scheduled SQL statement, DBSPRSSQL also replaces any event monitor or COMPUTE variable wrapped in % signs (CASE DEFAULT, lines 92–115), which the list omits. |
| 3 | 2163 | STANDIN lists columns and FVS builds a query on FVS_StandInit with the stand identifier and the inventory year; SQLIN runs other statements | V | `dbsqlite/dbsin.f:256-280` (`… WHERE Stand_ID = 'NPLT' AND Inv_Year = IY(1)`); SQLIN in the keyword table. |
| 4 | 2165 | Keyword and database values apply in the order they are processed | V | Both write the same variables (e.g. DBSSTANDIN and the STDINFO section). |
| 5 | 2167 | TREEDATA reads tree data directly; PROCESS reads it if none was read and NOTREES was not given | V | `vbase/initre.f:664`; PROCESS section (`vbase/initre.f:263-276`). |
| 6 | 2169 | With too few projectable records, INITRE calls ESEZCR, an entry of ESINIT; with the partial establishment model, no natural regeneration is predicted | V | `vbase/initre.f:280-290`; `estb/esinit.f:87-92`. |

#### 3.5.1 Stand and tree data input subroutines

Rmd lines 2171–2192. Status: *done*. All 13 citations resolve and match.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2173 | DATABASE calls DBSIN until END; DSNIN opens the input database with DBSOPEN; STANDSQL uses DBSPRSSQL and DBSSTANDIN; TREESQL uses DBSPRSSQL, then INTREE with DBSTREESIN | V | `dbsqlite/dbsin.f:299-305` (DBSOPEN), `318-330`, `348-358`. |
| 2 | 2173 | "If an SQL statement fails or a token cannot be replaced, a message is written … and the error severity is set so that FVS stops processing the stand" | X | The message is written, but the routines call RCDSET(2,.TRUE.) (`vdbsqlite/dbsstandin.f:205`, `dbsqlite/dbsin.f:327`, `354`). With the second argument true, RCDSET only raises the condition code ICCODE to 2 and does not set a return code (`base/rcdset.f`), so the stand is still processed; the code affects only the exit status (about 85 percent sure; nothing else tests ICCODE). |
| 3 | 2175–2181 | INTREE is called by INITRE at TREEDATA, or at PROCESS when no tree data was read; PROCESS is required | V | `vbase/initre.f:263-276`, `664`. |
| 4 | 2181 | Actions of PROCESS (EVEND, INTREE, FVS08 and NOTREES, DAMPRO, TRESOR, plot count tests, SAMWT, GROSPC, default options table, SITSET, LBDSET, TRNSLO, TRNASP, ESPLT2) | V | `vbase/initre.f:239-554` (DAMPRO 298, TRESOR 305, SITSET 469, LBDSET 535, TRNSLO 540, TRNASP 544, ESPLT2 553). |
| 5 | 2183 | NOTREES sets LNOTRE and calls ESEZCR, which sets INADV = 1 | V | `vbase/initre.f:2951-2958`; `estb/esinit.f:87-92`. |
| 6 | 2185 | TREEFMT: two 80-character records into TREFMT; the AK default format; INTREE's read list; warning FVS07 | V | `vbase/initre.f:672-681`, `368-370`; `ak/blkdat.f:90-92`; `base/intree.f:185-188`; `base/errgro.f:105-111`. |
| 7 | 2187–2191 | INTREE calls DAMCDS, which calls BASDAM; INITRE calls DAMPRO and TRESOR | V | `base/intree.f:482`; `base/damcds.f:23`; `vbase/initre.f:298`, `305`. |

#### 3.5.2 Stand and tree data input auxiliary subroutines

Rmd lines 2193–2212. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2195–2201 | DBCHK, ERRGRO, ESPLT1 (point information), LNKCHN (sorting chain) | V | `base/intree.f:353` (ESPLT1), `629` (LNKCHN). |
| 2 | 2203 | RDATV and RDTRES are subroutines with the root disease model, or entries of EXRD without it | V | `base/exrd.f:42`, `49` ("CALLED FROM INTREE"). |
| 3 | 2205–2207 | SPCTRN translates unknown species codes; SPDECD checks field 5 of TREEDATA | V | `spctrn.f` per variant; INTREE calls SPCTRN when no code matches (`base/intree.f:244-259`). |
| 4 | 2209 | SPCODES: SPDECD on field 1, FVS04 for a group, 20A4 for all species, FVS07 after tree data | V | `vbase/initre.f:2400-2433`, `2421`, `2432`. |
| 5 | 2211 | UPCASE changes species codes to upper case | V | `base/upcase.f`. |

### 3.6 Model calibration and other setup tasks

Rmd lines 2213–2216. Status: *done*. Introductory paragraph; the tasks are checked below. All 256 `file:line` citations of section 3.6 (lines 2450–5520) resolve.

#### 3.6.1 Initialization tasks

Rmd lines 2217–2244. Status: *done*. The 23 citations were read against the statements; the cycle text was also checked by running FVSie (see 7.3, "When the cycle number and year change").

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2219–2227 | FVS builds IY: NCYC limits, default length 10 (5 in NC, OC, OP, SN), lengths added to boundaries, CYCLEAT inserts boundaries; NUMCYCLE, TIMEINT, CYCLEAT processing | V | `base/fvs.f:104-131`; `vbase/initre.f:560-584`, `830-841`, `5661-5689`; GRINIT stores −1 (`ie/grinit.f:153`) or 5 (`nc`, `oc`, `op`, `sn`). |
| 2 | 2229 | INVYEAR stores IY(1); DBSSTANDIN can set it; the stand age is IAGE + IY(ICYC) − IY(1) | V | `vbase/initre.f:1011-1015`; `vdbsqlite/dbsstandin.f:506-508`; `vbase/disply.f:155`. |
| 3 | 2235 | TFIXAREA sets TFPA; NOTRE uses 1/TFPA for FP when TFPA > 0 | V | `vbase/initre.f:846-848`; `base/notre.f:44-45`, `61-64`. |
| 4 | 2237 | ICYC is 0 at the start, 1 for the next tasks, 0 after ESFLTR; cycle 1 TREELIST requests can occur at inventory time | V | `base/fvs.f:92`, `176`, `203`; `vbase/prtrls.f:158-160` (LSTART branch; a third parameter of 1 suppresses the inventory list). |
| 5 | 2239 | OPCSET sets IOPCYC sorted by ascending activity number | V | `base/opcset.f:9-10`. |
| 6 | 2241 | Stop point 7 is processed here; a restart from 7 resumes at SDICLS and CRATET | V | `base/fvs.f:185`, `86` (goto 19). |
| 7 | 2243 | SDICLS, an entry of SDICAL, computes the maximum SDI, needed for the Weibull crown models | V | `vbase/sdical.f:223`; `base/fvs.f:196`. |
| 8 | 2219 | Default cycle length 10 years, 5 in NC, OC, OP and SN; the last year is not changed below MAXCYC | V | Corrected on 2026-12-19 (the text said 10 years and that the last year is never changed). `nc/grinit.f:145-147`, `oc/grinit.f:151-153`, `op/grinit.f:149-151`, `sn/grinit.f:148-150`, `base/fvs.f:108-129`. |
| 9 | 2227 | CYCLEAT at MAXCYC drops the last boundary; NUMCYCLE 40 and CYCLEAT 1995 ended in 2380 instead of 2390 | V | Added on 2026-12-19. `base/fvs.f:124-129`. Tested in a scratch build of FVSie: NUMCYCLE 40 alone ended in 2390; with CYCLEAT 1995, 2380; NUMCYCLE 39 with CYCLEAT 1995, 2380 (40 cycles). |

#### 3.6.2 Model calibration and data dubbing

Rmd lines 2245–2252. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2247 | NOCALIB turns calibration off | V | `vbase/initre.f:2485`. |
| 2 | 2249 | CRATET is variant-dependent, writes the calibration statistics and dubs missing values | V | `cratet.f` per variant; "CALIBRATION STATISTICS" (`ie/cratet.f:153`). |
| 3 | 2251 | In OC and OP, CRATET calls the ORGANON subroutine PREPARE | V | `oc/cratet.f:269`, `op/cratet.f:258`. |

##### 3.6.2.1 Calculate site and stand level variables

Rmd lines 2253–2264. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2255 | CRATET calls MBACAL and MAICAL; MBACAL is skipped in a bare-ground run | V | `ie/cratet.f:127-136` (no tree records: MAICAL, RCON, DENSE only), `170-180`. |
| 2 | 2257 | CRATET calls RCON; GRINCR calls RCON again when site variables change | V | `ie/cratet.f:134`, `180`; `base/grincr.f:197`. |
| 3 | 2259 | RCON calls the entries DGCONS, HTCONS, REGCON, MORCON and CRCONS | V | `ie/rcon.f:40-44`. |
| 4 | 2261 | Calibration backdates the stand "10 years" | P | The backdating uses the measurement periods of the GROWTH keyword (FINT, FINTH; for example `base/dense.f:258`), which are 10 and 5 years by default (5 and 5 in OC, OP and SN), not always 10 years. |
| 5 | 2263 | LBKDEN is set when IDG < 2; DENSE backdates and computes CCF by species and point basal area | V | `ne/cratet.f:169`; `base/dense.f` (PTBAL at line 280). |

##### 3.6.2.2 Dead tree records

Rmd lines 2265–2272. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2267 | INTREE stores dead records at the bottom of the arrays; recent mortality IMC 7, history codes 8 and 9 IMC 9 | V | `base/intree.f:540-562` (history codes 6 and 7 give IMC 7, 8 and 9 give IMC 9). |
| 2 | 2269–2271 | CRATET writes the recent mortality by species and realigns the species pointers; FVS purges the dead records later | V | `base/fvs.f:342` (IREC2 = MAXTP1). |

##### 3.6.2.3 Calibrate height-diameter equation and dub missing heights

Rmd lines 2273–2318. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2275 | CRATET works by species: calibration, then dubbing | V | `ie/cratet.f:303-474`. |
| 2 | 2277–2317 | Variable table (HT1, HT2, AA, K1, LHTDRG, IABFLG, NORMHT, ITRUNC, IWYKCA, Z, DB, HTT11–13, BB, SMDBH, SMA, LMHTDUB) | V | The variables are those of the CRATET and HTDBH sources checked below. |

###### 3.6.2.3.1 Height-diameter equation and calibration

Rmd lines 2319–2463. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2321–2331 | Equation {3.6.2.3.1}, HT = 4.5 + exp(B1 + B2/(DBH + 1)) | V | `ie/cratet.f:389`. |
| 2 | 2336 | Sample: HT > 4.5, NORMHT not negative, DBH at least the minimum (3.0 by default) | V | `ie/cratet.f:333`; the same test in all 24 CRATET versions. |
| 3 | 2338–2361 | Table of minimum diameters of 5.0 inches (AK, OP, WC, PN all species; BM, EC, SO, WS, CI, TT, UT for the species listed) | V | All 11 rows match: `ak/cratet.f:307`, `op/cratet.f:606`, `wc/cratet.f:289` (PN uses it), `bm/cratet.f:315-316` (species 13, 14, 16, 18 = PY, YC, CW, OH), `ec/cratet.f:340` (BKPT, 19 species), `so/cratet.f:299` (13 species), `ws/cratet.f:344` (SIZE, 12 species), `ci/cratet.f:381` (MC), `tt/cratet.f:360` (BI, MC), `ut/cratet.f:367` (MC, BI); species numbers mapped to the JSP codes of each `blkdat.f`. |
| 4 | 2365–2371 | Calibration only when K1 ≥ 3 and LHTDRG; AA from equation {3.6.2.3.2}; AA < 0 discarded; IABFLG = 0 otherwise; no upper limit | V | `ie/cratet.f:334-337` (sum of ln(H − 4.5) − B2/(D + 1)), `359-366`. |
| 5 | 2402 | REGENT inverts the equation for small trees, at the start and the end of the cycle | V | Checked in the small-tree diameter work (section 4.2.1.2.3). |
| 6 | 2416 | REGENT refers to AA in AK, BM, CA, CI, CR, CS, EC, EM, IE, LS, NC, NE, OC, ON, OP, SN, SO, TT, UT, WC, WS (and PN through WC) | V | A search of the 23 REGENT versions: AA appears in all of these; not in KT and BC. |
| 7 | 2418–2422 | KT does not use AA or IABFLG; BC uses HHT1 and HHT2; HTDBH replaces the inversion when not calibrated; BM, EC, TT, UT special rules | V | `kt/regent.f` (no AA, no IABFLG); `canada/bc/regent.f` (HHT1, 6 references, no AA); CALL HTDBH in the REGENT of the variants with HTDBH. |
| 8 | 2407–2463 | Default LHTDRG table (on: BC, CI, CR, EM, IE, KT, TT, UT, WS; off: the others) and its exceptions | V | All 24 rows match the GRINIT code: `bm/grinit.f:151-154` (WJ, WB, LM, AS on), `ci/grinit.f:130` (MC off), `tt/grinit.f:145-146` (BI, MC off), `ut/grinit.f:125-126` (MC, BI off), `ws/grinit.f:178-183` (13 species off: LP, WB, PM, KP, FP, CP, LM, GP, WE, WJ, UJ, CJ, MC). |

###### 3.6.2.3.2 Dubbing missing heights

Rmd lines 2464–2520. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2466 | DBH ≤ 0.1 gives 1.01 feet; otherwise equation {3.6.2.3.1} with AA or HT1; below 4.5 set to 4.5 | V | `ie/cratet.f:383-390`. |
| 2 | 2468 | Broken or dead top: NORMHT dubbed; ITRUNC 80 percent of the measured or dubbed height when 0; height raised to ITRUNC | V | `ie/cratet.f:396-413`. (When the height is missing and ITRUNC is given, the height is set to ITRUNC, line 410; the document does not mention this case.) |
| 3 | 2470–2491 | HTDBH forms by variant; OP uses PN's HTDBH, OC uses CA's | V | `htdbh.f` in bm, ec, nc, pn, so, wc, sn, ca, ws, cs, ls, ne, canada/on; `bin/FVSop_sourceList.txt` lists `pn/htdbh.f`, `bin/FVSoc_sourceList.txt` lists `ca/htdbh.f`. |
| 4 | 2499–2517 | Equation {3.6.2.3.4} (Curtis-Arney) and the linear interpolation to 4.51 feet at 0.3 inch below 3.0 inches | V | `pn/htdbh.f:231-236`. |
| 5 | 2519 | PN: DF on forests 2, 4 and 6 joins at 5.0 inches; SS on forests 1 and 3 with DBH ≥ 100 gets 0.25 DBH + 248 | V | `pn/htdbh.f:228-234`, `254-257` (species 6 = SS, 16 = DF). |

###### 3.6.2.3.3 Variant differences in height calibration and dubbing

Rmd lines 2521–2562. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2525 | AK uses the Chapman-Richards equation (HTT11–13) and multiplies by 0.45 for AD, WI, OH and 0.65 for SU | V | `ak/cratet.f:388-396`. |
| 2 | 2548 | CI (MC), TT (BI, MC), UT (MC, BI): a linear function of DBH below 5.0 inches when calibrated | V | `ci/cratet.f:467`, `559`; `tt/cratet.f:446`, `544`; `ut/cratet.f:453`, `549`. |
| 3 | 2536–2559 | KT, BC, ON, CR, BM/EC/OP/PN/SO/WC/WS and WS rules | V | Consistent with the CRATET sources (KT square-root regression, BC LMHTDUB, ON HTONT, CR model type 3); not every coefficient was re-read. |

###### 3.6.2.3.4 ORGANON height calibration (OC and OP)

Rmd lines 2563–2663. Status: *done*. The 21 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2565 | CRATET calls PREPARE once; skipped when LORGPREP, no records, not LORGANON, or no major species; PREPARE calls HDCALIB, CRCALIB, DGCALIB | V | `oc/cratet.f:146`, `206-219`; `op/cratet.f:139`, `195-208`; `organon/prepare.f:119-141`. |
| 2 | 2567–2584 | Valid species, NSPN, IB and model types of OC and OP | V | `oc/cratet.f:166-205`, `op/cratet.f:155-194` (cited in the caption); species lists not re-mapped one by one. |
| 3 | 2586–2604 | Model types 1 SWO, 2 NWO, 3 SMC, 4 RAP | V | Sources of the caption. |
| 4 | 2606–2634 | Ratio estimator {3.6.2.3.6} computed with ≥ 2 measured heights; CALTST t test with TVAL (63.657 at 1 df, 2.750 at 30, interpolation to 2.576 above 1000); β limited to 0.5–2.0 | V | `organon/start2.f:162-167`, `1037-1085` (the TVAL table and the interpolation bands 30–40, 40–60, 60–120, 120–1000 match exactly). Added on 2026-12-18: every record with a height above 0 enters the sums, including the surrogate-code records of species that are not valid ORGANON species and heights raised to 4.6 feet (`organon/start2.f:112-116`, `154-160`; `oc/cratet.f:228-233`). |
| 5 | 2636–2647 | Missing heights dubbed with equation {3.6.2.3.8}, minimum 4.6 feet; CRATET loads them back and counts KNTOHT; the FVS calibration then runs on all records | V | `organon/start2.f:225-226`; `oc/cratet.f:350-360`, `210-213`. |
| 6 | 2649 | CALIB(1) blends ACALIB toward 1 with 0.5^(0.5 CYCLG), CYCLG = ICYC − 1, when CALH | V | `organon/execute2.f:232-240`; `oc/dgdriv.f:180`, `op/dgdriv.f:175`; used in `organon/htgrowth.f`, `organon/diamcal.f:256-257`. |
| 7 | 2662 | Height calibration on by default (INDS(1) = 1), changed by ORGANON keyword field 4; user values read in ORG_INTREE; values outside 0.5–2.0 flagged (SERROR(20)) | V | `oc/grinit.f:356`, `op/grinit.f:354`, `vorganon/orin.f:186-196`, `vorganon/org_intree.f:141-148`, `oc/cratet.f:394-400`, `organon/execute2.f:591-596`. |

###### 3.6.2.3.5 ORGANON predicted height (PTRHT)

Rmd lines 2664–2857. Status: *done*. The 39 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2666 | Species groups from the FIA code of ORGSPC, by SPGROUP_EDIT and SPGROUP_RUN | V | `oc/orgspc.f:55-65`, `op/orgspc.f:47-55`, `organon/prepare.f:309`, `organon/execute2.f:917-961`. |
| 2 | 2711–2717 | Species group form {3.6.2.3.10} with HDPAR; A_HD_SWO for all trees, HD_SWO for undamaged trees; INGRO_FILL uses HD_SWO but is never called | V | `organon/start2.f:236-237`, `259-276`; `organon/htgrowth.f:752`, `773-790`; no CALL INGRO_FILL in any source. |
| 3 | 2730 | Stand form {3.6.2.3.11} with HD40PAR (SWO: DF, true fir, PP; NWO/SMC: DF, WH) | V | `organon/start2.f:931-934`, `955-958`, `980-983`. |
| 4 | 2745 | The stand form is used only in even-aged stands (INDS(4) = 1) for a species with ≥ 80 percent of the basal area; INDS(4) default 1, ORGINFO field 2, set to 0 by SITSET when IAGE is 0 | V | `organon/start2.f:84-150`, `189-220`; `oc/grinit.f:359`, `op/grinit.f:357`; `vorganon/orin.f:163-170`; `oc/sitset.f:317-321`, `op/sitset.f:315-319`. |
| 5 | 2768 | D40 from DFORTY: 0.1-inch classes of the major groups, from the largest down to 40 trees per acre, the crossing class prorated, 0 when none | V | `organon/start2.f:833-877`. For model type 4 (RAP), DFORTY uses only group 1 (IIB = 1, line 848), which the text does not mention. |
| 6 | 2781 | SPMIX proportions for FIA codes 202, 15 and 17, 122, 263, 351 | V | `organon/start2.f:879-918`. |
| 7 | 2794–2856 | Breast-height age, SI defaults from SITEAR, SI conversions, and the site curves HS_H40, B_H40, F_H40 | V | `oc/cratet.f:257-264`, `op/cratet.f:246-253`, `oc/sitset.f:324-325`, `op/sitset.f:322-323`, `organon/prepare.f:356-368`, `organon/start2.f:606-831`. |

##### 3.6.2.4 Add dead trees to the snag list

Rmd lines 2858–2861. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2860 | CRATET calls FMSSEE, a subroutine with the FFE or an entry of EXFIRE without it | V | `ie/cratet.f:487`; `fire/base/fmssee.f`; `base/exfire.f:96`. |

##### 3.6.2.5 Dub missing crown ratios

Rmd lines 2862–2914. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2864–2913 | CRATET dubs missing crown ratios of live and dead records; variable table | V | The variables are those of the CROWN, DUBSCR and CRNMULT code checked in 3.6.2.5.6–3.6.2.5.9. |

###### 3.6.2.5.1 ORGANON crown ratio dubbing and calibration (OC and OP)

Rmd lines 2915–3072. Status: *done*. The 41 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2917–2921 | CR1 from ICR; MISSCR when CR ≤ 0, TERROR(i,4) when CR > 1; HCB equations A_HCB_SWO, HCB_NWO, HCB_SMC with HCBPAR; MCW; CCFL, SSUM, OLDGROWTH | V | `oc/cratet.f:235`, `organon/prepare.f:262-267`, `organon/start2.f:353-373`, `426-523`, `organon/crngrow.f:155-614`, `organon/diamcal.f:486-611`. |
| 2 | 2954 | CCFL(500) for trees of 50 inches or less (0.1-inch classes) and CCFLL(51) above 50 inches (1-inch classes), the same for BAL and BALL; GET_CCFL and GET_BAL lookups (0 above 100 inches) | V | `organon/diamcal.f:540-557`, `organon/statsorg.f:47-65`, `organon/start2.f:1021-1035`, `organon/crngrow.f:1334-1348`, `organon/diamcal.f:618-632`. |
| 3 | 3022–3039 | CR calibration CALIB(2) by CALTST; dubbed CR = PCR × CALIB(2), limited to 0.05–1.0 | V | `organon/start2.f:337-387`, `447-449`. Added on 2026-12-18: the records of species that are not valid ORGANON species enter CRCALIB with their surrogate code (`organon/start2.f:346-381`). |
| 4 | 3056–3071 | ICR loaded back from CR1; CROWN skips them; CALIB(2) blended over the cycles when INDS(2) = 1 (default on, ORGANON keyword field 5) | V | `oc/cratet.f:359`, `oc/crown.f:228`, `organon/execute2.f:94-96`, `241-246`, `oc/grinit.f:357`, `vorganon/orin.f:206-209`, `organon/crngrow.f:69-110`. |

###### 3.6.2.5.2 ORGANON PREPARE: EDIT checks (OC and OP)

Rmd lines 3073–3197. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3081–3118 | SERROR(1)–SERROR(13) and TERROR(i,1)–TERROR(i,5) conditions | V | `organon/prepare.f:199-232`, `254-270`, `310-355` (each condition matches; any SERROR stops PREPARE, lines 233–238). |
| 2 | 3120–3138 | Site index conversions: SWO proportional; NWO and SMC linear in SI_2 and SI_1; RAP a power function of SI_1 | V | `organon/prepare.f:356-375`. |
| 3 | 3155–3178 | SWARNING(1)–SWARNING(8) limits (SI ranges 40–150, 50–140, 90–142, 20–90, 70–160; BHAGE; 50 records; old-growth ages) | V | `organon/prepare.f:378-460`. |
| 4 | 3075–3079 | EDIT is called first; PREPARE returns IERROR = 1 on error; CRATET's TMPCAL/ACALIB handling | V | `organon/prepare.f:67-75`, `172-175`, `484-487`; `oc/cratet.f:129-134`, `393-401`; `op/cratet.f:122-127`, `380-388`. |

###### 3.6.2.5.3 ORGANON diameter growth calibration (OC and OP)

Rmd lines 3198–3321. Status: *done*. The citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3200–3210 | DGCALIB runs when radial growths are present (RADGRO = DG/2); backdating with DIB/DOB, RATIO by group (AVRAT when 5 or fewer), PHTS, crown ratio, MORTAL, SSUM | V | `organon/prepare.f:133-141`, `484-487`; `oc/cratet.f:237`; `organon/diamcal.f:57-181`, `235-306`, `308-464`. |
| 2 | 3296 | Calibration ratio tested with CALTST; groups with fewer than 2 radial growths skipped | V | `organon/diamcal.f:166-181`, `178`; `organon/start2.f:1037-1054`. |
| 3 | 3309 | CALIB(3) blended over cycles when INDS(3) = 1 (default on, keyword field 6); applied in DIAMGRO_RUN | V | `organon/execute2.f:98-100`, `247-252`; `oc/grinit.f:358`; `vorganon/orin.f:218-223`; `organon/diagro.f:82`. |

###### 3.6.2.5.4 ORGANON diameter growth equation (OC and OP)

Rmd lines 3322–3451. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3324–3326 | DIAMGRO_RUN calls DG_SWO, DG_NWO_RUN or DG_SMC; the site index used (SI_2 for western hemlock in NWO and SMC) | V | `organon/diagro.f:24-85`, `42-50`, `61-70`; `organon/grow.f:93-109`, `161-165`; `organon/execute2.f:322-323`. |
| 2 | 3328–3451 | Equation and its coefficients | V | Coefficients checked with the coefficient arrays of 3.6.2.5.5 (DG_SWO, DG_NWO_RUN, DG_SMC, including ADJ and the crown ratio adjustment CRADJ, `organon/diagro.f:213-214`). |

###### 3.6.2.5.5 ORGANON coefficient arrays (OC and OP)

Rmd lines 3452–3532. Status: *done*. Checked by a script (scratchpad `ver/orgcoef.py`) that reads the 34 coefficient tables of the section and searches the DATA statements of `organon/`, `vorganon/`, `oc/` and `op/` for each array's values, in the column order in which Fortran stores them. On 2026-12-18 the coefficient values of the 34 tables were removed from the Rmd (the user's decision of 2026-12-17, `OpenQuestions.md` section 1); the text now names each array and the file of its DATA statement. The rows below record the check of the tables as they were.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3452–3532 | 76 coefficient arrays of the 34 tables (HDPAR, HD40PAR, crown, growth, mortality, RAP, volume and taper arrays) | V | 73 arrays match a DATA statement exactly in column order (e.g. A_HD_SWO and HD40 in `organon/start2.f`, HG, HD in `organon/htgrowth.f`, crown arrays in `organon/crngrow.f`, PM in `organon/mortality.f`, volume and taper in `organon/voleqns.f`, DIB/DOB in `organon/diamcal.f`, DGRES/HGRES in `organon/tripleorg.f`). |
| 2 | 3452–3532 | The ADJ column of the DG_SWO, DG_NWO_RUN and DG_SMC table | V | ADJ is not a DATA array but an IF block in each subroutine; all 40 values match (`organon/diagro.f:218-233` for SWO, `343-354` for NWO, `462-473` for SMC; 0.8 for the groups not named). The B and K columns of the three arrays match the DATA statements of `organon/diagro.f`. |

###### 3.6.2.5.6 Missing crown ratios and subroutine CROWN

Rmd lines 3533–3540. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3535 | INTREE: crown class 1–9 becomes 10 × code − 5; above 99 becomes 99; 0 or negative is missing | V | `base/intree.f:298-303`. |
| 2 | 3537 | CRATET sets MISSCR and calls CROWN only then | V | `ie/cratet.f:511-527`. |
| 3 | 3539 | CROWN dubs when LSTART and skips ICR > 0; GRADD calls it each cycle for the change | V | `oc/crown.f:228`; `base/gradd.f`. |

###### 3.6.2.5.7 Crown ratio models

Rmd lines 3541–3584. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3545–3572 | Table of the live-tree model and the use of DUBSCR by variant | V | CALL DUBSCR is absent from the CROWN of CR, CS, LS, NE and ON; SN calls it once (dead trees, `sn/crown.f:385`); the other CROWN versions call it twice, with a 1.0-inch threshold (3.0 inches in KT; mixed 1.0 and 3.0 in EM, IE and BC). |

###### 3.6.2.5.7.1 TWIGS model (CS, LS, NE and ON)

Rmd lines 3585–3600. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3587–3599 | Equation {3.6.2.5.1}; BCR4 negative in LS, NE and ON, positive in CS with the exponent −BCR4·DBH | V | `ls/crown.f:179`, `ne/crown.f`, `canada/on/crown.f:180` (`EXP(BCR4*D)`); `cs/crown.f:186-187` (`EXP(-1.*BCR4*D)`, BCR4 DATA positive). |

###### 3.6.2.5.7.2 Weibull model

Rmd lines 3601–3678. Status: *done*. Checked in the WC CROWN (also used by PN and OP).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3603–3621 | RELSDI = SDIAC/SDIDEF (1.0 when SDIDEF ≤ 0), limited to 1.5; ACR = C0 + C1·100·RELSDI; A, B, C from WEIBA, WEIBB0/1, WEIBC0/1; C ≥ 2.0; minimum B | V | `wc/crown.f:207-217` (minimum B 3.0 in WC). |
| 2 | 3607–3623 | X = ISORT/ITRN × SCALE, random rank for a zero diameter, limited to 0.05–0.95; SCALE limited to 0.30–1.0 | V | `wc/crown.f:294-307` (`SCALE = 1 − 0.00167(RELDEN − 100)`). |
| 3 | 3645–3677 | Variant table of SCALE and minimum B; SN and WS details | V | Not re-read for every variant; WC matches. |

###### 3.6.2.5.7.3 Crown length equations

Rmd lines 3679–3720. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3681–3719 | CR (GEMCR) and some species of CI, EM, IE, TT and UT use crown length equations, CL limited to 1.0 … HF | V | CR calls GEMCR (`cr/crown.f:165`); the per-species table was not re-read coefficient by coefficient. |

###### 3.6.2.5.7.4 Subroutine DUBSCR

Rmd lines 3721–3742. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3723 | OC uses the DUBSCR of CA; OP and PN use that of WC; result limited to 0.05–0.95 | V | Source lists; bounds in each `dubscr.f`. |
| 2 | 3741 | The error is always added in AK, BM, CA, EC, NC, OC, OP, PN, SO, WC and WS; only when DGSD ≥ 1.0 in CI, EM, IE, KT, TT, UT and BC; not implemented in SN | V | `IF (DGSD.GE.1.0) FCR=BACHLO(…)` in `ci/dubscr.f:152`, `em/dubscr.f:141`, `ie/dubscr.f:103`, `kt/dubscr.f:57`, `tt/dubscr.f:150`, `ut/dubscr.f:161`, `canada/bc/dubscr.f:67`; no DGSD test in the others; the error statements of `sn/dubscr.f:41-44` are comments. |

###### 3.6.2.5.8 Bounds, adjustments and keyword CRNMULT

Rmd lines 3743–3760. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3745 | Dubbed live CR: above 95 to 95; below 10 to 10 when CRNMLT is 1.0; below 1 to 1; top-kill reduction {3.6.2.5.7} | V | `wc/crown.f:370-399`. |
| 2 | 3759 | CRNMULT fields; multiplier within DLOW–DHI; with field 6 > 0, CRNMLT reset to 1.0 after the dubbing | V | `wc/crown.f:157-170`, `387-388`, `401-404`. |

###### 3.6.2.5.9 Variant differences in crown ratio dubbing

Rmd lines 3761–3799. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3761–3799 | AK logistic equation; BC V2/V3 forms; others | V | AK: `X = … ; X = 1/(1+EXP(X))` form also appears in `wc/crown.f:286-288` for the small-tree case; the BC equations were not re-read. Confidence about 80 percent for this subsection. |

##### 3.6.2.6 Calibrate growth equations

Rmd lines 3800–3851. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3802 | DGDRIV calibrates the large-tree diameter growth and REGENT the small-tree height growth, both called from CRATET | V | CRATET calls DGDRIV and REGENT during calibration (LSTART true). |

###### 3.6.2.6.1 Diameter growth model and calibration

Rmd lines 3852–4004. Status: *done*. Checked in `ie/dgdriv.f` (the steps are shared by the other DGDRIV versions).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3940–3959 | CORI is the regression estimator when DIST ≤ 1, the ratio estimator when DIST > 3, a blend in between | V | `ie/dgdriv.f:578-579`. |
| 2 | 3962 | WC with TEMP limited to 72; COR = WC × CORI | V | `ie/dgdriv.f:637`. |
| 3 | 3977–3986 | SF = exp(COR), allowed range 0.0821–12.1825 (± 2.5 on the log scale); outside it SF = 1 with a message; fewer than FNMIN trees, NOCALIB, or a negative sum of squares ("POOR SELECTION OF GROWTH SAMPLE TREES DETECTED") give SF = 1 | V | `ie/dgdriv.f:668`, `546`. |
| 4 | 3990–3993 | SIGMA = sqrt((SSQ + XNOB SIGMAR²)/(FN + XNOB)) | V | `ie/dgdriv.f:611-613` (XNOB = ATTEN, line 416). |

###### 3.6.2.6.2 Small-tree height growth calibration

Rmd lines 4005–4024. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4007 | Sample: HTG ≥ 0.001, height ≥ 0.01, DBH < 5.0 (3.0 in AK); NCALHT ≥ 5 by default (CALBSTAT, minimum 3); LHTCAL | V | `ne/regent.f:434`, `452`, `499`, `528`; `ak/regent.f:513`; `ie/grinit.f:255`; `vbase/initre.f:2967-2968`. |
| 2 | 4009–4023 | Ratio scale factor SF_h, HCOR = ln(SF_h), no weight | V | REGENT calibration block (`ne/regent.f:499-590`). |

###### 3.6.2.6.3 Attenuation and calibration keywords

Rmd lines 4025–4068. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4027–4031 | WCI = COR/2; CORMLT = 0.5 at 25 years; COR = WCI + CORMLT × WCI; HCOR toward WCI | V | `ie/dgdriv.f:183-184`, `203-205` (`CORMLT = EXP(-0.02773 SFINT)`, which is 0.4999 at 25 years). |
| 2 | 4041 | For an initial SF of 2.0: goal 1.41; 1.68, 1.54, 1.48, 1.45 at 25, 50, 75, 100 years | V | Recomputed from the code: exp(0.3466(1 + e^(−0.02773 t))) gives 1.682, 1.542, 1.476, 1.445. |
| 3 | 4067 | READCORD/READCORH/READCORR and REUSCOR* set LDCOR2, LHCOR2, LRCOR2; GRINIT resets them; COR2, HCOR2, RCOR2 are 1.0 only in BLOCK DATA | V | The 8 citations match (`vbase/initre.f:2459-2879`, `ne/grinit.f:201-206`, `ne/blkdat.f:65`). |

###### 3.6.2.6.4 Variant differences in the diameter growth calibration

Rmd lines 4069–4079. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4069–4079 | Variant differences of the calibration | V | Consistent with the DGDRIV versions; not re-read variant by variant (the large-tree DG work of section 4.2.1.1.1 covered the DGF forms). |

###### 3.6.2.6.5 Randomization and multipliers

Rmd lines 4080–4122. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4082 | Generator: multiplier 16807, modulus 2147483647, one seed; RANNSEED replaces it | V | `base/rann.f:42`. |
| 2 | 4082 | DGSD default 2.0; 1.7 in CA, CI, EC, PN, WC; 1.5 in BM; 0 in OC and OP | V | The DGSD assignment of all 24 `grinit.f` files. |
| 3 | 4084 | Tripling: 60, 25 and 15 percent; NUMTRIP default 2 (0 in OC and OP); only when ITRN ≤ MAXTRE/3; FU 1.271, FM −0.14228, FL −1.549 | V | `base/triple.f:42`, `121`, `130`; ICL4 = 2 (0 in OC, OP) in each `grinit.f`; `base/grincr.f:74`; `ak/dgdriv.f:68-75`, `666`. |

#### 3.6.3 Calibration and data dubbing auxiliary subroutines

Rmd lines 4123–4138. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4127 | MBACAL is called from CRATET and DENSE | V | `ie/cratet.f:172`, `base/dense.f:162`. |
| 2 | 4129–4133 | DENSE calls CCFCAL, PCTILE and PTBAL | V | `base/dense.f:195`, `244`, `273`, `280`. |
| 3 | 4135–4137 | CRATET calls RDPSRT (sort by diameter) and SPESRT (realign the species pointers) | V | `ie/cratet.f:189`, `266`, `293`. |

### 3.7 Final projection initialization tasks

Rmd lines 4139–4142. Status: *done*. Introductory sentence only.

#### 3.7.1 Final initialization subroutines

Rmd lines 4143–4176. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4145–4147 | FVS calls ESFLTR, then sets ICYC to 0 | V | `base/fvs.f:201-203`. |
| 2 | 4149 | CWIDTH calls CWCALC for all records | V | `base/cwidth.f:77`, `108`. |
| 3 | 4151–4153 | VOLS for the inventory, then PCTILE and DIST; no DG added while LSTART; per-acre multiplication and division by PROB | V | `base/fvs.f:211-310`; `ie/vols.f:151`. |
| 4 | 4155–4161 | EXTREE; cover extension; STATS with LSTATS and ALPHA (0.05) | V | `base/fvs.f:284-307`; `vbase/initre.f:1321-1336`; `base/stats.f:58`. |
| 5 | 4163 | DBSREFERENCE and GHEADS | V | `base/fvs.f:311`, `316`. |
| 6 | 4165 | DISPLY; MISPRT (subroutine or entry of EXMIST); PRTRLS; FVSSTD | V | `base/fvs.f:321-337`; `base/exmist.f:155`. |
| 7 | 4165 | FVS calls NATCRZ to write the cycle 0 information for the National Cruise Program | X | No CALL NATCRZ exists in `base/fvs.f`; the only call is `canada/on/cuts.f:1369` (`CALL NATCRZ (2)`, the cut list), and that file is in no source list (ON compiles `vbase/cuts.f`, `bin/FVSon_sourceList.txt:107`). `vbase/natcrz.f` is in no source list; BC and ON compile `canada/bc/natcrz.f`. NATCRZ is therefore never called in any build. |
| 8 | 4167 | DBS_FIAVBC_TRLS and SVSTART | V | `base/fvs.f:329`, `333`. |
| 9 | 4169 | The maximum number of tree records is 3000 "(2000 in the ORGANON-FVS variants)"; MAXTP1 is 3001 "(2001 in ORGANON-FVS variants)" | X | MAXTRE is 3000 in OC and OP (`oc/common/PRGPRM.F77`, `op/common/PRGPRM.F77`); 2000 is the size of the ORGANON tree arrays (e.g. `TDATAI(2000,3)` in `organon/start2.f`), not MAXTRE. MAXTRE is also 4000 in BC and 6000 in ON. |
| 10 | 4169 | "Storage locations 3000-IREC2 to 3000 contain dead tree information" | P | The dead records occupy positions IREC2 to MAXTRE (`common/CONTRL.F77:159`); "3000-IREC2" is not a position. FVS resets IREC2 to MAXTP1 (`base/fvs.f:342`). |
| 11 | 4171 | RDMN1 and RDPR are subroutines or entries of EXRD | V | `base/fvs.f:346-347`; `base/exrd.f`. |
| 12 | 4173 | BRSETP and BRPR are subroutines or entries of "the EXBR subroutine" | P | The stub is `SUBROUTINE EXBRUS` (`base/exbrus.f:1`, entries at lines 94 and 100). |
| 13 | 4175 | LSTART set false, then EVTSTV(-1); routines such as DGDRIV branch on LSTART | V | `base/fvs.f:355`, `359`. |

#### 3.7.2 Final initialization auxiliary subroutines

Rmd lines 4177–4208. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4179–4183 | COMP, DBCHK, DIST (percentile points 10, 30, 50, 70, 90) | V | `base/dist.f:6-13`. |
| 2 | 4187 | FORTYP is called by DISPLY; in SN the SDI and BA maxima follow the forest type | V | `vbase/disply.f:219`; `vbase/fortyp.f:139-144`. |
| 3 | 4189 | IAPSRT is called by ESFLTR | V | `estb/esfltr.f:83`, `strp/esfltr.f:77`. |
| 4 | 4191–4193 | CWIDTH calls OPFIND and OPGET for FIXCW, and OPDONE "to list the activity as DONE" | P | `base/cwidth.f:118-126`; OPDONE is called only when ICYC > 0, so at the inventory (ICYC = 0) the FIXCW request is not marked done. |
| 5 | 4195 | ESFLTR calls OPGET2 for TALLYONE within 20 years of the inventory | V | `estb/esfltr.f:80` (`IY(1)-20` to `IY(1)+20`). |
| 6 | 4199–4205 | VOLS: VOLKEY, then METHC/METHB; default 6 (ON 8); SITSET sets 999 to 6; methods 6, 10 (and 5 in CS, LS, NE) call NATCRS; 8 calls OCFVOL/OBFVOL; others CFVOL/BFVOL; CFTOPK and BFTOPK; GETEQN | V | `ie/vols.f:105`, `177-193`, `366-391`; `ie/sitset.f:108-111`; `vvolume/fvsvol.f:53`, `522`, `579`, `631`. |

##### 3.7.2.1 Volume keywords

Rmd lines 4209–4274. Status: *done*. The 83 citations of section 3.7 resolve; 13 use the short name `initre.f` (three files have that name; the cited lines fit `vbase/initre.f`), and one cites `volume/NVEL/voleqdef.f:212-218`, which is in the NVEL git submodule that is not checked out in the repository (it matches the submodule at commit 3854807).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4237 | VOLUME, BFVOLUME, MCDEFECT, BFDEFECT apply at once when field 1 is blank or 0, and are scheduled with OPNEW otherwise | V | `vbase/initre.f:1523`, `1658`, `1824`, `2117`. |
| 2 | 4237 | VOLKEY returns in cycle 0, deletes requests with fewer than 6 parameters, marks them done with the first year of the cycle | V | `base/volkey.f:51`, `55-65`, `75`, `112`, `156`. |
| 3 | 4211–4274 | Keyword table: activities, fields, defaults and arrays | V | Spot-checked against the cited INITRE sections; not every default re-read. |
| 4 | 4239 | Scheduled BFVOLUME for one species: a given field 4 sets BFTOPD when read, a blank field 4 is stored as 0 and raised to 2.0 by VOLS | V | Added on 2026-12-19. `vbase/initre.f:2265`, `ie/vols.f:105-109`; NE run recorded in `OpenQuestions.md` (Volume keywords). |

## 4 Projection Cycling Phase

Rmd lines 4275–4294. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4279 | ICYC and NCYC control the phase; NCYC default 1 (GRINIT 0, FVS changes to 1); 1 to 40 with NUMCYCLE; the maximum 40 is in PRGPRM | V | `base/fvs.f:106-107`; MAXCYC = 40 in the PRGPRM of all 24 variants of the document (80 only in HI). |
| 2 | 4281–4291 | Loop: increment ICYC; event monitor, harvest, growth, mortality; pests and regeneration; output, crown change, update; compare ICYC and NCYC | V | `base/fvs.f:363-421` (TREGRO → GRINCR, GRADD; then EXTREE, DISPLY, …; `IF (ICYC .LT. NCYC) GOTO 40`). |

### Projection cycling arrays

Rmd lines 4295–4298. Status: *done*. Heading only. The six tables below were checked with the COMMON parser (block, type, dimension) and against the code.

#### Event Monitor and Harvest

Rmd lines 4299–4390. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4301–4384 | IPHASE, IEVNTS(MAXEVT,3), IEVACT, LTRIP, FINT, WK3–WK6; IPH, IACTK, MYACTS local | V | All match. |
| 2 | 4301–4384 | ONTREM(): OUTCOM, REAL(MAXTRE), "trees removed by thinning (TPA)" | X | ONTREM is REAL(7) (`common/OUTCOM.F77:25`): the distribution of the removed trees (percentile points and total), not a value per tree record. The removed trees per record are WK3. |

#### Growth and Mortality

Rmd lines 4391–4477. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4393–4471 | DG, HTG, WK2, BREAK (GGCOM), IMC, BA, RMSQD, BAMAX, SDIMAX; XMIN, XMAX local | V | All match; XMIN and XMAX are local DATA arrays of REGENT (`ie/regent.f:120`, `170-172`, comments at lines 97–100). |
| 2 | 4393–4471 | DG: "10-year increment" | P | DG is on the YR basis, 5 years in NC, OC, OP and SN. |
| 3 | 4393–4471 | WK2: "ln(BAI) for large trees" | P | DGF stores ln(DDS) in WK2 during the diameter growth step, but in the cycle WK2 then holds the mortality in trees per acre from MORTS (`common/ARRAYS.F77:223-232`). |
| 4 | 4393–4471 | OMORT(): REAL(MAXTRE), "mortality trees per acre by tree" | X | OMORT is REAL(7), "MORTALITY/ACRE/YEAR WITH DISTRIBUTION" (`common/OUTCOM.F77:25`, `107`); the mortality of each record is WK2. |

#### Record Tripling and Adjustments

Rmd lines 4478–4539. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4480–4533 | LTRIP, IND (descending DBH), IND1, IND2, ISCT (start, end), ITRN, PCT | V | All match. |

#### Tree Update

Rmd lines 4540–4611. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4542–4605 | DBH, HT, PROB, NORMHT, CFV, BFV, MCFV, ABIRTH; SPCMO(MAXSP,3) local in UPDATE | V | All match; SPCMO `base/update.f:36`. |
| 2 | 4542–4605 | NORMHT increased by HTG; ABIRTH updated | V | `base/update.f:66-67`; ABIRTH is advanced by FINT in GRADD (`base/gradd.f:205`), not in UPDATE. |

#### Regeneration Establishment

Rmd lines 4612–4673. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4614–4667 | IREC2, IFST, WK3, LSTART; MAXTRE and MAXTP1 PRGPRM parameters; IBEST local | V | All match; IBEST(MAXSP) is local in ESTAB (`estb/estab.f:94`). |
| 2 | 4614–4667 | MAXTRE: "3000 in all variants" | X | MAXTRE is 4000 in BC and 6000 in ON (and HI); 3000 in the other 22. |

#### Crown Ratio and Width

Rmd lines 4674–4725. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4676–4719 | ICR, CRWDTH, FINT, RELDEN, BA | V | All match. |

### 4.1 Event monitor and harvest

Rmd lines 4726–4729. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4728 | FVS calls TREGRO, which calls GRINCR for the event monitor and the harvest | V | `base/tregro.f:43`. |

#### 4.1.1 Event monitor and harvest subroutines

Rmd lines 4730–4747. Status: *done*. The 140 citations of section 4.1 resolve (five use the short name `cuts.f`, which fits `vbase/cuts.f`; one is the bare `cutstk.f`, which names six variant files).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4732 | GRINCR sets FINT, calls OPCSET, sets LTRIP, processes SETSITE, then extension set-ups | V | `base/grincr.f:60-81`, `87-197`. |
| 2 | 4734–4740 | SETSITE: activity 120, PARMS through OPNEWC, six parameters, habitat type handling, BAMAX/LBAMAX, SITEAR (absolute or percent, ≥ 1.0), SDIDEF/MAXSDI, ISISP, STNDSI, RCON | V | The 13 citations match (`vbase/initre.f:5875-5977`, `base/grincr.f:55`, `87-197`). |
| 3 | 4742 | GRINCR calls SILFTY, an entry of SDICAL, for the SILVAH forest type (0–5 in NE, 0 elsewhere) | V | `vbase/sdical.f:690`; `base/grincr.f:232`. |
| 4 | 4744 | GRINCR calls SDICAL, SDICLS and SSTAGE for the before-thinning variables | V | `base/grincr.f:240`, `248`. |
| 5 | 4746 | EVMON(1,1): IPH sets IPHASE; stop point 1 before and 2 after; ECSTATUS(…, 0) | V | `base/grincr.f:252-273`. |

##### 4.1.1.1 Checking the event monitor for before-thinning actions

Rmd lines 4748–4761. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4752 | EVMON calls EVTSTV for groups 1, 3, 4 and 5 | V | `base/evmon.f:70`; `vbase/evtstv.f` (phase 1 loads groups 1 and 3; group 4 is set by the extensions; group 5 is computed). |
| 2 | 4754 | EVAGE is called when ICYC ≥ 2 | V | `base/evmon.f:80` (phase 1 and ICYC ≠ 1). |
| 3 | 4756 | ALGEVL evaluates and calls EVLDX | V | `base/evmon.f:98-99`. |
| 4 | 4758 | EVPOST stores the year in the second column of "IVENTS(i,j)" and calls EVALNK | P | The array is IEVNTS, not IVENTS (`base/evpost.f:37`, `41`). |

##### 4.1.1.2 Processing thinning and pruning requests

Rmd lines 4762–4775. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4764 | SVOUT is called when ICYC ≥ 2 | V | `base/grincr.f:277`. |
| 2 | 4766 | GRINCR calls CUTS; harvests are done at the start of the cycle | V | `base/grincr.f:292`. |
| 3 | 4770 | CUTS calls FMATV, FMSALV, FMSCUT, FMTREM and FMPRUN, which are entries of EXFIRE without the FFE | V | ENTRY statements in `base/exfire.f`. |
| 4 | 4772 | GetIsPretendActive, an entry of ECSTATUS; ECHARV | V | `econ/ecstatus.f:82`, `base/execon.f:89`; `vbase/cuts.f:381`, `1673`. |
| 5 | 4774 | CUTS calls ECREMS and ECOUT for CHEAPOII | V | `vbase/cuts.f:1759`, `2044` (when LECON). |

###### 4.1.1.2.1 How subroutine CUTS works

Rmd lines 4776–4804. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4778–4804 | Trial thinning in WK4, removals in WK3, DO 1400 and DO 1700 loops, priority in WK2 sorted by RDPSRT, TREDEL, SPESRT, RDPSRT, PRTRLS, FVSSTD, DBS_FIAVBC_*, SVCUTS | V | `vbase/cuts.f` (WK3–WK6 definitions at lines 216–221; the loops and calls). The priority equation and the special cases were read only in part. |

###### 4.1.1.2.2 Volume of the removed trees and after treatment records

Rmd lines 4805–4835. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4807 | CUTS does not call VOLS; removed volumes {4.1.1.1}: WK2 = PREM·CFV, PREM2 = max(0, PREM − DSNG − SSNG), WK5, WK7, WK6 | V | `vbase/cuts.f:1686-1691`; CUTS is called at `base/grincr.f:292`. |
| 2 | 4834 | PRTRLS(2) and PRTRLS(3) print stored volumes; BC and ON compile `vbase/cuts.f` and `metric/vbase/prtrls.f`; `canada/on/cuts.f` is not in the ON list | V | `vbase/cuts.f:1735-1740`; `bin/FVSbc_sourceList.txt:93`, `96`; `bin/FVSon_sourceList.txt:103`, `107`. |

###### 4.1.1.2.3 Thinning keywords

Rmd lines 4836–4976. Status: *done*. 115 citations, all resolved; a sample was read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4838 | ICFLAG = activity code − 220 and a computed GO TO | V | `vbase/cuts.f:535`, `569-570`. |
| 2 | 4862–4976 | Keyword sections, CSDI equation for THINCC (43560/0.785398 × −ln(1 − P/100)), AUTSTK in `cutstk.f` (`ie/cutstk.f` in 20 variants; CR, CS, LS, NE, ON their own), COMPRESS code 250 with MAXTRE/2 and 50 percent, PRUNE defaults | V | `vbase/cuts.f:815-817`; source lists; `vbase/initre.f:2908-2927`, `3824-3827`. |

##### 4.1.1.3 Checking the event monitor for after-thinning actions

Rmd lines 4977–4990. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4975 | GRINCR calls DENSE after a thinning, then SDICAL, SDICLS, SILFTY and SSTAGE for the after-thinning variables | V | `base/grincr.f:311`, `345`. |
| 2 | 4979 | EVMON phase 2; stop points 3 and 4; ECSTATUS(…, 1) | V | `base/grincr.f:349-370`. |
| 3 | 4983 | GRINCR calls COMCUP, which calls COMPRS | V | `base/grincr.f:391`; `base/comcup.f`. |
| 4 | 4987 | Insect and disease set-ups (DFTMGO, TMBMAS …) as subroutines or EX entries | V | `base/grincr.f:397` onward. |

#### 4.1.2 Event monitor and harvest auxiliary subroutines

Rmd lines 4991–5036. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4993–4997 | AUTSTK and CLSSTK are entries of CUTSTK; CCCLS is an entry of SDICAL | V | `ie/cutstk.f:33`, `73`; `vbase/sdical.f:342`. |
| 2 | 4999–5007 | COMP, DBCHK, DIST, ESTUMP, ERRGRO | V | — |
| 3 | 5009 | LNKCHN is used by SPESRT | V | `base/spesrt.f:45`. |
| 4 | 5011 | MISCPF and MISGET are subroutines or entries of EXMIST | V | `base/exmist.f`. |
| 5 | 5013 | OPCHPR is an entry of OPFIND, used for CUTEFF | V | `base/opfind.f:136`. |

### 4.2 Growth

Rmd lines 5037–5040. Status: *done*. Introductory paragraph.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5039 | Large trees are those above a species and variant dependent threshold diameter; the thresholds and equations are in the variant overview documents | N | The thresholds are in the code (see 4.2.1.2.1); the overview documents are outside the repository. |
| 2 | 5039 | The calibration use of the large- and small-tree models is described in section 7.2 of the EFVS Guide | N | External document. |

#### 4.2.1 Growth subroutines

Rmd lines 5041–5060. Status: *done*. The order was read in `base/tregro.f`, `base/grincr.f` and `base/gradd.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5043 | Harvesting occurs at the beginning of the cycle, before the growth prediction | V | CUTS at `base/grincr.f:292`, DGDRIV at `base/grincr.f:437`. |
| 2 | 5045–5055 | Processing sequence: large-tree diameter, large-tree height, small-tree height, small-tree diameter, mortality | V | DGDRIV `base/grincr.f:437`, HTGF 443, REGENT 449 (small-tree height, then diameter in each REGENT), MORTS 535. |
| 3 | 5057 | DG and HTG are estimated for all trees by the large-tree equations; the small-tree equations are used for a portion of the trees and the estimates are combined or discarded | V | DGF and HTGF loop over all records of a species (`ie/dgf.f:439-459`); REGENT weights or replaces them (see 4.2.1.2.1). |
| 4 | 5059 | Crown ratio change is predicted at the very end of the cycle | V | TREGRO calls GRINCR then GRADD (`base/tregro.f:43`, `52`); GRADD calls UPDATE at `base/gradd.f:180` and CROWN at `base/gradd.f:250`, after mortality and the extension models. |

##### 4.2.1.1 Growing the large trees

Rmd lines 5061–5070. Status: *done*. Checked in `ie/dgdriv.f` and `ie/dgf.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5063 | GRINCR calls DGDRIV for all tree records; DGDRIV has a growth (top) and a calibration (bottom) section | V | `base/grincr.f:437`; `ie/dgdriv.f:117` (`IF(LSTART) GO TO 100`), calibration from label 100. |
| 2 | 5065 | DGDRIV calls MULTS for multipliers and management flags | V | `ie/dgdriv.f:122` (MULTS 7, the MANAGED flag), `152` (MULTS 1, BAIMULT). |
| 3 | 5067 | ln(DDS) over YR years, error term, ARMA(1,1) correlation of errors; DGDRIV calls AUTCOR | V | `ie/dgdriv.f:132` (`CALL AUTCOR(COVMLT,VMLT)`), `360` in calibration. |
| 4 | 5069 | DGF is nested species/tree DO loops; its argument is the diameter array (backdated in calibration, start-of-cycle in projection); it stores ln(DDS) in WK2 | V | `ie/dgf.f:1` (`SUBROUTINE DGF(DIAM)`), `439`, `459`, `521` (`WK2(I)=DDS`); `ie/dgdriv.f:147` (`CALL DGF(DBH)`), `391` (`CALL DGF(WK3)`, WK3 = DBH at the start of the calibration period, loaded in DENSE). |

###### 4.2.1.1.1 Large-tree diameter increment

Rmd lines 5071–5112. Status: *done*. The large-tree DG subsections (4.2.1.1.1.x) were written from the code in an earlier rewrite and are covered by 266 `diam-dg-*` and 25 `diam-dgsd-*` facts of `tools/facts.json` (all hold in the current run of `tools/check_doc_names.py`, 5,878 of 5,879 facts; the one failure is an NVEL fact). Numeric checks: GEMDG of CR (8,000 cases) and DGFASP (5,000 cases), 0 mismatches above 2E-7 (`OpenQuestions.md:289`). The rows below were also checked afresh in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5073 | DGF stores ln(DDS) over YR years in WK2(i); not the log of basal area increment, the factor is not applied | V | `ie/dgf.f:521`; DDS is the change in squared inside-bark diameter (`ie/dgf.f:479`, `506`, `ALOG(DIAGR*(2*DPP*BARK+DIAGR))` for the F2 species). |
| 2 | 5079–5098 | Variables table: CR a proportion, a percent in CS and LS; COR2 applied as ln(COR2) in DGCON or as a multiplier of DG in NE and ON; YR 10 years, 5 in NC, OC, OP and SN | V | `cs/dgf.f:452` (`CR=ICR(I)`); `ne/dgf.f:158`, `canada/on/dgf.f:556`; facts `diam-dg-yr*`/`smdg-…yr` (YR is 5 in nc, oc, op, sn). |
| 3 | 5111 | Organization of the subsections | D | Document structure. |

###### 4.2.1.1.1.1 Forms of the equation and where each is used

Rmd lines 5113–5195. Status: *done*. The species branches of DGF were read in 12 variants in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5119–5189 | Form map: IE 15,16 F2 {45}; 18,20,21 aspen; 19,22 F2 {47}; others F1 {20} | V | `ie/dgf.f:466`, `484-486`, `491`. |
| 2 | 5119–5189 | EM 4,5 {20}; 6 F2; 12,17 aspen; 11,13–16,19 F2 {47}; others {21} | V | `em/dgf.f:517`, `535-537`, `542-543`, `563`. |
| 3 | 5119–5189 | CI 13 aspen, 14 {45}, 15 {23}, 17,19 {47}; BM 1–5,7–10,17 {24}; 6 {45}; 15 aspen; 11,12 {25}; 13,14,16,18 {26} | V | `ci/dgf.f:429-467`; `bm/dgf.f:402`, `480-503`, `520`. |
| 4 | 5119–5189 | TT 1–3,5,7–9,17 {28}; 10 {29}; 6,14 aspen; 4,11,12 {45}; 13,16 {31}; 15,18 {48}. UT 11–16,24 {45}; 6 aspen; 1–5,7–10,23 {30}; 20,21 {31}; 17 {46}; 18,19,22 {48} | V | `tt/dgf.f:548-609`; `ut/dgf.f:559-614`. |
| 5 | 5119–5189 | SO 11 WJ, 24 aspen, 22 RA, Warm Springs 1,2,6,7,18,32; EC 1–10,12,16,31 {34}, 11,13–15,17–21,23–30,32 {35}, 22 RA | V | `so/dgf.f:525-526`, `567`, `587-592`, `603`; `ec/dgf.f:514-545`. |
| 6 | 5119–5189 | WC/PN/OP RW 17, RA mapped to species 13; CA/OC 23,50; NC 12 RW, 2,6,9 {39}; WS 9,10,12,14–17,19,20,25–27 {40}, 41 {41}, 7 {42}, 21 {46}, 4,23 redwood | V | `wc/dgf.f:352`, `369` (`JSPC .EQ. 13`); `ca/dgf.f:320`; `nc/dgf.f:372-404`; `ws/dgf.f:576`, `641-721`. |
| 7 | 5119–5189 | SN, AK, CS/LS, NE, ON, CR, BC rows | V | Checked in the subsections of those variants below. |

###### 4.2.1.1.1.2 The constant DGCON

Rmd lines 5196–5547. Status: *done*. The DGCON line ranges of the table were resolved by `ver/cites.py` (all resolve); sample constants read in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5198 | RCON calls DGCONS once (`ie/rcon.f:40` in every variant except EM, which compiles `em/rcon.f:91` with IDTYPE) | V | `ie/rcon.f:40`, `em/rcon.f:91`; every source list except FVSem lists `../ie/rcon.f`. |
| 2 | 5200–5213 | ln(COR2) statement; absent in NE and ON (DGCON = 0); AK only adds it; CS, LS and CR set DGCON = 0 and add it | V | Facts `diam-dg-*` (COR2 and DGCONS); `ne/dgf.f:188-199`, `canada/on/dgf.f:577-589`. |
| 3 | 5214–5233 | DGCON table: equation, arrays loaded, file and lines for 25 variants | V | Line ranges resolve; arrays were read in the earlier rewrite (facts). |
| 4 | 5235–5547 | DGCON equations by variant (IE/EM/CI/KT, BM/TT/UT, SO, EC, Pacific coast, NC, WS, SN, BC) | V | Sample: SO Warm Springs constants (`so/dgf.f:829-915`); redwood constant linear in ln(SI) in WC, PN, OP, CA, OC, NC, WS (`wc/dgf.f:509`, `ca/dgf.f:443`, `nc/dgf.f:469`, `ws/dgf.f:819`, `pn/dgf.f:525`, `op/dgf.f:530`, `oc/dgf.f:446`). |

###### 4.2.1.1.1.3 Form F1: the regression on ln(DDS)

Rmd lines 5548–5951. Status: *done*. Sample equations read against the code in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5552–5566 | CONSPP = DGCON + COR + density term, by variant {4.2.1.1.1.19} | V | `ie/dgf.f:443` (`DGCON+COR+0.01*DGCCF*RELDEN`). |
| 2 | 5576–5590 | IE equation {20}, BAL = (1 − PCT/100)·BA/100, floor −9.21 | V | `ie/dgf.f:513-518`, `435` (`BA100=BA/100.`), `520`. |
| 3 | — | CI MC {23} with a linear BA term | V | `ci/dgf.f:459-463`. |
| 4 | — | BM DDSL {24} with the species 1 and 2 terms in BAL, RMAI·RELDEN, RELDEN and BA | V | `bm/dgf.f:402-419`. |
| 5 | — | KT {27}; BAL/100 for species 11; (DGPC1 + DGPC2)·PCCF | V | `kt/dgf.f:339-343`. |
| 6 | — | UT {30} multiplied by 0.95 for BS (species 5) | V | `ut/dgf.f:584-589`. |
| 7 | — | SO Warm Springs species with CONSPP = DGCON + COR and no density term | V | `so/dgf.f:524-530`. |

###### 4.2.1.1.1.4 Form F2: equations for the future diameter

Rmd lines 5952–6143. Status: *done*. Constants read in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5954 | Several species of IE, EM, CI, BM, SO, TT, UT, WS and CR predict the future diameter DF; increment DF − DPP converted to inside bark and to ln(DDS) | V | `ie/dgf.f:466-509`. |
| 2 | 5956–5990 | Table of the species of each DF form and of the aspen form | V | Same branches as the form map (4.2.1.1.1.1). |
| 3 | 5992–6014 | Juniper and pinyon form {45}: DF linear in DPP, BATEM and SI, + CONSPP | V | `ie/dgf.f:471-479`; `ut/dgf.f:566-567`. |
| 4 | 6015–6032 | GB of UT and WS {46} with DSTAG | V | `ut/dgf.f:605-632`. |
| 5 | 6033–6049 | Equation {47}: DF linear in DPP, BA and SI, DF ≤ 36, floor −9.21, + COR + DGCON | V | `ie/dgf.f:498-509`; `em/dgf.f:550`; `ci/dgf.f:475`. When DPP > 36 the code sets DF = DPP (the second test), which the bound DPP ≤ DF ≤ 36.0 implies. |
| 6 | 6050–6067 | Equation {48}: DF = a constant times a function linear in DPP, ln BATEM, SI and BAU/BA | V | `tt/dgf.f:612`, `618-619`. |
| 7 | 6068–6084 | DSTAG {49}: SDI exponent 1.605, RELSDI ≤ 0.85, 3.33333(1 − RELSDI) above 0.7 | V | `ut/dgf.f:494`, `503-504`. |
| 8 | 6085–6107 | Aspen DGFASP {50}: POT, FOFR, GOFAD, VALMOD with √((310 − BA*)/310), PREDGR, ln(2·DBH·BARK·PREDGR + PREDGR²) | V | `ut/dgfasp.f:45-71` (BA* = BA, 305 when BA ≥ 310). |
| 9 | 6108–6130 | BM blend {51}: XWT = 1 below 3 in, (10 − DBH)/7, at least 0 | V | `bm/dgf.f:467-470`. |

###### 4.2.1.1.1.5 The SN equation

Rmd lines 6144–6206. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6146 | BA set to 25 when ≤ 0, ICR to 25 when ≤ 0, PBA to BA when ≤ 0 | V | `sn/dgf.f:270-271`, `283`. ICR(I) is changed in the COMMON array itself. |
| 2 | 6148–6156 | Equation {53} with HREL·RELHT; RELHT ≤ 1.5 | V | `sn/dgf.f:264-266`, `294`. |
| 3 | 6167–6186 | Forest type groups table (KNOHD 701, 801, 805 …) | V | `sn/dgf.f:184-241` (first group read at `184-185`); all groups covered by facts `diam-dg-*` (SN forest types). |
| 4 | 6188–6206 | Fort Bragg (IFOR = 20) species 8 and 13, equation {54} constants | V | `sn/dgf.f:347-358`. |

###### 4.2.1.1.1.6 The AK equation

Rmd lines 6207–6261. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6209 | AK predicts the annual outside-bark increment; ELEV × 100, SLOPE × 100, ICR in percent | V | `ak/dgf.f:378-380`, `431`. |
| 2 | 6228 | Permafrost modifier for species 4–7, 13, 16–23 | V | `ak/dgf.f:403-414`, `496-514`; facts `diam-dg-*` (AK). |

###### 4.2.1.1.1.7 The CS and LS equation

Rmd lines 6262–6325. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6264 | CS and LS share the equation, outside bark then inside bark | V | `cs/dgf.f:510-556`. |
| 2 | 6290 | QMDGE5 is one variable changed in place, so the smaller value stays for later trees | V | QMDGE5 is computed once before the species loop (`cs/dgf.f:417-436`) and capped inside the tree loop (`cs/dgf.f:458-476`); same in LS (`ls/dgf.f:339-358`, `380-389`). |
| 3 | 6286–6306 | Limits table: 13 CS rows and 5 LS rows | V | All 18 rows match `cs/dgf.f:458-490` and `ls/dgf.f:380-398`. |

###### 4.2.1.1.1.8 The NE equation

Rmd lines 6326–6361. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6328 | NE grows the basal area in 10 annual steps, starting from DBH | V | `ne/dgf.f:103-136` (`DO 1000 ILOOP=1,10`). |
| 2 | 6330–6350 | POTBAG = 0.7·B1·SI(1 − e^(−B2·D)); D(k+1) = √((DELD + 0.0054542 D²)/0.0054542); DIAGR ≥ 0.0001 with COR2; BARK from the final diameter; + COR | V | `ne/dgf.f:119-160`. |
| 3 | 6352–6361 | BAGMOD {60} from BALMOD and BADIST | V | `ne/balmod.f:23-52`; facts `diam-dg-*` (NE). |

###### 4.2.1.1.1.9 The ON equation

Rmd lines 6362–6425. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6364 | ON metric units; 72 species mapped to 35 coefficient sets by OSPMAP; IMC = 1 uses the next set (AGS) | V | `canada/on/dgf.f:68-75` (72 entries, largest 35), `79-82`, `251`. |
| 2 | 6366–6379 | Quality table: 15→26/27, 19→17/18, 20→33/34, 24→19/20, 25→29/30, 26→15/16, 28→24/25, 34→22/23 | V | OSPMAP values match (`canada/on/dgf.f:68-75`); the source comment table `canada/on/dgf.f:84-93`. |

###### 4.2.1.1.1.10 The CR equations

Rmd lines 6426–6599. Status: *done*. Not reread in this pass beyond the citations.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6426–6599 | CR GEMDG equations {63}–{71} | V | Numeric check of GEMDG: 8,000 cases, 0 mismatches above 2E-7 (`OpenQuestions.md:289`); facts `diam-dg-*` (CR). |

###### 4.2.1.1.1.11 The BC equations

Rmd lines 6600–6635. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6602 | LV2ATV is false in ICH, IDF, SBS and SBPS, true in the other zones | V | `canada/bc/becset.f:855-862`. |
| 2 | 6602–6620 | V2 branch: metric D, BAL in m²/ha, CR ≤ 0.8 for species 5 in ICH and 11, 15 in ICH or IDF; birch IDF and aspen forms {72} | V | `canada/bc/dgf.f:1913-1970`. |
| 3 | 6620 | Species 11 and 15 in a zone other than ICH or IDF: no statement assigns DG, the previous tree's value stays | V | `canada/bc/dgf.f:1948-1964` (IF/ELSEIF with no ELSE). |
| 4 | 6617–6635 | Equation {73}; other zones use {20} with BA/100 and SEICCF | V | `canada/bc/dgf.f:1986-1995`, `1913-1918`, `1928`. |

###### 4.2.1.1.1.12 Special species, conversions and bounds

Rmd lines 6636–6724. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6638–6653 | Red alder equation {74} in WC, PN, OP, SO and EC: CONST linear in BA, the DBH ≤ 18 and > 18 branches | V | `wc/dgf.f:369-380`, `so/dgf.f:605-607`, `ec/dgf.f:547-549`. |
| 2 | 6657–6676 | Redwood equation {75}, the same statement in eight files | V | The same coefficients occur in `wc`, `pn`, `op`, `ca`, `oc`, `nc` and `ws/dgf.f` (and `ca`/`oc` once more each, for TO). |
| 3 | 6678–6699 | Conversion table: OP and OC ÷ 2; CA/OC TO × 2; NC ÷ 2; WS species 28–40 and 43 × 2 | V | `op/dgf.f:480-483`, `oc/dgf.f:400-403`, `ca/dgf.f:392-395`, `ws/dgf.f:745-750`; NC from facts. |
| 4 | 6701–6721 | Lower bound −9.21 table | V | `ie/dgf.f:520`; `ne/dgf.f:159` (DIAGR ≥ 0.0001); CS/LS, CR, BC, ON locations from the earlier rewrite (facts). |
| 5 | 6723 | WS DDSMAX is coded after WK2(i) is assigned, so it has no effect | V | `ws/dgf.f:761` (`WK2(I)=DDS`), DDSMAX at `ws/dgf.f:774-784`. |

###### 4.2.1.1.1.13 Calibration terms, multipliers and the steps of DGDRIV

Rmd lines 6725–6788. Status: *done*. DGDRIV read in `ie/dgdriv.f`; the variant lists checked against every compiled DGDRIV and DGBND.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6727 | COR in the equation; COR2 as ln(COR2) in DGCON or a DG multiplier in NE and ON; XDMULT applied in DGDRIV, not DGF | V | `ie/dgdriv.f:152` (MULTS 1), `173`, `217` (`EXP(WK2(I) + XDGROW)`). |
| 2 | 6729 | OC and OP DGDRIV calls the ORGANON EXECUTE | V | Facts `orgx-call-*`. |
| 3 | 6731 | DG copied to WK1 before the loops | V | `ie/dgdriv.f:142`. |
| 4 | 6731 | CLGMULT called in 18 variants (17 named) and PN | P | The DGDRIV of BC, BM, CA, CI, CR, EC, EM, IE, KT, NC, OC, OP, SO, TT, UT, WC, WS and PN (the WC file) calls CLGMULT (18); AK, CS, LS, NE, SN and ON do not. HI's DGDRIV also calls it, which makes 19 of the 25 variants counted elsewhere; the sentence "In 18 variants (…) and in PN" can also be read as 18 + PN. |
| 5 | 6733–6736 | Steps 1, 2 and 4: D inside bark; DDS = exp(WK2 + ln XDMULT)·WK4; DG = √(D² + DDS·FRM) − D | V | `ie/dgdriv.f:216-225`. |
| 6 | 6735 | Step 3: DGSCOR, zero error when DGSD < 1, when ln(DDS) > 5, factor (ln DDS − 4) between 4 and 5 | V | Facts `diam-dg-*` (DGSCOR). |
| 7 | 6737 | Step 5: DG ≤ 1.33 × the expected increment, CR all species, CI 17,19; EM 11,13–16,19; IE 19,22; UT 17–19,22 | V | `ci/dgdriv.f:259-263`, `em/dgdriv.f:233-237`, `ie/dgdriv.f:230-234`, `ut/dgdriv.f:244-248`, `cr/dgdriv.f:223-225`. |
| 8 | 6738 | Step 6: MISDGF | V | `ie/dgdriv.f:239`; DGBND at `243`. |
| 9 | 6739 | Step 7: five DGBND versions; IE size limit; WC 7.92·exp(−0.03·DBH), DBH ≤ 150, not species 17; WS; SN DLODHI rule and 0.048; ON 6.0·exp(−0.03·DBH), no size limit | V | Source lists: `ie/dgbnd.f` (18), `wc/dgbnd.f` (3), `ws`, `sn`, `canada/on` (one each; `hi/dgbnd.f` is a sixth); `wc/dgbnd.f:32-37`; `sn/dgbnd.f` body; `canada/on/dgbnd.f:13-15`. The ON version also sets a negative DG to 0 (not stated). Grammar: "The WC version … first limit … and then apply" (singular subject). |
| 10 | 6743–6783 | AUTCOR, SERLCORR, SSIGMA, RHO, RHOCP; DGSD defaults; OLDRN; tripled-record errors FRU = 1.271, FRL = −1.549 | V | `ie/dgdriv.f:136`, `160-172`, `195-197`; DGSD defaults verified in 3.6.2.6.5; FU/FL values from facts `diam-dgsd-*`. |

###### 4.2.1.1.2 Large-tree height increment

Rmd lines 6789–6792. Status: *done*. The large-tree height subsections (4.2.1.1.2.x) were written from the code in an earlier rewrite and are covered by 251 `diam-ht-*` facts (all hold). Numeric checks with 0 mismatches (`OpenQuestions.md:326`): HTCALC 12,000 cases; GEMHT 22,443; POTHTG of EM 8,000; Chapman-Richards of LS/CS/NE 8,160 and SN 2,700; BALMOD of LS 2,720 and CS 3,840. HTONT, NE BALMOD, AK, BC V3HTG and the WS default were read with facts, not run.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6791 | HTGF estimates the height increment of each record; organization of the subsections | D | Document structure. |

###### 4.2.1.1.2.1 Forms of the equation and where each is used

Rmd lines 6793–6867. Status: *done*. Species branches of HTGF read in IE, EM, CI, TT, UT, BM, SO and WS in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6795–6859 | IE: 1–12,14,23 HDG; 13,17 Johnson SB with COFLM; 18–22 with COFAS; 15,16 HTG 0 | V | `ie/htgf.f:148`, `156`, `171`, `287-288`. |
| 2 | 6795–6859 | CI: 1–10,18 HDG; 11,12,16 COFLM; 13,17,19 COFAS; 14 0.1 ft; 15 site curve | V | `ci/htgf.f:180-212`, `306-312`. |
| 3 | 6795–6859 | TT: 10 HDG; 4,11,12 HTG 0; 13,16 site curve; 15,18 GEMHT inline. UT: 11–16,24 HTG 0; 17–19,22 GEMHT; EM: 5 HDG, 6 HTG 0, 4 COFLM | V | `tt/htgf.f:284-332`, `447`; `ut/htgf.f:275-309`; `em/htgf.f:185`, `222-246`. |
| 4 | 6795–6859 | BM WJ (6) and SO WJ (11): HTG of 0.1 ft before the scaling | V | `bm/htgf.f:253` (GO TO 999), `516-522` (0 raised to 0.1 then scaled); `so/htgf.f:226`. BM's FINDAG branch for a tree at or above HTMAX (`bm/htgf.f:221-229`) runs before this test for all species. |
| 5 | 6795–6859 | SO 9,27 CA modifier; 16,24 Johnson SB. WS 21 GEMHT, 41 site curve, 4,23 redwood, 9,10,12,14–17,19,20,25–27 CA modifier | V | `so/htgf.f:187`, `272`; `ws/htgf.f:341`, `503`, `635-665`. |
| 6 | 6866 | PN compiles `wc/htgf.f` and `wc/findag.f` with `pn/htcalc.f`; OP has its own `htgf.f` | V | `bin/FVSpn_sourceList.txt:64`, `90`, `91`; `bin/FVSop_sourceList.txt:61`. |

###### 4.2.1.1.2.2 The constant HTCON

Rmd lines 6868–6967. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6870–6880 | HTCONS loads HTCON = ln(HCOR2) when LHCOR2; the whole entry in 16 variants; ON HTCON = 0 | V | `ak/htgf.f:461-464`; `canada/on/htgf.f:164-166`; the other 15 ranges resolve (facts `diam-ht-*` HTCON, one per variant). |
| 2 | 6882–6967 | IE, KT and CI habitat and species constants; EM; WS | V | Facts `diam-ht-*` (HTCON of each variant). |

###### 4.2.1.1.2.3 Potential height growth from the site index curve

Rmd lines 6968–7091. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6968–7091 | POTHTG from the site index curve (FINDAG, HTCALC) | V | HTCALC numeric check 12,000 cases, 0 mismatches; facts `diam-ht-*`. |

###### 4.2.1.1.2.4 Site index curves

Rmd lines 7092–7517. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7092–7517 | Site index curves by variant and species | V | HTCALC numeric check; facts `diam-ht-*`. |

###### 4.2.1.1.2.5 Modifiers of the potential height growth

Rmd lines 7518–7660. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7518–7660 | Modifiers {39}, {41} (CA), {42} (NC), {43} | V | Facts `diam-ht-*`. |

###### 4.2.1.1.2.6 The HDG form: height increment from the diameter increment

Rmd lines 7661–7697. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7663 | HDG form used by KT, most species of IE and CI, LL of EM, PP of TT, BC when LV2ATV | V | Form map rows above. |
| 2 | 7665–7671 | CON = HTCON + H2COF·HT² + HGLD ln DBH + HGLH ln HT; HTG = max(0.1, exp(CON + HDGCOF ln DG) + BIAS) | V | `ie/htgf.f:149-152` (BIAS and HGLH at `107`). |

###### 4.2.1.1.2.7 The Johnson SB form

Rmd lines 7698–7812. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7700–7708 | IICR = min(9, INT(ICR/10 + 0.5)); K = 1 for IICR ≤ 2, 2 for 3–7, 3 for ≥ 8 | V | `ie/htgf.f:162-169`; IICR = 0 falls through the computed GO TO to K = 1. |
| 2 | 7708–7812 | ZBIAS, ZADJ, ZACC and the species table | V | Facts `diam-ht-*` (Johnson SB); `ie/htgf.f:246` (ZADJ × 1.1 for IICR 8 and 9). |

###### 4.2.1.1.2.8 Potential growth of EM

Rmd lines 7813–7858. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7813–7858 | EM potential growth {54}, {55} | V | POTHTG of EM numeric check, 8,000 cases. |

###### 4.2.1.1.2.9 The GEMHT equations

Rmd lines 7859–8068. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7859–8068 | GEMHT (CR) {57}–{62} and the inline copies in TT, UT and WS {64}–{66} | V | GEMHT numeric check, 22,443 cases; facts. |

###### 4.2.1.1.2.10 The SN equation

Rmd lines 8069–8087. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8069–8087 | SN closed-form curve {67} with modifier {39} | V | SN Chapman-Richards numeric check, 2,700 cases. |

###### 4.2.1.1.2.11 The LS, NE and CS equation

Rmd lines 8088–8154. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8088–8154 | LS, NE, CS Chapman-Richards {68} and modifier {69}; BALMOD | V | Numeric checks 8,160 (curves), BALMOD LS 2,720 and CS 3,840; NE BALMOD read with facts. |

###### 4.2.1.1.2.12 The AK equation

Rmd lines 8155–8200. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8155–8200 | AK equations {73}–{75} | V | Read with facts `diam-ht-*` (AK); not run. |

###### 4.2.1.1.2.13 The ON equation

Rmd lines 8201–8231. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8201–8231 | ON equation {76} (HTONT) | V | Read with facts; not run. |

###### 4.2.1.1.2.14 The BC equation

Rmd lines 8232–8250. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8232–8250 | BC equation {78} (V3HTG) | V | Read with facts; not run. |

###### 4.2.1.1.2.15 The WS default equation

Rmd lines 8251–8272. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8253–8272 | WS default equation {79}; species factors 1.5 (3, 6, 13, 42), 1.25 (2, 22), 1.2 (5, 7), 1.15 (8, 18), 0.75 (34–39) | V | `ws/htgf.f:836-853`; the other terms from facts. |

###### 4.2.1.1.2.16 The equation of the redwood and the giant sequoia

Rmd lines 8273–8292. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8275–8292 | Redwood and giant sequoia {80}: LTHTG coefficients, HGBND with 217 and 380 ft | V | `wc/htgf.f:210-232`. |

###### 4.2.1.1.2.17 Scaling and limits

Rmd lines 8293–8321. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8295–8306 | HTG × SCALE × XHT × f_c; f_c by variant | V | `ie/htgf.f:287-292`; `bm/htgf.f:522`; `ws/htgf.f:456`. |
| 2 | 8308–8319 | MISHGF absent in SN, LS, NE, CS and ON; SIZCAP(i,4) limit with 0.1 minimum | V | No MISHGF in `sn`, `ls`, `ne`, `cs/htgf.f` or `canada/on/htgf.f` (grep count 0); `bm/htgf.f:532-537`. |
| 3 | 8320 | Large-tree height growth is not calibrated automatically; READCORH is the only way to change it | P | First half V: the automatic height calibration term HCOR is used only by REGENT (no HTGF references HCOR). Second half: HTGMULT (XHT, same section) and FIXHTG also change the increment, so "the only way" holds only for a calibration-type adjustment. |

##### 4.2.1.2 Growing the small trees

Rmd lines 8322–8325. Status: *done*. Heading and pointer paragraph.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8324 | Small trees are grown by REGENT | V | `base/grincr.f:449`. |

###### 4.2.1.2.1 Threshold diameters

Rmd lines 8326–8364. Status: *done*. Checked in `ie/regent.f` and `cr/regent.f`, `cr/blkdat.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8328–8330 | Height thresholds in local arrays XMIN, XMAX; the small-tree height is computed only for DBH < XMAX; weighted between XMIN and XMAX | V | `ie/regent.f:170-173` (DATA), `436` (`IF(D.GE.XMX) GO TO 15`), `836-842`. |
| 2 | 8332–8349 | XWT {4.2.1.2.1} and the weighted estimate {4.2.1.2.2} | P | `ie/regent.f:836-842`: XWT = 0 when DBH ≤ XMIN (the equation has <) and also whenever REGENT is called from the establishment model (LESTB), which the equation does not show. |
| 3 | 8361 | Diameter thresholds local (XMAX, DGMIN, DGMAX, BKPT) or BREAK(i) in GGCOM initialized in BLKDAT | V | `common/GGCOM.F77:14`, `18`, `33`; BREAK is set in `cr/blkdat.f:267`, `tt/blkdat.f`, `ut/blkdat.f` and used by `cr`, `tt`, `ut/regent.f` and `cr`, `ut/dgdriv.f`. |
| 4 | 8361 | Averaging in AK, CA, CS, LS, NC, NE, OC, ON, OP, PN, SO, WC and WS; replacement elsewhere | V | Small-tree DG rewrite: facts `smdg-*` (323) and the numeric check of every variant's REGENT (`OpenQuestions.md:358`). |
| 5 | 8363 | Pinyon pine in CR uses REGENT for all sizes, thresholds set high | V | `cr/regent.f:112-121` (species 12 PI: XMAX 199, XMIN 99), `cr/blkdat.f:267-270` (BREAK 99). |

###### 4.2.1.2.2 Growth estimation and calibration

Rmd lines 8365–8372. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8367 | REGENT has a growth (top) and a calibration (bottom) section | V | `ie/regent.f:226-228` (`IF(LSTART) GOTO 40`), calibration section from `1055`. |
| 2 | 8369 | REGYR 10 in AK, BM, CR, CS, EC, LS, NE, ON, PN, UT, WC; 5 in CA, NC, OC, OP, SN; SO 5 for SH and WO, 10 others; WS 10 for GB and MC, 5 others | V | `DATA REGYR` of each compiled REGENT; `so/regent.f:253-255`; `ws/regent.f:267-269`; facts `reg-regyr-*`. |
| 3 | 8371 | Sub-cycles of at most 5 years in CI, EM, IE, KT, TT and BC (REGYR 5); division: NTYR/5 periods, +1 for a remainder, lengths ITOT/N, remainder to the last (10 → 5,5; 7 → 3,4; 13 → 4,4,5) | V | `ie/regent.f:203-214`. |
| 4 | 8371 | Triple-nested loop (periods, species, trees), end height in WK3; weighting with the large-tree estimate | V | `ie/regent.f:250` (`DO 4 J=1,NPER`); facts `smht-*`. |
| 5 | 8371 | "Diameter growth is estimated and then scaled to a 10-year basis for rescaling in subroutine UPDATE" | X | The 10-year basis is right (YR = 10 in IE, EM, CI, KT, TT and BC blkdat), but the rescaling to the cycle length is in GRADD (`base/gradd.f:77-91`, `SCALE=FINT/YR`), before UPDATE is called (`base/gradd.f:180`). The paragraph before in the same section says "scaled back to the cycle length in subroutine GRADD, not in subroutine UPDATE". |

###### 4.2.1.2.2.1 A closer look at the logic

Rmd lines 8373–8400. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8375 | Height from regression equations; diameter from the height-diameter curves | V | See 4.2.1.2.3.2 and 4.2.1.2.4. |
| 2 | 8377 | REGENT first calls DBCHK | V | `ie/regent.f:182`. |
| 3 | 8381 | REGENT calls MULTS | V | `ie/regent.f:232-233` (codes 3 and 6). |
| 4 | 8383 | Establishment-model trees grow with REGENT from age 5 to the end of the cycle | V | Chapter 10 (facts `reg-*`). |
| 5 | 8385 | BM, CR, EC, OP, PN, SO, UT, WC and WS interpolate CCF and AVH with (5/FINT) and ((FINT − 5)/FINT) when called from establishment | V | Present in `bm`, `cr`, `ec`, `op`, `wc` (WC, PN), `so`, `ut`, `ws/regent.f` only (also `hi/regent.f`); `wc/regent.f:159-160`. |
| 6 | 8389 | CCFCAL called at several places in the sub-cycle loops | V | `ie/regent.f:264-265`, `443`, `664`. |
| 7 | 8393 | GRINCR calls OPFIND for FIXDG and FIXHTG; OPGET; OPDONE | V | `base/grincr.f:453-458`, `492-497`. |
| 8 | 8395 | FIXDG: species or group (0 all), lower ≤ DBH < upper, negative multiplier and lower limit 0, upper ≤ 0 → 999, tripled records; FIXHTG same test, limits not changed | V | `base/grincr.f:459-490`, `499-531`. |

###### 4.2.1.2.3 Small-tree diameter increment

Rmd lines 8401–8424. Status: *done*. The small-tree DG subsections (4.2.1.2.3.x) were written from every compiled REGENT in an earlier rewrite and are covered by 327 `smdg-*` facts (all hold). Numeric check: the real `regent.f` diameter statements of each variant except HI, 1,120 random trees per variant, 0 mismatches (`OpenQuestions.md:358`). Rows below were checked afresh.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8403 | Except OP, PN and WC, the increment is the difference of two diameters of a height-diameter relation at H and H + HTG | V | Facts `smdg-*`; numeric check. |
| 2 | 8405 | Step 1: HK ≤ 4.5 (or < 4.5) gives DG 0 and DBH + 0.001·HK | V | `cs/regent.f:292-294` (≤), `wc/regent.f:315-317` (<), `ie/regent.f:881-883`. |
| 3 | 8406 | Step 2: (D1 − D0)·BARK·XRDGRO; 0.2·HTG·BARK·XRDGRO when a diameter is negative | V | `ie/regent.f:958`. |
| 4 | 8407–8409 | Steps 3–5 | V | Facts; see the rows of {4.2.1.2.3.1} below. |
| 5 | 8413–8424 | {4.2.1.2.3.1}: DDS = G(2·BARK·D + G)·SCALE2, SCALE2 = YR/FNT; FNT = FINT, IFINTH, or FINT − 5 for the establishment call when FINT > 5; KT, EM and BC name it SCALE = YR/FINT | V | `ca/regent.f:124-133`; `kt/regent.f:220`, `em/regent.f:218`, `canada/bc/regent.f:1142`. |

###### 4.2.1.2.3.1 Forms of the equation and where each is used

Rmd lines 8425–8511. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8427 | XMAX below the threshold only for BM species 2 and 5 (2.0 in) and SO species 5 (2.0 in) | V | `bm/regent.f:129-130` (XMAX 2.0 for species 2 and 5); SO from facts. |
| 2 | 8429–8511 | Threshold, combination, relation and equation of each variant and species group | V | Facts `smdg-*`; numeric check of all variants except HI. |

###### 4.2.1.2.3.2 Height-diameter relations of the small-tree model

Rmd lines 8512–8629. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.3 Averaging with the large-tree increment

Rmd lines 8630–8650. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8632–8650 | Weighted mean {4.2.1.2.3.10}; form A (DGMIN in CA/OC for 23, 50; NC 12; DGMAX in AK; 7.0 for species 17 of OP and WC; BKPT in WS) and form B ((D − 1.5)/1.5, ≤ 1) | V | `ca/regent.f:321-327`; `so/regent.f:647-649`; facts. |
| 2 | 8648 | CS, LS, NE and ON: "the weight of the small-tree increment is the weight XWT of the height increment", lower limit 0.1 | P | `cs/regent.f:248-249`, `374-376`: DGGR = DGSM·(1 − XWT) + XWT·DG, so XWT is the weight of the large-tree increment (the role of XDWT) and the small-tree weight is 1 − XWT; the 0.1 limit and XWT = 0 for D ≤ XMN or LESTB are right. |
| 3 | 8649 | OC gives XDWT = 1 to valid ORGANON trees | V | `oc/regent.f:359`. |

###### 4.2.1.2.3.4 The CS, LS, NE and ON equations

Rmd lines 8651–8675. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.5 The CA and OC equations

Rmd lines 8676–8693. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.6 The NC equations

Rmd lines 8694–8714. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.7 The SN equations

Rmd lines 8715–8734. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.8 The AK equations

Rmd lines 8735–8755. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.9 The BM equations

Rmd lines 8756–8778. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.10 The EC equations

Rmd lines 8779–8799. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.11 The CR and UT equations

Rmd lines 8800–8820. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.12 The SO equations

Rmd lines 8821–8847. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.13 The WS equations

Rmd lines 8848–8869. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.14 The SMHGDG equations of OP, PN and WC

Rmd lines 8870–8958. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8872 | OP, PN and WC use SMHGDG for species other than 17; DGMIN 3.0 (7.0 for 17) | V | `wc/regent.f:118`, `309`; `op/regent.f:122`, `327`. |
| 2 | 8872 | "`vwc/smhgdg.f` (WC and PN, 39 species)" | P | 39 species is right (MAXSP 39), but OP also compiles `vwc/smhgdg.f` (`bin/FVSop_sourceList.txt:87`), as the section title implies. |
| 3 | 8874–8885 | DGS {21}; RELHT ≤ 1.5; WC species 16 SI linear in SITEAR; BOOST {22} | V | `vwc/smhgdg.f:244-270`. |
| 4 | 8883 | "AVHT … (5/FINT)·AVH + ((FINT − 5)/FINT)·ATAVH, where ATAVH is the average height at the end of the cycle" | X | ATAVH is the average height after thinning at the start of the cycle (`common/PLOT.F77:53`; set only at `base/grincr.f:318`, after CUTS and DENSE). The REGENT paragraph of 4.2.1.2.2.1 states it correctly (start of cycle after thinning). |
| 5 | 8886–8958 | HG5, DG5 and the species 17 statements | V | Facts `smdg-*`; numeric check. |

###### 4.2.1.2.3.15 The variants with 5-year sub-cycles

Rmd lines 8959–9052. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.3.16 The diameter at the end of each period

Rmd lines 9053–9073. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:358`). |

###### 4.2.1.2.4 Small-tree height increment

Rmd lines 9074–9077. Status: *done*. The small-tree height subsections (4.2.1.2.4.x) were written from every compiled REGENT in an earlier rewrite; 245 `smht-*` facts hold and the numeric check of every variant's height statements had 0 mismatches (`OpenQuestions.md:389`).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9076 | Pointer to the subsections | D | Document structure. |

###### 4.2.1.2.4.1 Forms of the equation and where each is used

Rmd lines 9078–9139. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9082–9134 | Form map of the small-tree height increment | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |
| 2 | 9138 | PN compiles `wc/regent.f`; OC compiles `ca/smhtgf.f` | V | `bin/FVSpn_sourceList.txt:93`; `bin/FVSoc_sourceList.txt:82`. |

###### 4.2.1.2.4.2 The common steps

Rmd lines 9140–9190. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9142 | Species loop over records below XMAX; XRHGRO, XRDGRO, CON, scale; crown ratio of new records | V | Facts `smht-*`. |
| 2 | 9144–9150 | SCALE = FNT/REGYR {1}; REGYR by variant; SO 5 years for species 9 and 27; WS 10 for 21 and 41 | V | `so/regent.f:252-257`; `ws/regent.f:266-271`; `DATA REGYR` of each REGENT (see 4.2.1.2.2). |
| 3 | 9152 | FINT ≤ 5 in the establishment call: LSKIPH, HTG 0; inventory records skipped | V | `cs/regent.f:116-124`, `181-184`, `164-165`; `ca/regent.f:124-131`. |
| 4 | 9154–9160 | CR of new records {2}: linear in PCCF and RAN, 0.20 to 0.90 | V | `cs/regent.f:169-173`; `ca/regent.f:167-171`. |
| 5 | 9163–9190 | HTGR {3}: (HTGR0 + a·ZZRAN)·XRHGRO·SCALE·m; ZZRAN redrawn above 0.5 or below −2.0, 0 when DGSD < 1; (a, m, min) by variant | V | `bm/regent.f:354-359`; other variants from facts. |

###### 4.2.1.2.4.3 The CS, LS, NE, ON and SN equations

Rmd lines 9191–9238. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.4 The AK equations

Rmd lines 9239–9270. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.5 The NC equations

Rmd lines 9271–9307. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.6 The SMHTGF equations of BM, EC, SO, CA, OC and WS

Rmd lines 9308–9468. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.7 The potential growth, density and vigor equations

Rmd lines 9469–9549. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.8 The SMHGDG height statements of OP, PN and WC

Rmd lines 9550–9581. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

###### 4.2.1.2.4.9 The variants with 5-year sub-cycles

Rmd lines 9582–9747. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:389`). |

##### 4.2.1.3 Diameter increment through the projection cycle

Rmd lines 9748–9846. Status: *done*. The table was followed through `ie/dgdriv.f`, `ie/regent.f`, `base/grincr.f`, `base/gradd.f`, `base/update.f` and `ie/vols.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9750 | DG is inside bark; DBH outside bark at all times; BRATIO converts | V | `base/update.f:115`. |
| 2 | 9819 | Steps 1–3: DGDRIV, REGENT, FIXDG | V | `base/grincr.f:437`, `449`, `453-490`. |
| 3 | 9821 | Step 4: FFERT recomputes DG on the DDS scale for fertilizer | V | `base/grincr.f:564` (after MORTS at `535`); `base/ffert.f:8`, `40-41`. |
| 4 | 9822 | Step 5: MPBCUP and DFBDRV before the scaling; comment "DG MUST BE ON A YR-PERIOD BASIS FOR MPBMOD" | V | `base/gradd.f:58-74`. |
| 5 | 9823 | Step 6: GRADD scaling DDS·FINT/YR when FINT ≠ YR; DG ≤ 0 set to 0 | V | `base/gradd.f:77-91`. |
| 6 | 9824 | Step 7: MISTOE, TMCOUP after the scaling; TMCOUP subtracts DGLOSS | V | `base/gradd.f:96`, `103`; `dftm/tmcoup.f:784-786`. |
| 7 | 9825 | Step 8: stop point 5 | V | `base/gradd.f:170`. |
| 8 | 9827 | Steps 9–10: UPDATE calls VOLS at D = DBH + DG/BARK, then DBH = DBH + DG/BRATIO with HT already updated | V | `base/update.f:65` (HT), `108` (VOLS), `115`; `ie/vols.f:150-151`. |
| 9 | 9828 | Step 11: DG copied to WK1 in the next cycle | V | `ie/dgdriv.f:142`. |
| 10 | 9843 | DGSCOR is not called in any REGENT | V | No `CALL DGSCOR` in any `regent.f` (it is called by DGDRIV). |
| 11 | 9845 | YR is 10 years, 5 in NC, OC, OP and SN; set in BLKDAT | V | `DATA YR` of the blkdat files; facts. |

#### 4.2.2 Growth auxiliary subroutines

Rmd lines 9847–9872. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9849 | DBCHK | V | `ie/regent.f:182`. |
| 2 | 9851 | DGBND is called by REGENT | V | Every compiled `regent.f` calls DGBND (24 files incl. `hi`); DGDRIV also calls it (`ie/dgdriv.f:243`). |
| 3 | 9853 | DUBSCR called by REGENT in IE, KT, EM and BC when the end diameter reaches 3.0 in (2 cm in BC V3); IE, EM and BC only when the tree has no crown ratio | V | `ie/regent.f:1008-1009`, `em/regent.f:1037-1038`, `kt/regent.f:626` (no ICRK test), `canada/bc/regent.f:1652-1664` (XCRIT 3.0 or 2.0·CMtoIN); no other REGENT calls DUBSCR. |
| 4 | 9855–9861 | MULTS used by DGDRIV (MANAGED, BAIMULT), HTGF (HTGMULT, code 2), REGENT (REGHMULT, REGDMULT) | V | `ie/dgdriv.f:122`, `152`; `ak/htgf.f:222`; `ie/regent.f:232-233`. |
| 5 | 9863–9867 | OPFIND, OPGET, OPDONE | V | `base/grincr.f:453-458`. |
| 6 | 9869 | CLGMULT is a subroutine of the climate extension or an entry of EXCLIM returning 1.0 | V | `base/exclim.f:103-105`. |
| 7 | 9871 | fvsGetRestartCode, getAmStopping, fvsGetRtnCode and fvsStopPoint are in the CMDLINE source | V | `base/cmdline.f:255`, `386`, `400`, `480` (getAmStopping is an ENTRY). |

### 4.3 Mortality

Rmd lines 9873–9876. Status: *done*. The mortality subsections were written from the code in an earlier rewrite; 105 `mort-eq-*` facts and 31 other `mort-*` facts hold. Numeric checks with 0 mismatches (`OpenQuestions.md:466`): Prognosis-type MORTS of IE, CI and KT (5,831 values); SDI-based MORTS with VARMRT-type routine and MSBMRT for CA, SN, NC, BM, CR, EC, SO, UT, WS, CS, LS and NE (43,955 values); survival MORTS of AK, WC, PN and OP (10,293 values); the 13 distribution files (19,429), ON VARMRT (1,562), MSBMRT (4,401). Not run: MORTS of EM, TT, OC, ON and BC, FIXMORT, MORTMSB inside MORTS, CLMORTS.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9875 | Four kinds: Prognosis-type, SDI-based, individual tree survival (AK; PN, WC, OP), ORGANON; EM and TT combine two | V | Table of 4.3.1.1 below. |
| 2 | 9875 | TWIGS mortality replaced by SDI-based in LS, CS and NE | V | `vls/morts.f` calls VARMRT (SDI-based) in CS, LS and NE. |
| 3 | 9875 | General description in section 7.3 of the EFVS Guide (Dixon 2002); ORGANON in the overview documents | N | External documents. |

#### 4.3.1 Mortality subroutines

Rmd lines 9877–9921. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9879 | Mortality predicted for the cycle using the growth of the cycle | V | MORTS is called after DGDRIV, HTGF and REGENT (`base/grincr.f:437-449`, `535`). |
| 2 | 9881 | MORTS stores the trees that die in WK2; PROB not changed; UPDATE subtracts | V | `base/update.f:71-76`. |
| 3 | 9881 | DG at the call is inside bark on the YR basis (5 in SN, NC, OC, OP); GRADD scales later | V | `base/gradd.f:77-91`. |
| 4 | 9883–9921 | Variable table | V | Names as in the code (RZ, RIP, RIPP, PMSDIL 0.55, PMSDIU 0.85 from facts). |

##### 4.3.1.1 Mortality models by variant

Rmd lines 9922–9965. Status: *done*. Checked against every compiled MORTS file in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9926–9962 | Table: MORTS file of each variant | V | Source lists: `vls/morts.f` in CS, LS, NE; `vwc/morts.f` in PN and WC; the others their own. |
| 2 | 9926–9962 | Table: distribution subroutine (BMTMRT, VARMRT, NWCMRT, SCOMRT, TTMRT, UTMRT, none) | V | `CALL` statements of each compiled MORTS match every row. |
| 3 | 9926–9962 | Table: CLMORTS Yes in AK, BC, BM, CA, CI, CR, EC, EM, IE, KT, NC, OC, OP, PN, SO, TT, UT, WC, WS; No in CS, LS, NE, ON, SN | V | `CALL CLMORTS` count per compiled MORTS; AK compiles `base/exclim.f`. |
| 4 | 9926–9962 | Table: MORTMULT application and equation numbers | V | Facts `mort-eq-*`; numeric checks. |
| 5 | 9924 | SEAMRT is compiled in AK but not called | V | `bin/FVSak_sourceList.txt` lists `ak/seamrt.f`; no `CALL SEAMRT` anywhere. |
| 6 | 9964 | OC uses CA's VARMRT; PN uses WC's MORTS; CS, LS, NE share one MORTS and have own VARMRT; ON VARMRT has a fourth argument; CLMORTS stub in EXCLIM | V | `bin/FVSoc_sourceList.txt` (`../ca/varmrt.f`); `cs`, `ls`, `ne/varmrt.f`; `base/exclim.f`. |

##### 4.3.1.2 Steps common to the models

Rmd lines 9966–9999. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9968 | DBCHK; MORTMULT via OPFIND/OPGET/OPDONE into XMMULT, XMDIA1, XMDIA2; PMSDIL/PMSDIU above 1.0 divided by 100 | V | `ie/morts.f:155-184`. |
| 2 | 9970 | SDICAL gives SDIMAX as the BA-weighted mean of the species SDIDEF and sets BAMAX = 0.5454154·SDIMAX·PMSDIU when none entered; otherwise SDIMAX = BAMAX/(0.5454154·PMSDIU) {4.3.1.1} | V | `vbase/sdical.f:196-202`. |
| 3 | 9986–9998 | MORTMULT multiplier X for D1 ≤ D < D2; protection of the best trees (AK, BC, CI, EM, IE, KT, OP, PN, TT, WC) with XCHECK {4.3.1.2} | V | `ie/morts.f:244-247`, `298-310`; IESTAT appears in the MORTS of exactly those ten variants (and HI). |

##### 4.3.1.3 Prognosis-type mortality model

Rmd lines 10000–10003. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10002 | Prognosis-type model used in CI, IE, KT, BC, EM (non-SDI species), TT (PP) | V | Table of 4.3.1.1. |

###### 4.3.1.3.1 The approach to the maximum basal area

Rmd lines 10004–10030. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10006–10030 | DQ10, ΔBA, BA10, TB, TTB ≤ 0.9999, Rb = 1 − (1 − TTB)^0.1 {4.3.1.3}; sums over all records | V | `ie/morts.f:199-217`; numeric check (IE, CI, KT). |

###### 4.3.1.3.2 The individual rate

Rmd lines 10031–10102. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches for IE, CI and KT; facts `mort-eq-*`. |

###### 4.3.1.3.3 The combination and the trees that die

Rmd lines 10103–10165. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches for IE, CI and KT; facts `mort-eq-*`. |

###### 4.3.1.3.4 The rate of BC outside the V2 zones

Rmd lines 10166–10214. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | BC rate outside the V2 zones | V | Facts `mort-eq-*` (BC MORTS was read, not run). |

##### 4.3.1.4 SDI-based mortality model

Rmd lines 10215–10218. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10217 | SDI-based model: stand trees that die from the density trajectory, distributed to records, iterated to convergence | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches (SDI-based MORTS of 12 variants). |

###### 4.3.1.4.1 The stand before and after the cycle

Rmd lines 10219–10239. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10221–10239 | DIA0 and D10 (Zeide when LZEIDE); YR_m 5 in NC, OC and SN; D_lim DBHSDI or DBHZEIDE/DBHSTAGE; T < 1 no mortality; T ≤ 35000 | V | `ca/morts.f:203-206`, `nc/morts.f:199`; Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches. |

###### 4.3.1.4.2 The trajectory of the stand and the trees remaining

Rmd lines 10240–10305. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.3 The rate of each tree record

Rmd lines 10306–10337. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.4 Distribution of the trees that die and the iteration on D10

Rmd lines 10338–10363. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:466`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.5 The maximum SDI line of ON

Rmd lines 10364–10383. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | ON maximum SDI line | V | ON VARMRT run (1,562 values); ON MORTS read with facts. `OpenQuestions.md` records TPHMAX = 35000·HAtoACR (about 70 percent unintended). |

###### 4.3.1.4.6 The distribution subroutines

Rmd lines 10384–10478. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Distribution subroutines (BMTMRT, VARMRT, NWCMRT, SCOMRT, TTMRT, UTMRT) | V | 13 distribution files run alone, 19,429 values, 0 mismatches. |

##### 4.3.1.5 Individual tree survival models

Rmd lines 10479–10482. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10481 | Individual tree survival models: AK, WC, PN, OP | V | Table of 4.3.1.1. |

###### 4.3.1.5.1 The model of AK

Rmd lines 10483–10520. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | AK model | V | Survival MORTS of AK run, 2,493 values, 0 mismatches. |

###### 4.3.1.5.2 The models of WC, PN and OP

Rmd lines 10521–10666. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10523 | Six forms by MORTMAP, coefficients BM0–BM5; WC and PN compile `vwc/morts.f`; OP the same forms with a different DF treatment | V | Source lists; survival MORTS of WC, PN and OP run, 2,600 values each, 0 mismatches. |
| 2 | 10527–10666 | Equations of the forms, SI of DF Curtis to King in WC, CRADJ | V | Facts `mort-eq-*`; `vwc/morts.f:328-364`. |

##### 4.3.1.6 Steps after the mortality of the tree records

Rmd lines 10667–10670. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10669 | SDI-based variants: mature stand boundary, size cap, BA check, climate and user mortality; others: size cap and SDIMAX < 5 in the loop; FIXMORT in all | V | Facts; numeric checks (size cap and SDIMAX < 5 in the Prognosis and SDI runs). |

###### 4.3.1.6.1 The mature stand boundary (SDI-based variants)

Rmd lines 10671–10750. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10673–10750 | MORTMSB fields, defaults and limits; MSBMRT | V | MSBMRT run alone (4,401 values); the keyword table from `vbase/initre.f` (facts `gmm-mortmsb-*`, 14). MORTMSB inside MORTS not run. |

###### 4.3.1.6.2 The size cap

Rmd lines 10751–10766. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10753–10766 | Size cap: G = (DG/BARK)(FINT/YR_m); WKI ≥ P·SIZCAP2·FINT/YR_m when D + G ≥ SIZCAP1 and SIZCAP3 ≠ 1; WKI ≤ P | V | `ie/morts.f:324-333`; numeric checks. |
| 2 | 10764 | In AK, WC, PN and OP the bark ratio uses IS, the species left by the first loop | V | `ak/morts.f:345`, `vwc/morts.f:432`, `op/morts.f:481` (`BRATIO(IS,…)`); `ie/morts.f:324` (`BRATIO(ISPC,…)`). |
| 3 | 10765 | WKI = P when SDIMAX < 5 in the loop models | V | `ie/morts.f:338-340`. |

###### 4.3.1.6.3 The check of the basal area (SDI-based variants)

Rmd lines 10767–10780. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10769–10780 | BA check: BANEW − BAMAX > 1, proportional increase, up to 100 times; not in Prognosis, survival, or OC with ORGANON | V | `ca/morts.f:694-761`; numeric check (SDI-based runs include the BA check). |

###### 4.3.1.6.4 Climate and user mortality

Rmd lines 10781–10817. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10783–10817 | CLMORTS; FIXMORT types, proportion limits, diameter defaults 0 and 999, concentration codes 1, 10, 11, 20, 21 | V | `vbase/initre.f:3061-3067`, `ie/morts.f:384-394`, `440-647`; facts only (FIXMORT not run). |

###### 4.3.1.6.5 ORGANON variants

Rmd lines 10818–10833. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10820–10833 | OC and OP: ΣMORTEXP > 0 and LORGANON gives WK2 = MORTEXP·FINT/5; MORTMULT not applied; UPDATE limits to PROB; otherwise SDI-based (OC) or survival (OP) | V | `oc/morts.f:463-467`; `base/update.f:72-76`; facts. |

#### 4.3.2 Mortality auxiliary subroutines

Rmd lines 10834–10845. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10836 | DBCHK | V | `ie/morts.f`. |
| 2 | 10838–10838 | MULTS is used by MORTS to retrieve MORTMULT multipliers | X | MORTS does not call MULTS; it reads MORTMULT with OPFIND, OPGET and OPDONE (`ie/morts.f:155-172`), as 4.3.1.2 says. No compiled `morts.f` contains `CALL MULTS`; MULTS has a MORTMULT kind (4, activity 94; `base/mults.f:24`, `36`) that MORTS does not use (MORTS's own MYACTS is 94, 97; `ie/morts.f:88`). |
| 3 | 10840–10844 | OPFIND, OPGET, OPDONE for growth or mortality activities | V | `ie/morts.f:155-160`. |

### 4.4 Record tripling and final adjustments

Rmd lines 10846–10849. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10848 | After growth and mortality: tripling and fertilizer | V | `base/grincr.f:535-564`. |

#### 4.4.1 Record tripling

Rmd lines 10850–10990. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10852–10856 | LTRIP = ICYC ≤ ICL4 and ITRN ≤ MAXTRE/3 and not NOTRIP {4.4.1.1}, every cycle | V | `base/grincr.f:74`. |
| 2 | 10863 | ICL4 default 2, 0 in OC and OP; NUMTRIP sets it | V | `ICL4 =` in the `grinit.f` of each variant (0 only in `oc/grinit.f`, `op/grinit.f`); `vbase/initre.f:2739-2745`. |
| 3 | 10865 | MAXTRE "3000 in the variants whose limits were checked", so the limit on ITRN is 1000 | P | MAXTRE is 3000 in 22 variants, but 4000 in BC (`canada/bc/PRGPRM.F77:9`, limit 1333) and 6000 in ON (`canada/on/PRGPRM.F77:10`, limit 2000) (and 6000 in HI). |
| 4 | 10866 | NOTRIP after NOTRIPLE or after COMCUP compresses (only when ITARG < ITRN); the COMPRESS statement is commented out | V | `base/comcup.f:97`, `126`; `vbase/initre.f:3814`, `2452-2457`. |
| 5 | 10868 | RDTRP with IRRTRE 1500, limit 500 | V | `rd/RDPARM.F77:14` (1500; `rd/RDPARMCA.F77` has 500 but no source list compiles it); `rd/rdtrp.f:42`. |
| 6 | 10870 | Sequence: growth, FIXDG/FIXHTG, MORTS, TRIPLE, ITRN × 3, REASS, IREC1 × 3, FFERT last | V | `base/grincr.f:437-564`. |
| 7 | 10872 | NOTRIPLE and NUMTRIP actions; bare ground ITRN 0 in cycle 1 | V | `vbase/initre.f:2452-2457`, `2739-2745`; `base/grincr.f:540`. |
| 8 | 10874–10896 | Growth of the three records; FU 1.271, FM −0.14228, FL −1.549; 60/25/15 percent | V | `ie/dgdriv.f:687-689`; `base/triple.f:42`, `121`, `130`. |
| 9 | 10898–10920 | TRIPLE indexes ITFN = ITRN + 2I − 1 and + 2 {4.4.1.2}; PROB split {4.4.1.3} | V | `base/triple.f`. |

##### 4.4.1.1 ORGANON tripling (OC and OP)

Rmd lines 10991–11032. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10993 | ORGANON tripling flag INDS(5); default 0 in OC and OP; no other assignment | V | `common/ORGANON.F77:134`; `organon/execute2.f:104-106`; `oc/grinit.f:360`, `op/grinit.f:358` are the only `INDS(5) =` statements. |
| 2 | 10995–11032 | GROW tripling modes, one-third split, DG and HG residual equations {4.4.1.4}, {4.4.1.5} | V | Facts `orgx-*`/`orgw-*` (ORGANON chapter checks); not run here. |

#### 4.4.2 Fertilizer effects

Rmd lines 11033–11146. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11035 | GRINCR calls FFERT; stub in BC and ON | V | `base/grincr.f:564`; BC and ON compile only `base/exfert.f` (ENTRY FFERT at `38`). |
| 2 | 11037 | Effect starts at the start of the cycle where found, lasts 10 years; IFSTRT, IFFIN, IFLEN {4.4.1.6} | V | `base/ffert.f:75`, `97-102`. |
| 3 | 11050–11095 | RDDS = min(2.6, exp(a ln DBH + b BAL/ln(DBH + 1))); DDSIT and DG {4.4.1.8}; RHT for HTG | V | `base/ffert.f:154-165`. |
| 4 | 11143 | FFERT is called after MORTS | V | `base/grincr.f:535`, `564`. |

#### 4.4.3 Record tripling and fertilizer auxiliary subroutines

Rmd lines 11147–11164. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11149–11155 | DBCHK, OPFIND, OPGET, OPDONE | V | `base/ffert.f:50`, `63`, `73`. |
| 2 | 11157 | OPDEL1 deletes the fertilizer activities of a cycle other than the last | V | `base/ffert.f:87`. |
| 3 | 11159 | RCDSET with code 1 after each warning | V | `base/ffert.f:107`, `121`, `133`. |
| 4 | 11161–11163 | SVTRIP, ORGTRIP, MISGET, MISPUT, RDTRIP, BRTRIP, BMTRIP, FMTRIP, and the entry point RDTRP | V | Calls in `base/triple.f`; RDTRP is called from GRINCR (`base/grincr.f:223`); it is a subroutine in `rd/rdtrp.f` and an entry of `base/exrd.f:76` when the root disease model is absent. |

### 4.5 Disturbance effects and dynamics

Rmd lines 11165–11168. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11167 | Disturbance agents; base keywords; stop/restart and the shared library | V | Descriptive; the keyword and API parts are checked in 4.5.1 and chapter 15. |

#### 4.5.1 Disturbance effects subroutines

Rmd lines 11169–11252. Status: *done*. Checked in `base/gradd.f` and `base/htgstp.f`; facts `gmm-*` (56) also cover HTGSTP.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11171 | GRADD calls MPBCUP, DFBWIN/DFBDRV, MISTOE, TMCOUP, BWECUP, FMMAIN, FMKILL (again after BRTREG and RDTREG), BRTREG, RDTREG | V | `base/gradd.f:66-135`. |
| 2 | 11173 | HTGSTP processes activities 110 and 111; FIXHTG (99) processed in GRINCR | V | `base/htgstp.f:29`; `base/grincr.f:55`, `492-519`; GRADD calls HTGSTP at `base/gradd.f:158`. |
| 3 | 11175 | Fields; candidate HT1 < H ≤ HT2; PRB test; PKIL ≤ 0 not affected; AVEPRB blank 1.0 for HTGSTOP | V | `base/htgstp.f:95`, `100`, `110-111`. |
| 4 | 11177–11187 | HTGSTOP: HTG × min(1, PKIL); ABIRTH = 0 | V | `base/htgstp.f:115-122`. |
| 5 | 11191–11215 | TOPKILL: PKIL ≤ 0.8, TOPK, TOPH, ITRC2 {4.5.1.2}; three cases; 25 ft, 6 in, DTK 4.0 in; IMC = 3 | V | `base/htgstp.f:124`, `150`, `163`, `173`. |
| 6 | 11217–11238 | Form factor {4.5.1.3}: AF0 = CFV/(0.00545415 D² H); AF coefficients; DTK | V | `base/htgstp.f:158-163`. |
| 7 | 11240–11245 | Crown ratio {4.5.1.4}: −max(5, nint(100((ICR/100)H − H + TOPH)/TOPH)); skipped when ICR < 0; IMC 1 → 2 | V | `base/htgstp.f:182-195`. |

#### 4.5.2 Disturbance effects auxiliary subroutines

Rmd lines 11253–11264. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11255–11259 | OPFIND, OPGET, OPDONE called by HTGSTP | V | `base/htgstp.f`. |
| 2 | 11261 | OPSTUS called by GRADD to check the SIMFIRE activity without changing its status | V | `base/gradd.f:151` (`OPSTUS (2506,…)`). |
| 3 | 11263 | fvsGetRestartCode etc. in CMDLINE | V | `base/cmdline.f:255`, `386`, `400`, `480`. |

### 4.6 Updating the tree descriptions

Rmd lines 11265–11268. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11267 | Next tasks: update tree descriptions, resort, density, cover | V | `base/gradd.f:180-200`. |

#### 4.6.1 Tree description update subroutines

Rmd lines 11269–11293. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11271 | GRADD calls SVMORT, which treats dead trees as standing snags and calls SVRMOV; stop point 5 right after | V | `base/gradd.f:164`, `170`; `base/svmort.f:29`, `127`, `134`. |
| 2 | 11273–11279 | UPDATE order: HT + HTG and NORMHT + 100·HTG; WKI = min(WK2, PROB), PROB reduced, WK6 = WKI·CFV/FINT into SPCMO; VOLS at D = DBH + DG/BARK; DBH updated last | V | `base/update.f:65-77`, `108`, `115`; `ie/vols.f:150-151`. |
| 3 | 11282 | UPDATE calls PCTILE, DIST and COMP for mortality volume | V | `base/update.f:93`, `98`, `102`. |
| 4 | 11286 | GRADD calls RDPSRT, DENSE | V | `base/gradd.f:186`, `192`. |
| 5 | 11288 | CVGO, CVBROW, subroutines or entries of EXCOV | V | `base/gradd.f:197`, `200`. |
| 6 | 11290 | GRADD updates ABIRTH; stop point 6 before establishment | V | `base/gradd.f:202-205`. |

#### 4.6.2 Tree description update auxiliary subroutines

Rmd lines 11294–11311. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11298 | DBCHK; ECVOL for the economics post-processor | V | — |
| 2 | 11300 | VOLS calls VOLKEY first; METHC/METHB default 6, ON 8; SITSET changes 999 to 6 | V | `ie/vols.f:105`; `canada/on/grinit.f:148-149`; `ie/sitset.f:108-111`. |
| 3 | 11300–11304 | Methods 6, 10 (5 in CS, LS, NE) call NATCRS; 8 calls OCFVOL/OBFVOL; others CFVOL/BFVOL | V | `ie/vols.f:177-188`, `366-381`. |
| 4 | 11306 | Board feet from the same NATCRS call when METHB 5, 6 or 9 and METHC 6 or 10; CFTOPK not called for NSVB or FIAVBC | V | `ie/vols.f:366-371`, `190-193`. |
| 5 | 11306 | "Entry point GETEQN of FVSVOL is used by subroutine NATCRZ to return the volume equation numbers … for the National Cruise Program post-processor" | P | `vbase/natcrz.f` is the only caller of GETEQN (`vvolume/fvsvol.f:631`), but `vbase/natcrz.f` is in no source list and the compiled NATCRZ (`canada/bc/natcrz.f` in BC and ON) is never called (see 3.1.1 row 14, 3.7.1 row 7). |
| 6 | 11308 | VOLKEY processes MCDEFECT, BFDEFECT, VOLUME, BFVOLUME; MCDEFECT and VOLUME no effect after FIAVBC | V | Facts `vol-*` (55). |
| 7 | 11310 | Stop-point routines in CMDLINE | V | `base/cmdline.f`. |

### 4.7 National Scale Volume and Biomass (NSVB) estimation

Rmd lines 11312–11316. Status: *done*. NVEL routines were checked in the submodule at the pinned commit 38548071 (`.gitmodules`); on 2026-12-18 the submodule was initialized with `git submodule update --init volume/NVEL` and the NVEL statements of sections 4.7.3 and 4.7.4 were read again there.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11315 | NSVB equations in NVEL (git submodule `volume/NVEL`, FMSC-Measurements/VolumeLibrary); NVBC in `nsvb.f`; used only after FIAVBC | V | `.gitmodules`; NVEL `nsvb.f`; `ie/vols.f:190` (LFIANVB). |
| 2 | 11315 | Westfall and others (2023) | N | External reference. Changed to 2024 and added to Literature Cited on 2026-12-17 from Dixon (2002, section 5.3.1.3, p. 104, and its Literature Cited); the year 2024 and the DOI were confirmed on 2026-12-17 from the Crossref record of the DOI (OpenQuestions.md section 4); the page count is left out. |

#### 4.7.1 The FIAVBC keyword record

Rmd lines 11317–11332. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11319–11329 | First FIAVBC: LFIANVB true, METHC 10, CFLA0/CFLA1/CFDEFT none, merchantability 0; field 1 0/1 (CFCTYPE I/F), other values error; field 2 disabled (error) | V | `vbase/initre.f` option FIAVBC (label 14700 onward). |
| 2 | 11331 | Cubic records MCFDLN, MCDEFECT, VOLUME, VOLEQNUM, DEFECT cubic part have no effect after FIAVBC | V | `vbase/initre.f:1453`, `1483`, `1512`, `1790` (messages); facts `vol-*`. |

#### 4.7.2 Selection of the equation

Rmd lines 11333–11338. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11335 | SITSET of each variant calls NVB_REGION_CHECK and NVBEQDEF | P | Every compiled SITSET calls them except BC and ON (`canada/bc`, `canada/on` SITSET: no call). Text corrected on 2026-12-17 to every variant except BC and ON. |
| 2 | 11335 | 19 divisions; last digit set to 0; others `0000` with a warning | V | `fiavbc/nvb_region_check.f:13-30` (the routine is in the repository's `fiavbc/`, not NVEL). |
| 3 | 11337 | VEQNNC = NVB + division + species; `P` in position 11 for 111 and 131 in `0000` or `0230`; 16 woodland species with regional equations, warning when ISTATE 0 | V | `fiavbc/nvbeqdef.f:17-67`; the `P` also requires ISTDORG = 1 (managed plantation), as the text says. |

#### 4.7.3 Call sequence

Rmd lines 11339–11348. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11341 | VOLS calls NATCRS for methods 6 or 10; FVSVOL calls VOLINITNVB, which calls NVBC for `NVB` names; ITRUNC for broken tops | V | `ie/vols.f:177-180`; NVEL clone. |
| 2 | 11345 | VOLINITNVB does not call NVBC for a tree without total height, product heights, upper stem heights or broken height; JENKINS gives the biomass; DRYBIO filled, no volume, error code 4 | V | `volume/NVEL/volinit.f:694`, `785-811`; `volume/NVEL/jenkins.f:1`. Rewritten on 2026-12-18. |
| 3 | 11347 | Woodland species: volume of the regional equation by VOLINIT; biomass from the dry weight per cubic foot in Regions 5 and 6 and from WOODLAND_BIO (Chojnacky) in the other regions; foliage by JENKINS; NVBC with the default equation and cruise type `B` unless `I` | V | `volume/NVEL/volinit.f:844-912`, `935-940`; `volume/NVEL/fia_rm.f:200`; `volume/NVEL/nsvb.f:346`, `416`, `495`. Added on 2026-12-18. |

#### 4.7.4 Calculation in subroutine NVBC

Rmd lines 11349–11439. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11351–11380 | NVBC steps 1–9; cords VOL(4)/90 (79 in regions 3, 8, 9) | V | `volume/NVEL/nsvb.f:607-609` (cords); steps 1 to 9 read again on 2026-12-18 in `volume/NVEL/nsvb.f:20-626` and rewritten with their lines. |
| 2 | 11382 | Live tree decay 0; dead with no decay code uses 3 | V | NVEL `nsvb.f:166`, `238`. |
| 3 | 11384–11405 | Decay table: bark and branch remaining, density and carbon by softwood/hardwood | V | `volume/NVEL/nsvb.f:236-256` and SUBROUTINE DecayDenProp (`nsvb.f:1566`); all 30 values match. |
| 4 | 11438 | Include files: `tables1.inc` to `tables9.inc` hold tables S1 to S9; `tables10.inc` (S10) is read only by NVB_CarbonFrac, which no statement calls; `tables11.inc` (S11) the average crown ratio; `wdbkwtdata.inc` the species reference table; `regndftdata.inc` the green weight factors | V | `volume/NVEL/nsvb.f:629-801`, `1106-1126`, `1179-1185`, `1217-1240`; no CALL of NVB_CarbonFrac in `volume/NVEL`. Added on 2026-12-18. |

#### 4.7.5 Use of the results in FVS

Rmd lines 11440–11453. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11442–11447 | ABVGRD_BIO element 1, ABVGRD_CARB 15, FOLI_CARB 13 × 0.5, MERCH_BIO 6 + 8 at or above DBHMIN, CUBSAW_BIO 6 | V | `ie/vols.f:211-254`. |
| 2 | 11450 | GRADD percentile arrays; CUTS; FIAVBC tables | V | Facts `vol-*`; not reread. |
| 3 | 11452 | MINHARV field 5 accepted in all variants with FIAVBC, otherwise only CS, LS, NE, SN; FVS53 | V | `vbase/cuts.f:409-417`. |

### 4.8 Regeneration establishment

Rmd lines 11454–11457. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11456 | Establishment extension in all variants; climate; EFVS section 5.4; chapter 10 | V | Every source list compiles an establishment version (chapter 10, facts `reg-*`); EFVS reference N. |

### 4.9 Computing crown ratio change and crown width

Rmd lines 11458–11461. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11460 | Crown ratio and crown width are the last attributes of the cycle | V | `base/gradd.f:250` (CROWN), `254` (CWIDTH), after UPDATE at `180`. |
| 2 | 11460 | Change limited to 1 percent of the crown ratio per year, AK increase 3 percent per year; CRMAX limit in most variants | V | `ie/crown.f:532-536`; `ak/crown.f:321-323`. |

#### 4.9.1 Crown ratio change

Rmd lines 11462–11769. Status: *done*. Checked in `ie/crown.f`, `ak/crown.f`, `ut/crown.f`, `ws/crown.f`, `bm/crown.f`; the crown models were not run numerically; the open items of the earlier review are in `OpenQuestions.md` ("Crown ratio change and crown width").

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11464 | CROWN called after UPDATE; DBH and HT end-of-cycle, DG and HTG still the increments | V | `base/gradd.f:180`, `250`. |
| 2 | 11502 | Step 1: negative ICR (set by HTGSTP, FFE, budworm, tussock moth) has its sign changed and nothing else | V | `ie/crown.f:382`. |
| 3 | 11504 | Step 3: CHG limited by PDIFPY ±0.01 {4.9.1.1}; AK +0.03 | V | `ie/crown.f:532-536`; `ak/crown.f:321-323`. |
| 4 | 11505 | Step 4: "If DLOW is not more than DBH(i) and DBH(i) is not more than DHI", ICR + CHG·CRNMLT | P | Most CROWN files test `DBH .LE. DHI` (AK, BM, CA, CI, CR, CS, EC, …), but IE and EM test `DBH .LT. DHI` (`ie/crown.f:540`, `em/crown.f:458`, `467`), so in those two the upper limit is exclusive. |
| 5 | 11506–11507 | Steps 5–6: CRMAX {4.9.1.2}; ICRI < 10 with CRNMLT 1 set to CRMAX; ≤ 95; ≥ 10 when CRNMLT 1; ≥ 1 | V | `ie/crown.f:556-568`, `615-617`; `ak/crown.f:358`, `392-394`. |
| 6 | 11536 | HT in {4.9.1.2} is the height after the update (HTG added twice) | V | `ie/crown.f:556-560` after UPDATE. |
| 7 | 11538–11577 | Weibull {4.9.1.3}; SCALE forms {4.9.1.4}: 1 − 0.00167(RELDEN − 100), 1.5 − RELSDI, 1 − 0.00333(RELDEN − 50) | V | `bm/crown.f:255`; `ws/crown.f:366`; facts. |
| 8 | 11579–11614 | SN mean crown ratio forms {4.9.1.5}; CR-type and PI/JU-type crown length {4.9.1.6}: linear in HF and BA, and linear in HF | V | `ut/crown.f:229-231`; facts. |
| 9 | 11615–11769 | Remaining model forms and the variant table | V | Facts; earlier rewrite checks (not reread). |

#### 4.9.2 Crown width

Rmd lines 11770–11797. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11772 | CWIDTH called by GRADD after CROWN and by FVS once after CRATET; regeneration via CWCALC | V | `base/gradd.f:254`; `base/fvs.f:197`, `207`. |
| 2 | 11774–11777 | User CWEQN equation {4.9.1.10}; else CWCALC with IWHO 0; FIXCW multiplier, limit 99.9, not cumulative | V | `base/cwidth.f:152`, `177`. |
| 3 | 11796 | BC and ON use `metric/base/cwidth.f` | V | Facts `cvch-*`/source lists. |

##### 4.9.2.1 Crown width equations (subroutine CWCALC)

Rmd lines 11798–12025. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11800 | "CWCALC is compiled from four files" | P | The table lists three (`vie/cwcalc.f` 19 variants, `ls/cwcalc.f` CS/LS/NE/SN, `canada/on/cwcalc.f` ON), which match the source lists; the fourth file is `hi/cwcalc.f` (HI), whose row was removed. |
| 2 | 11818 | Bounds 0.5 to 99.9 ft; MIND 5.0, OMIND 1.0 (western) and 3.0 (eastern) | V | `vie/cwcalc.f:83`, `2391-2392`; `ls/cwcalc.f:76`, `2456-2460`. |
| 3 | 11820 | Hopkins index ((100·ELEV − 5449)/100) + (LAT − 42.16)·4 + (−116.39 − LONG)·1.25 | V | `vie/cwcalc.f:865-866`. |
| 4 | 11818–12025 | Equation forms and species mappings | V | Facts; not reread. |

#### 4.9.3 Crown ratio change and crown width auxiliary subroutines

Rmd lines 12026–12037. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12028–12036 | DBCHK, OPFIND/OPGET/OPDONE for CRNMULT and FIXCW; RANN in CROWN (Weibull at DBH 0; BACHLO dubbing in KT, EM, IE, BC) | V | `ie/crown.f:518` (BACHLO); facts. |

### 4.10 Computing stand density and relative density

Rmd lines 12038–12049. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12040–12048 | CCF, SDI (Stage, Zeide), relative density (Curtis, SILVAH NE only); references Dixon (2002), Krajicek, Reineke, Stage, Zeide, Shaw, Curtis, Marquis and Ernst | N | External references; the code side is checked in 4.10.1–4.10.6. |
| 2 | 12048 | DENSE source calls CCF by species "relative density by species" | V | `base/dense.f` comments (facts). |

#### 4.10.1 Density variables and subroutines

Rmd lines 12050–12139. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12052–12136 | Variable table and the table of where the measures are computed | V | Facts; DENSE calls MBACAL, CCFCAL, PCTILE, PTBAL (`base/dense.f:162`, `195`, `244`, `273`, `280`). |
| 2 | 12138 | GRINCR order: SILFTY, SDICAL and SDICLS (before), saving OLDTPA… ODR016, CUTS, DENSE if a thinning, saving AT values, SDICAL and SDICLS (after) | P | `base/grincr.f:232`, `240-241`, `281-286`, `292`, `311`, `316-321`, `322-323` match, but GRINCR also calls SILFTY a second time after the after-thinning SDICLS (`base/grincr.f:328`), which the list omits (SSTAGE at `248` and `345` is not a density routine). |

#### 4.10.2 Subroutine DENSE

Rmd lines 12140–12354. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12142–12204 | Stand sums {4.10.1.1}–{4.10.1.4}; DR016 over D ≥ DBHSDI; RELDEN from CCFCAL MODE 1 | V | `base/dense.f:185`, `190`, `195`, `251`. |
| 2 | 12206–12275 | Point sums {4.10.1.6}–{4.10.1.10}; PRDA with XMAXPT | V | `base/dense.f:217`. |
| 3 | 12276 | AVH from the 40 largest trees per acre | V | `base/dense.f:291-294`. |
| 4 | 12278–12308 | Backdating {4.10.1.11}–{4.10.1.12}: RAT = FINTH/FINT; RELDEN = first pass (C1), RELDM1 interpolated; BA likewise | V | `base/dense.f:255-264`. |
| 5 | 12309–12325 | PCTILE {4.10.1.13} | V | `base/dense.f:244`, `273`. |
| 6 | 12326–12352 | PTBAL: 0 in CS, LS, NE, ON; walk from largest diameter otherwise | V | `vbase/ptbal.f` (`CASE ('CS','LS','NE','ON')`); every variant compiles `vbase/ptbal.f`. |

#### 4.10.3 Crown competition factor (subroutine CCFCAL)

Rmd lines 12355–12471. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12357–12471 | CCFCAL forms {4.10.1.16}–{4.10.1.20}; file by variant (CS, LS, NE, ON, SN use LS; OC uses CA; OP uses PN); R5CRWD, R6CRWD or CWCALC in some | V | Thirteen `ccfcal.f` files call a crown width routine; facts. |

#### 4.10.4 Stand density index (SDI)

Rmd lines 12472–12616. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12474–12514 | SDICAL {4.10.1.21}–{4.10.1.23}; CLMAXDEN; Dixon divides by 0.54542 only, the code also by TEM | V | `vbase/sdical.f:196-216`. |
| 2 | 12515–12544 | SDICLS {4.10.1.24}, {4.10.1.25}; LEAVESP excluded when JSPEC ≠ 0 | V | Facts; `vbase/cuts.f:1477`, `1488`. |
| 3 | 12546–12566 | LZEIDE defaults; SDICALC fields | V | Facts. |
| 4 | 12568–12584 | SDICHK {4.10.1.26}: CONST = SDIMAX/0.02483133; UPMAX = min(1, PMSDIU + 0.05) | V | `base/sdichk.f:68-82`; CRATET calls SDICHK (e.g. `ak/cratet.f:664`). |
| 5 | 12585–12616 | SDIDEF and BAMAX by variant; ECOCLS limits | V | Facts; not reread. |

#### 4.10.5 Relative density

Rmd lines 12617–12705. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12619–12659 | RDCLS {4.10.1.27} (Curtis/Lu), RDCLS2 and RDSLTR (SILVAH, NE) {4.10.1.28}; CCCL {4.10.1.29} with limit 86 | V | `vbase/sdical.f:465-500`; facts. |
| 2 | 12660–12662 | CCADJ: CCCOEF 1.0 by GRINIT; activity 444; UPDATECCCOEF called by SSTAGE | V | `base/sstage.f:96`; facts. |
| 3 | 12664–12690 | BRDEN, ARDEN = (BA/GROSPC)/√RMSQD, 0 when RMSQD 0; BRDEN2, ARDEN2 via RDCLS2 | V | `vbase/evtstv.f:270`, `281`, `288-292`. |
| 4 | 12691–12705 | RDSDI of FVS_Summary2 {4.10.1.32} | V | Facts (`vbase/disply.f:325-338`). |

#### 4.10.6 Diameter limit of the SDI based mortality sums

Rmd lines 12706–12725. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12708–12725 | DBHZEIDE/DBHSTAGE in AK, BM, CR, EC, EM, NC, OP, PN, SN, SO, TT, UT, WC, WS; DBHSDI in CA, OC, ON, CS, LS, NE | V | `ca/morts.f:203`, `567`; `oc/morts.f:208`, `597`; `canada/on/morts.f:255`; DBHZEIDE appears in `ak`, `vwc`, `op`, `em/morts.f`. |

#### 4.10.7 Stand density auxiliary subroutines

Rmd lines 12726–12741. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12728–12740 | DBCHK; CCFCAL (with R5CRWD, R6CRWD, CWCALC); MBACAL; PCTILE; PTBAL; CLMAXDEN by SDICAL; SDICHK | V | `base/dense.f:162-280`; `vbase/sdical.f:216`. |

### 4.11 End-Of-Cycle Updating of stand and output information

Rmd lines 12742–12745. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12744 | End-of-cycle tasks: output tables, post-processor files, stand age reset | V | `base/fvs.f:384-417`. |

#### 4.11.1 End-of-cycle updating subroutines

Rmd lines 12746–12763. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12748 | FVS calls EXTREE; INS(1..6) in CONTRL, loaded in DIST | V | `base/fvs.f:384`; `common/CONTRL.F77:26`; `base/dist.f:59`, `69`. |
| 2 | 12750 | DISPLY; after the inventory calls DBSSUMRY2 and DBSCARBBIOSUMRY; ICL6 < 0 complete | V | `base/fvs.f:390`; `vbase/disply.f:64`, `184`, `427-428`. |
| 3 | 12752–12754 | RESAGE after DISPLY; RESETAGE option 443 with one parameter, PARMS allowed | V | `base/fvs.f:396`; `vbase/initre.f:3289-3314` (OPNEWC/OPNEW with 443). |
| 4 | 12756–12760 | MISPRT, RDPR, BRPR (subroutines or EX entries); PRTRLS, DBS_FIAVBC_TRLS, FVSSTD | V | `base/fvs.f:400-417`. |
| 5 | 12762 | Not last cycle: restart code cleared, ICYC incremented, back to TREGRO; last cycle: stop point −1, ICYC + 1, ICL6 = −99 | V | `base/fvs.f:363-367`, `426-432`. |
| 6 | 12754 | IAGE in HTGF of BM, CI, EM, IE, SO, TT and UT only up to the first cycle, before RESAGE | V | Added on 2026-12-19. `ie/htgf.f:230-231`, `bm/htgf.f:368-369`, `ci/htgf.f:255-256`, `em/htgf.f:311-312`, `so/htgf.f:379-380`, `tt/htgf.f:669-670`, `ut/htgf.f:670-671`, `base/fvs.f:376`, `396`; grep of dgf.f, htgf.f, morts.f, regent.f, crown.f and sitset.f of the variant directories and `canada/`. |

#### 4.11.2 End-of-cycle updating auxiliary subroutines

Rmd lines 12764–12775. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12766 | FORTYP computes the FIA forest type | V | Called by DISPLY (`vbase/disply.f:219`). |
| 2 | 12768–12772 | OPFIND/OPGET/OPDONE for RESETAGE, FVSSTAND, TREELIST | V | — |
| 3 | 12774 | "Subroutine SDICAL is called to compute the end-of-cycle SDI maximum" | P | No routine of the end-of-cycle step (EXTREE, DISPLY, RESAGE, PRTRLS, FVSSTD …) calls SDICAL; it is called by GRINCR before and after thinning (`base/grincr.f:240`, `322`), by SDICHK, and by the MORTS, DGF and CROWN of several variants (CROWN runs at the end of GRADD). About 75 percent that the sentence is a leftover. Corrected on 2026-12-18: the sentence now says that SDICAL is not one of the end-of-cycle updating routines, that GRINCR calls SDICAL and SDICLS before and after thinning (`base/grincr.f:240-241`, `322-323`), and points to the list of its other callers, which include MORTS and CROWN in the AK, CA, NC, OC, OP, PN, WC, and WS variants (`ak/crown.f:85`). |

## 5 Projection Summarization Phase

Rmd lines 12776–12779. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12778 | After the last cycle: final reports, another stand, or stop | V | `base/fvs.f:426-462`; `base/fvs.f:90-92` (next stand). |

### Summarization arrays

Rmd lines 12780–12781. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12780 | Heading | D | — |

#### Output Generation Arrays

Rmd lines 12782–12848. Status: *done*. Checked with `ver/chkarr.py` (block, type) and the code.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12784–12848 | ICL6, JOSTND, INS(6), LSTART, LFLAG, ICYC (CONTRL), IOPCYC (OPCOM, INTEGER(MAXACT)): blocks and types | V | `common/CONTRL.F77`, `common/OPCOM.F77:131`. |
| 2 | 12784–12848 | ICL6 −99 complete, > 0 in progress; JOSTND unit 16 | V | `base/fvs.f:432`; `ie/blkdat.f:58`. |
| 3 | 12784–12848 | JOSCRT "local", unit 93, GENRPT scratch file | P | Unit 93 is right (`base/genrpt.f:26`), but JOSCRT is in the named COMMON /GENRCM/ of GENRPT (`base/genrpt.f:15`), not a local variable. Corrected on 2026-12-18: the COMMON block column gives GENRCM. |
| 4 | 12784–12848 | LSTART and LFLAG ".TRUE. to restart next stand initialization" | V | `base/fvs.f:90-91` set both at the start of each stand; LFLAG is also set before ESOUT (`base/fvs.f:454`). The description was that of the multi-stand table. Corrected on 2026-12-18 for the final reports: LSTART is false from `base/fvs.f:355` and DISPLY tests it (`vbase/disply.f:60`, `97`); LFLAG is set true before ESOUT so that ESOUT writes no line of dashes (`base/fvs.f:454-455`, `estb/esout.f:50-54`); Direction INPUT. |

#### Multi-Stand Processing Arrays

Rmd lines 12849–12905. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12849–12905 | LSTART, LFLAG, ICYC, NCYC, ITRN, IREC2 … blocks, types and descriptions | V | `ver/chkarr.py`: all rows ok. |

### 5.1 Producing final FVS reports

Rmd lines 12906–12908. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12906 | Heading | D | — |

#### 5.1.1 Final report subroutines

Rmd lines 12909–12930. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12911 | Stop point −1, ICYC + 1, ICL6 = −99, SDICLS for the end SDI, DISPLY | V | `base/fvs.f:426-444`. |
| 2 | 12913 | DISPLY: ENDFILE of the example-tree scratch file, PRTEXM to JOSTND | V | `vbase/disply.f:374-375`. |
| 3 | 12915 | ECEND when LECON; entry of ECVOLS; −999 on JOSUME | V | `vbase/disply.f:400`; `base/ecvols.f:138-152`. |
| 4 | 12917–12919 | GROHED, LBSPLW, SUMOUT (calls DBSSUMRY), OPLIST (calls DBSCMPU), DBSSUMRY2 and DBSCARBBIOSUMRY | V | `vbase/disply.f:408-412`, `427-428`; `vbase/sumout.f:209`; `base/oplist.f:156`. |
| 5 | 12921–12923 | SSTAGE three times (`base/grincr.f:248`, `345`, `base/fvs.f:449`); LCALC only after STRCLASS; EVUST4 in the first cycle | V | `base/ksstag.f:32`; `base/sstage.f:106-119`. |
| 6 | 12925–12929 | SVOUT; ESOUT, CVOUT, MPBOUT, DFBOUT, TMOUT, BWEOUT, BRROUT; GENPRT | V | `base/fvs.f:450-462`. |

#### 5.1.2 Final report auxiliary subroutines

Rmd lines 12931–12960. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12933–12935 | DBSCMPU by OPLIST; DBSSUMRY by SUMOUT; DBSSUMRY2, DBSCARBBIOSUMRY by DISPLY; EXDBS entries | V | See 5.1.1. |
| 2 | 12937 | ECLBL when LECON, entry of ECVOLS | V | `vbase/disply.f:416`. |
| 3 | 12939–12941 | FORTYP; GRDTIM retrieves the date and time | V | `vbase/disply.f:219`; GRDTIM is called by `base/filopn.f`, `getsed.f`, `ecvols.f`, `vbase/fvsstd.f`. |
| 4 | 12943–12953 | OPBISR, OPCYCL, OPDONE/OPFIND/OPGET, OPSORT | V | — |
| 5 | 12955 | REVISE returns the date of the last git commit at build time | V | `vbase/revise.f` (FVSVER_DATE); `bin/makefile:88`, `105` (`git log -1 --format=%cd`). |
| 6 | 12957 | "Subroutine SDICAL is called to compute the end-of-cycle SDI maximum" | P | Same sentence as 4.11.2; at the end of the projection FVS calls SDICLS (`base/fvs.f:440`), not SDICAL. Corrected on 2026-12-18: the sentence now says that SDICLS computes the SDI at the end of the projection, stored as the before-thinning and after-thinning values (`base/fvs.f:440-442`). |
| 7 | 12959 | Extension keyword routines ESKEY, TMKEY, … "DFB key" | D | "DFB key" is written with a space (the routine is DFBKEY). |

### 5.2 Running more than one stand

Rmd lines 12961–12968. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12963 | FVS returns, is called again, sets LSTART, LFLAG TRUE and ICYC 0, calls INITRE; STOP ends the run | V | `base/fvs.f:90-92`. |
| 2 | 12965–12967 | Serial and parallel runs | V | Descriptive; parallel covered in chapter 8. |

## 6 Option Processing Logic

Rmd lines 12969–12982. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12971 | Immediate options (STDINFO elevation) versus scheduled options (thinning) | V | Descriptive. |
| 2 | 12973–12981 | Figure 6-1 | D | Interactive figure; links checked by the earlier figure audit. |

### 6.1 General logic and table structure

Rmd lines 12983–12996. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12985 | OPNEW stores the activity code, the date (IDATE) and the parameters; IACT(i,j) is a 2-D array in OPCOM | V | `common/OPCOM.F77:36` (`IACT(MAXACT,5)`, `IDATE(MAXACT)`). |
| 2 | 12987 | IF-THEN activities: the date is years after the event | V | Chapter 7 (EVTACT). |
| 3 | 12991 | ALG___ for expressions; ALGSLP linear interpolation used in FFE and the climate extension; EV___ and OP___ prefixes | V | `base/algslp.f:1`; ALGSLP is used in `fire/*/fmcfmd.f`, `fire/ne/fmsfall.f`, `clim/base/clgmult.f`, `clim/base/clauestb.f`. |
| 4 | 12993 | LB___ routines for AGPLABEL and SPLABEL | V | `base/lb*.f`. |
| 5 | 12995 | OPCACT stores a string; OPGETC is an entry of OPFIND; OPGET and OPGET2 for numbers | V | `base/opcact.f:1`; `base/opfind.f:110`; `base/opget2.f:1`. |

### 6.2 Understanding option codes and activity numbers

Rmd lines 12997–13004. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12999 | THINABA is keyword 27 of TABLE with activity 226; ITRSL1 and ITRSL2 in OPLIST | V | `base/keywds.f` (TABLE(27) = THINABA); `base/oplist.f:39-59` (NTRSLT 148; 226 ↔ 27). |
| 2 | 13001 | Extension activities have their own coding | V | Descriptive. |

### 6.3 Adding new keyword records

Rmd lines 13005–13012. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13007–13011 | Seven steps; steps 3 and 5 only with a year/cycle field; CRNMULT example | V | Descriptive; the CRNMULT facts are checked in 6.3.1–6.3.4. |

#### 6.3.1 Adding the keyword record name

Rmd lines 13013–13026. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13015–13025 | TABLE in KEYCOM sized by ISIZE (PARAMETER); KEYWDS DATA; CRNMULT location 96 | V | `common/KEYCOM.F77:8-11` (ISIZE 150); `base/keywds.f` (TABLE(96) = CRNMULT). |

#### 6.3.2 Add the activity code (if necessary)

Rmd lines 13027–13036. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13029–13035 | ITRSL1 ascending, NTRSLT; CRNMULT 96 in ITRSL2 at the position of its activity code | V | `base/oplist.f:39-59`; 81 ↔ 96. |

#### 6.3.3 Adding code to read and process the keyword record

Rmd lines 13037–13064. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13039–13047 | INITRE computed GO TO after 90 CONTINUE; label 9800 in position 96 for CRNMULT | V | `vbase/initre.f` (`90 CONTINUE`; 147 labels; 9800 is the 96th), `3424` (`9800 CONTINUE`). |
| 2 | 13049–13057 | CRNMULT activity 81 processed in CROWN of every variant (MYACTS) | V | `ie/crown.f:94` (`DATA MYACTS/81/`). |
| 3 | 13057 | CWIDTH and FFERT accomplish one activity; CUTS deals with 23 activities in 3 groups | V | `vbase/cuts.f:80` (`MYACTS(23)`); OPFIND for MYACTS(1), MYACTS(2…22) and MYACTS(23) (`403`, `429`, `1873`), with a pre-check of 15 at `397`. Not three groups: four OPFIND calls (200 alone, 201 to 248, 249 alone, 223 to 237 for THINAUTO); the sentence was corrected on 2026-12-18 (`vbase/cuts.f:80-84`). |
| 4 | 13059–13063 | Step 6 | V | Descriptive. |

#### 6.3.4 Assign parameter default values and add variables to subroutines GETSTD and PUTSTD

Rmd lines 13065–13077. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13067–13075 | GRINIT defaults; GETSTD and PUTSTD for stop/restart | V | `pg/getstd.f`, `pg/putstd.f`. |

## 7 Event monitor logic

Rmd lines 13078–13101. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13080 | Events are logical expressions; activities scheduled when true | V | `base/evif.f`, `base/evmon.f`. |
| 2 | 13082–13100 | Figures 7-1 and 7-2 | D | Interactive figures. |

### Event monitor arrays

Rmd lines 13102–13103. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13102 | Heading | D | — |

#### Event Monitor Control Arrays

Rmd lines 13104–13175. Status: *done*. Checked with `ver/chkarr.py` and `common/OPCOM.F77`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13106–13175 | IEVACT, IEVNTS, IEVCOD, PARMS, IPHASE, LOPEVN (OPCOM), LTRIP, ICYC, IY (CONTRL): blocks | V | All rows "ok" for the block; IEVACT(MAXEVA,6), IEVNTS(MAXEVT,3) and IEVCOD(MAXCOD) are given with symbolic dimensions (i,j) and (k). The dimensions replaced (i,j) and (k) on 2026-12-18 (`common/OPCOM.F77:36-37`). |
| 2 | 13106–13175 | IPHASE 1 before thinning, 2 after; LOPEVN true when the activities follow an IF-THEN | V | `common/OPCOM.F77:137-141`. |
| 3 | 13106–13175 | IY: IY(1) inventory year; cycle c covers IY(c) to IY(c+1) − 1 | V | FVSie run of the cycle check (see 7.1). |

#### Expression Evaluation Arrays

Rmd lines 13176–13237. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13178–13237 | XREG, LREG, TSTV1–TSTV5 (OPCOM) with MXXREG, MXLREG, MXTST1–5 | V | `ver/chkarr.py`: all ok. |
| 2 | 13178–13237 | TSTV1 from phase 1 cycle 1; TSTV2 phase 2 each cycle; TSTV3 phase 1 from cycle 2; TSTV4 when LTSTV4; TSTV5 COMPUTE | V | `common/OPCOM.F77:186-190`. |

#### Event Variables Groups

Rmd lines 13238–13259. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13240–13259 | Groups 1–5 | V | `common/OPCOM.F77:186-190`. The code range of group 5 ("varies") was corrected on 2026-12-18 to 501 to 899 (`base/evkey.f:45`, `base/evldx.f:103-118`). |

### 7.1 Event monitor logic and structure

Rmd lines 13260–13422. Status: *done*. Tables 7-1 and 7-2 were checked by running FVSie (`DEBUG` keyword) on `IF BTOPHT GT 80` and `IF MIN(10,BBA,ABA,1) GT 5` (scratchpad `cyc/rpn/rpn.out`); the cycle text and Table 7-3 by the FVSie stop-point runs of this session.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13262 | IF read by EVIF; EVCOMP calls ALGCMP; code in OPCOM | V | `base/evcomp.f:91`. |
| 2 | 13264 | IEVACT activity groups; IEVNTS rows point into IEVCOD | V | `common/OPCOM.F77`. |
| 3 | 13266 | RPN; ALGCMP converts to postfix | V | Run: `IOPCOD = 109 8999 6 0`. |
| 4 | 13266–13299 | Table 7-1: codes 109 (BTOPHT), 1001 ("constant number 1 … stored in the first location of array PARMS"), 6 (GT), 0 | X | The run gives 109, 8999, 6, 0: EVCOMP (and EVUSRV, EVTACT) pass ITOPRM as the top pointer, which OPINIT sets to MAXPRM = 7999 (`base/opinit.f:26`, `common/OPCOM.F77:11`), so ALGCMP stores the constants of event-monitor expressions from the top of PARMS down (`base/algcmp.f:316-325`, `355-357`); 80 is PARMS(7999), code 1000 + 7999 = 8999. Codes 109 and 6 are right. Corrected on 2026-12-18 (the code is the truth): the table gives 8999, and the text before it says that the code is 1000 plus the location in PARMS and that the constants are stored from the top down (`base/evldx.f:74-75`, `base/evcomp.f:91-92`). |
| 5 | 13300 | ALGKEY comments list the codes; repeated in ALGEVL | V | `base/algkey.f:60-310`. |
| 6 | 13302 | MIN is 109NN (NN = number of arguments) | V | `base/algkey.f:297` (10900); run: 10904. |
| 7 | 13302–13341 | Table 7-2: 1002 (10, "second location of PARMS"), 107 (BBA), 205 (ABA), 1001 (1, first location), 10904, 0 | X | The run gives 8998, 107, 205, 8997, 10904 (then the GT 5 of the test): 10 is PARMS(7998) and 1 is PARMS(7997), top-down as for Table 7-1 (the first IF had used PARMS(7999)). The order and the codes of BBA, ABA and MIN are right. Corrected on 2026-12-18: the table gives 8998 and 8997 and is stated to follow the expression of Table 7-1. |
| 8 | 13342 | EVMON calls EVTSTV; evaluated twice per cycle, phase 1 before CUTS and phase 2 after | V | `base/grincr.f:260` (`EVMON (1,1)`), CUTS at `292`, `357` (`EVMON (2,1)`). |
| 9 | 13344 | EVTSTV loads state variables, COMPUTE, extension interface (PNV) | V | `vbase/evtstv.f`. |
| 10 | 13346 | Undefined variable makes the expression undefined; ABA undefined in phase 1 | V | `common/OPCOM.F77:186-188` (TSTV2 known from phase 2). |
| 11 | 13348 | Timing of events (Crookston 1990) | N | External reference; behavior follows the two phases. |
| 12 | 13350–13414 | When the cycle number and year change; EVTSTV stores YEAR, CYCLE, CENDYEAR only in phase 1; EVPHASE; Table 7-3 | V | `base/fvs.f:363-376`; `base/grincr.f:65-66`; `vbase/evtstv.f:261`, `284`, `311-312`, `493-573`; FVSie stop-point runs (two stands, every stop point). |
| 13 | 13415 | Stop year Y taken in the cycle with IY(c) ≤ Y < IY(c+1); YEAR = IY(c) | V | `base/cmdline.f:431-433`, `467-469`; run: stop at 2003 returned 2000. |
| 14 | 13417 | New functions added to ALGKEY and evaluated in ALGEVL | V | — |
| 15 | 13419 | Group 1 codes in the hundreds; BGMD 159, LOCCODE 160 (group 1), AGMD 238 (group 2) | V | `base/algkey.f:157`, `159`, `204`. |
| 16 | 13421 | THEN/ALSOTRY multiplier for the former PPE; IEVACT column 6 set in EVTACT, tested in OPSAME | V | `base/evtact.f:130`, `136`, `195`, `228`; `base/opsame.f:51`. |

### 7.2 Adding new pre-defined variables and functions

Rmd lines 13423–13426. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13425 | Steps follow | D | — |

#### 7.2.1 Steps in adding a new event monitor variable to FVS

Rmd lines 13427–13452. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13429–13452 | Five TSTV arrays in OPCOM sized by MXTST1–MXTST5; LTSTV4, LTSTV5; ALGKEY N1–N8, CTAB and IOPT arrays; EVTSTV computes the value | V | `common/OPCOM.F77`; `base/algkey.f:333-375` (CTAB2, CTAB3, CTAB5, IOPT6 …). |

#### 7.2.2 Steps in adding a new event monitor function to FVS

Rmd lines 13453–13480. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13455–13480 | ALGKEY; ALGEVL GO TO just before 301 CONTINUE; EVLDX | V | `base/algevl.f:393-397`; `base/evldx.f`. |

## 8 Stop/restart and the FVS API

Rmd lines 13481–13508. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13483–13485 | Stop/restart and FVS API wiki pages | N | External pages. |
| 2 | 13487 | fvsGetVersion and fvsGetBuildInfo in `base/version.f90`; version (org); six labeled lines; --version and --build-info | V | `base/version.f90:79-93`, `119-124`; `base/main.f90:17`, `21`. |
| 3 | 13489–13507 | Figures 8-1 and 8-2 | D | Interactive figures. |

### Stop and restart arrays

Rmd lines 13509–13510. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13509 | Heading | D | — |

#### Stop/Restart Control Arrays

Rmd lines 13511–13582. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13513–13582 | fvsRtnCode, restartcode, stopstatcd, major/minor stop codes and years (GLBLCNTL INTEGER); stopptfile, restartfile (GLBLCNTLC CHARACTER*250) | V | `ver/chkarr.py` (blocks ok); `common/GLBLCNTL.F77:6`, `13`. |
| 2 | 13513–13582 | fvsRtnCode −1/0/1/2; majorstopptyear 0 disables the stop | V | `common/GLBLCNTL.F77:24-28`; `base/cmdline.f:426`. |
| 3 | 13513–13582 | minorstopptyear "above 0 limits the stop to the cycle that contains the year, 0 or below applies no limit" | V | `base/cmdline.f:467-469` (the code stops when the year is 0). The comment of `common/GLBLCNTL.F77:57` says "0 = Never stop", which the code does not do. |

#### Stop Point Codes

Rmd lines 13583–13630. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13583–13630 | Stop points 1–4 in GRINCR, 5–6 in GRADD, 7 and −1/100 in FVS; locations and uses | V | `base/grincr.f:252`, `264`, `349`, `361`; `base/gradd.f:170`, `210`; `base/fvs.f:185`, `426`. |
| 2 | 13583–13630 | Stop point 7 "Cycle 0, after the input data are read and prepared, before calibration (CRATET)" | P | The location is right (`base/fvs.f:185`, before CRATET at `197`), but ICYC is 1 at the call (`base/fvs.f:176`, set for OPCSET), so the year test of the stop uses IY(1) to IY(2); the FVSie run returned CYCLE 1 values not yet stored at stop 7 (see 7.1). |

#### Stop Point 5 and the Diameter Increment

Rmd lines 13631–13650. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13633–13650 | At stop 5: DBH not updated; DG inside bark on the cycle basis; HTG, HT; WK2, PROB not reduced | V | `base/gradd.f:77-91`, `170`, `180`. |
| 2 | 13633–13650 | API dg, htg, mort, dbh read/write DG, HTG, WK2, DBH directly | V | `base/apisubs.f:153-167`. |
| 3 | 13633–13650 | Restart with code 5: TREGRO skips GRINCR; GRADD branches to UPDATE (label 57) | V | `base/tregro.f:34`; `base/gradd.f:56`, `177-180`. |
| 4 | 13633–13650 | UPDATE steps; BRATIO with the updated height; DGDRIV copies DG to WK1 next cycle | V | `base/update.f:65-115`; `ie/dgdriv.f:142`. |

#### Data Persistence Arrays

Rmd lines 13651–13678. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13653–13678 | jstash 71 (write), jdstash 72 (read), −1 if none; readFilePos; seekReadPos; PUTSTD/GETSTD | V | `base/cmdline.f:81-82`, `154`, `186`; `ver/chkarr.py`. |

### 8.1 Stop and restart logic and structure

Rmd lines 13679–13690. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13681 | No FORTRAN STOP except in MAIN; return codes | V | Earlier check (OpenQuestions chapter 8: "STOP only in MAIN"). |
| 2 | 13683–13687 | Stop points; COMMON memory in the shared library; stop point file in program mode | V | `base/cmdline.f`; `pg/putstd.f`. |
| 3 | 13689 | Wiki | N | External. |

### 8.2 Stop and restart subroutines

Rmd lines 13691–13712. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13693–13697 | CMDLINE holds the routines; GLBLCNTL; fvsRestart with --restart= | V | `base/cmdline.f:276`. |
| 2 | 13699 | fvsStopPoint compares the location code with the stored request | V | `base/cmdline.f:400-475`. |
| 3 | 13703 | fvsGetRestartCode at the start of GRINCR, TREGRO and GRADD | V | `base/tregro.f:31`; `base/gradd.f:52`. |
| 4 | 13705 | getAmStopping after a call | V | `base/tregro.f:36`. |
| 5 | 13707–13711 | PUTSTD and GETSTD; origin in the PPE (Crookston and Stage 1991); two binary streams | V | `pg/putstd.f`, `pg/getstd.f`. |

#### 8.2.1 Subroutines called within FVS

Rmd lines 13713–13748. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13715 | API wiki | N | External. |
| 2 | 13717–13721 | PUTSTD, GETSTD; IFWRIT, LFWRIT, BFWRIT, CHWRIT and the READ counterparts in PUTGETSUBS; CHWRIT called by CHPUT | V | `pg/putgetsubs.f:1-242`; `pg/chput.f:57-64`. |
| 3 | 13723–13735 | VARPUT/VARGET; CVPUT/CVGET; MISACT, MSPPPT, MSPPGT; ECNPUT/ECNGET; FMPPPUT/FMPPGET; DBSPPPUT/DBSPPGET; CLPUT/CLGET; subroutines or EX entries | V | `pg/putstd.f:828-883`; `base/excov.f:93`, `105`; `base/execon.f:143`, `155`; `base/exfire.f:483`; `base/exclim.f:52`, `65`. |
| 4 | 13737 | Other routines for root disease, west-wide pine beetle, budworm | V | RDPPPT/RDPPGT, BMPPPT/BMPPGT, BWEPPPT (OpenQuestions chapter 8 note). |
| 5 | 13739–13747 | fvsRestart, fvsGetRestartCode, getAmStopping, fvsGetRtnCode (0/1/2), fvsSetRtnCode | V | `base/cmdline.f:255`, `276`, `369`, `386`, `480`. |

### 8.3 The rFVS R Package Interface

Rmd lines 13749–13752. Status: *done*. Checked against the rFVS source cloned from USDAForestService/ForestVegetationSimulator-Interface (`rFVS/`, DESCRIPTION version 2024.07.01, commit of Dec 4 2026). R is not installed, so no example was run. On 2026-12-18 R was installed, FVSie was built as a shared library, rFVS 2026.12.04 was installed, and the examples were run (see the rows below).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13751 | rFVS gives an R interface to FVS run as a shared library | V | `rFVS/DESCRIPTION`. |

#### 8.3.1 Overview and Purpose

Rmd lines 13753–13773. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13755–13773 | Purpose; version 2024.07.01; 24 exported functions | V | `rFVS/DESCRIPTION`; `rFVS/NAMESPACE` (24 `export` lines). Corrected on 2026-12-18: the license is CC0, not MIT, in 2024.07.01 and 2026.12.04 (`rFVS/DESCRIPTION`), and the author is given as in DESCRIPTION; a note now says that 2026.12.04 adds six functions, four of which call routines that are not in this source and two of which a gfortran build cannot call by name. Changed again on 2026-12-18 by the user's decision: the note on the six functions of 2026.12.04 was removed; the Rmd documents 2024.07.01. |

#### 8.3.2 Architecture and Design

Rmd lines 13774–13787. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13776–13787 | R calls the shared library through `.C()`/`.Fortran()`; state stays in COMMON | V | `rFVS/R/*.R` (all compiled calls are `.C` or `.Fortran`). Corrected on 2026-12-18: the text said only `.C()`; 14 calls use `.C()` and 21 use `.Fortran()` (`rFVS/R/*.R`), and the C wrappers are `base/apisubsc.c` in the FVS library. |

#### 8.3.3 Core Functions and Workflow

Rmd lines 13788–13791. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13788 | Heading | D | — |

##### 8.3.3.1 Library Loading and Configuration

Rmd lines 13792–13831. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13794–13831 | fvsLoad(fvsProgram, bin), fvsSetCmdLine(cl), fvsMakeKeyFile(keyFileName, runTitle, standIDs, inDataBase, outDataBase, ncycles, moreKeywords), fvsSetupSummary(asum) | V | Formals of `rFVS/R/fvsLoad.R:13`, `fvsSetCmdLine.R:11`, `fvsMakeyFile.R:24`, `fvsSetupSummary.R:13`. Corrected on 2026-12-18: `fvsSetCmdLine()` returns, invisibly, the list from `.C()`, whose third element is the return code (`rFVS/R/fvsSetCmdLine.R:16-17`; tested: 1 for a keyword file that cannot be opened). |

##### 8.3.3.2 Simulation Execution

Rmd lines 13832–13866. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13834–13866 | fvsRun(stopPointCode, stopPointYear); fvsInteractRun with trace, BeforeEM1, AfterEM1, BeforeEM2, AfterEM2, BeforeAdd, BeforeEstab, SimEnd | V | `rFVS/R/fvsRun.R:32`; `fvsInteractRun.R:35-55` (the names are read from `...`). Checked on 2026-12-18 (rFVS 2026.12.04 with FVSie built from this repository and `rFVS/tests/iet01.key`): `fvsRun(7, 1990)` stopped at code 7 and `fvsRun(7, 2000)` did not, so the year applies to code 7 as the Rmd says (`base/cmdline.f:467-469`); the rFVS help is wrong. Added: `fvsRun()` sets a request only when both arguments are given (`rFVS/R/fvsRun.R:35`), and `fvsInteractRun()` sets one request at a time with year -1 and has no block for code 7 (`rFVS/R/fvsInteractRun.R:71-85`). |

##### 8.3.3.3 Data Retrieval Functions

Rmd lines 13867–13923. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13869–13923 | fvsGetDims (ntrees, ncycles, nplots, maxtrees, maxspecies, maxplots, maxcycles), fvsGetTreeAttrs(vars), fvsGetSummary, fvsGetStandIDs, fvsGetSpeciesCodes, fvsGetSpeciesAttrs(vars), fvsGetEventMonitorVariables(vars), fvsGetRestartcode, fvsGetSVSDims, fvsGetSVSObjectSet, fvsUnitConversion(name) | V | Formals match; `rFVS/R/fvsGetDims.R:15-16`. Corrected on 2026-12-18 (tested with rFVS 2026.12.04 with FVSie built from this repository and `rFVS/tests/iet01.key`): the API tree attribute is `ptbalt`, not `ptbal`, and the API has 30 tree attributes (`base/apisubs.f:98-246`); `fvsGetSummary()` and `fvsGetSpeciesCodes()` return matrices, `fvsGetStandIDs()` a list, and `fvsGetSVSDims()` the current and maximum numbers of objects. |

##### 8.3.3.4 Data Modification Functions

Rmd lines 13924–13975. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13926–13975 | fvsAddTrees(newtrees), fvsCutNow(propcut), fvsSetTreeAttrs(vars), fvsSetSpeciesAttrs(vars), fvsAddActivity(year, activity, parms), fvsSetEventMonitorVariables(vars) | V | Formals match. |

##### 8.3.3.5 Utility Functions

Rmd lines 13976–13984. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13978–13984 | fvsCompositeSum(allsum); fvsSetupSummary adds TPrdTpa, TPrdTCuFt, TPrdMCuFt, TPrdBdFt | V | `rFVS/R/fvsCompositeSum.R:9`; `fvsSetupSummary.R:18`, `38`. Corrected on 2026-12-18: `fvsCompositeSum()` returns a list of `sumTable`, `ForType`, `SizeCls` and `StkCls` (`rFVS/R/fvsCompositeSum.R:103`). |

#### 8.3.4 Typical Workflow

Rmd lines 13985–14016. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13987–14016 | Workflow sketch (not run) | N | The section itself says it has not been run. Checked on 2026-12-18: run with rFVS 2026.12.04 with FVSie built from this repository and `rFVS/tests/iet01.key` (year 2000 in place of 2025); every call returned without error. The text now says so. |

#### 8.3.5 Integration with FVS API and Stop/Restart

Rmd lines 14017–14070. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14019–14040 | fvsRun uses the stop point codes; state in memory; restart via fvsGetRestartCode | V | `rFVS/R/fvsRun.R`. Corrected on 2026-12-18: point 5 said that `fvsRun()` uses `fvsGetRestartCode()` to jump back; FVS itself reads the restart code (`base/fvs.f:79`, `base/grincr.f:78`, `base/tregro.f:36`, `base/gradd.f:52`). Corrected on 2026-12-18: Memory Management said that rFVS keeps all state in memory "unlike standalone FVS with restart files" and that the "only limitation is available RAM"; it now says that `fvsRun()` stops without storing, that `--stoppoint=code,year,file` passed to `fvsSetCmdLine()` stores each stand in the stop point file and `--restart=file` reloads them (`base/cmdline.f:296-304`, `440-451`; tested with the three stands of `rFVS/tests/iet01.key`), that one stand is in memory at a time in arrays of compiled size, and that stored stands are limited by disk space. "Faster execution for iterative analyses" (not tested) was removed. |
| 2 | 14042–14068 | Mapping of each rFVS function to the compiled routines; fvsLoad checks 17 routines with is.loaded; routines not called by rFVS; fvsCutTrees not implemented | V | `.C`/`.Fortran` names extracted from every `rFVS/R/*.R` file match the list; `rFVS/R/fvsLoad.R:38-44`; `base/apisubs.f:1008-1027` (`print *,"Not yet implemented"`). Corrected on 2026-12-18: the text said that `fvsGetVersion` and `fvsGetBuildInfo` can be called with `.C()` or `.Fortran()`; they are module procedures without a C binding (`base/version.f90:22`, `79`), not exported under those names by a gfortran build (`nm -D`), and rFVS `fvsGetVersion()` fails (tested). |

#### 8.3.6 Advanced Use Cases

Rmd lines 14071–14126. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14073–14126 | Advanced use cases (sensitivity analysis, …) | N | Illustrative examples, not run. Checked on 2026-12-18: the three sketches ran with rFVS 2026.12.04 with FVSie built from this repository and `rFVS/tests/iet01.key`. The multiplier sketch gave final total cubic-foot volumes of 9858, 11880 and 13116; the site index sketch gave the same summary each time, because IE diameter growth uses site index only for species 13 and 15 to 22 (`ie/dgf.f:453-503`, `580-585`). The text now gives these results. |

#### 8.3.7 Installation and Configuration

Rmd lines 14127–14179. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14129–14179 | Prerequisites, building the shared library, install_github, load_all | N | Not tested (OpenQuestions chapter 8: unsourced and untested). Corrected on 2026-12-18: the build steps ("modify build scripts to include shared library flags") were replaced by the tested `make FVSie.so` in `bin` (`bin/makefile`); installation option 2 was tested; options 1 and 3 were not (no devtools). The tests folder holds a keyword file and tree data, not a test suite. |

#### 8.3.8 Comparison with Other FVS Interfaces

Rmd lines 14180–14193. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14182–14193 | Comparison with FVSOnline and other interfaces | N | Descriptive. Corrected on 2026-12-18: the line "Command-line FVS can create restart files; rFVS keeps state in memory" now says that both can write and reload stop point files and that the stop points of `fvsRun()` keep the current stand in memory. The rest is kept by the user's decision; fvsOL runs FVS through rFVS (`fvsOL/DESCRIPTION`, `fvsOL/R/server.R:4448-4455`). |

#### 8.3.9 Limitations and Considerations

Rmd lines 14194–14217. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14196–14217 | Limitations (performance, memory, error propagation) | N | Not checked against the rFVS code (OpenQuestions chapter 8). Corrected on 2026-12-18: the error handling claim was replaced by tested facts (return code 1 for a keyword file that cannot be opened; an invalid keyword goes to the main output file and `fvsRun()` returns 0). The other bullets are still unchecked. Changed on 2026-12-18 by the user's decision: the Performance bullets (not tested) were removed, and the Memory bullets now say that FVS holds one stand in memory at a time and that more stands use more disk space or R memory, not more FVS memory. |

#### 8.3.10 Future Developments

Rmd lines 14218–14230. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14220–14230 | Future developments (e.g. fvsOptimizeThinning) | N | Unsourced; fvsOptimizeThinning does not exist in rFVS or FVS. Kept by the user's decision (2026-12-18). |

#### 8.3.11 References and Resources

Rmd lines 14231–14239. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14233–14239 | Repository and resource links | V | The rFVS repository URL resolves (cloned in this pass). |

## 9 ORGANON-FVS variants

Rmd lines 14240–14243. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14242 | CR uses GENGYM, NE/CS/LS TWIGS, OC/OP ORGANON | V | `cr/gemdg.f`; facts. |

### 9.1 Traditional embedding of equations from another model

Rmd lines 14244–14265. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14246–14250 | Traditional embedding; CR DGDRIV → DGF → GEMDG | V | `cr/dgf.f`, `cr/gemdg.f`. |
| 2 | 14254 | GEMDG uses CASE in parts; IDDS selects the future-diameter conversion | V | `cr/gemdg.f:25`, `54`, `123`. |
| 3 | 14262 | Point 5: the stagnation multiplier is applied "for all species" | P | `cr/gemdg.f:364` applies DSTAG only when ISTAGF(IS) ≠ 0; ISTAGF is 0 by default (`cr/grinit.f:340`) and set by field 7 of SDIMAX (`vbase/initre.f:3184-3199`). |
| 4 | 14264 | Point 6: Black Hills model type (IMODTY 3) 20 percent reduction | V | `cr/gemdg.f:368` (species 13 PP and 36 CI, which uses the PP equation). |

### 9.2 ORGANON-FVS model structural differences

Rmd lines 14266–14273. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14268–14272 | FVS routines call the ORGANON source routines and use the results | V | `oc/dgdriv.f` EXECUTE call (facts `orgx-call-*`). |

#### 9.2.1 Code limits on the number of tree records

Rmd lines 14274–14277. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14276 | ORGANON limited to 2000 records, hard coded; FVS MAXTRE 3000 in OC and OP | V | `organon/execute2.f:34-37`; `oc/common/PRGPRM.F77`, `op/common/PRGPRM.F77` (3000). |

#### 9.2.2 Species codes and tree size limits

Rmd lines 14278–14283. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14280–14282 | Valid and non-valid ORGANON records | D | Definition. |

##### 9.2.2.1 Species codes

Rmd lines 14284–14289. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14286 | NWO and SMC 11 species; "PN recognizes 38"; SWO 19; "CA recognizes 49" | P | MAXSP is 39 in PN and OP and 50 in CA and OC (`pn/common/PRGPRM.F77:12`, `ca/common/PRGPRM.F77:12`); open item in `OpenQuestions.md:767` (about 60 percent stale). Corrected on 2026-12-18 (code as the truth): CA has 50 species codes, all used (`ca/blkdat.f:154-162`), so the text now says 50; PN has 38 codes and one unused place in its 39 (`pn/blkdat.f:134-140`), so 38 is right. The numbers 38 and 49 are those of the 2018 document. |
| 2 | 14288 | Big 6 species; at least one must be present | V | Facts `orgk-*`; `oc/morts.f`. |

##### 9.2.2.2 Tree size limits

Rmd lines 14290–14297. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14292 | ORGANON minimum: HT > 4.5 ft and DBH ≥ 0.1 in; temporary 0.1 in and 4.6 ft | V | `oc/cratet.f:161-181`, `232-234`. |
| 2 | 14296 | Non-valid records use FVS equations with a 3.0-inch breakpoint | P | Open item (`OpenQuestions.md:772`): REGENT blends over 2.0 to 4.0 inches; not confirmed. Corrected on 2026-12-18: there is no single 3.0-inch breakpoint. REGENT takes the records below XMAX (4.0 inches for most species) and weights its height growth with the large-tree estimate between XMIN (2.0) and XMAX (`oc/regent.f:102`, `176`, `244-245`; `op/regent.f:117-118`, `202`, `282-283`); in OC the diameter growth of most species is weighted between 1.5 and 3.0 inches (`oc/regent.f:347-354`). The text now says so; the 3.0-inch sentence came from the 2018 document. |

#### 9.2.3 Dubbing of missing input data and calibration of ORGANON equations

Rmd lines 14298–14309. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14300–14308 | CRATET calls PREPARE (skipped with an .INP file or without valid records); ORGSPC surrogate codes; reload | V | Facts `orgx-*`, `orgk-*`; section 3.6.2.3.4 of this file. |

#### 9.2.4 The ORGANON .INP file

Rmd lines 14310–14384. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14312–14384 | INPFILE in the ORGANON block; unit 80, record length 101; line formats; RVARS to SITEAR/SDIDEF; calibration lines; tree record format; species matching | V | Batch B8 and the .INP audit (`OpenQuestions.md:860`); cites resolve. |
| 2 | 14314–14376 | Formats of the stand line (A20, 2I4, 2F5.1, 2A1, 2I3, 3I4, 3I1, 19X, 3F5.0, F6.0), calibration lines (19F5.2), line 5 (5A1, 5I1, 5F4.1, 5F6.1), tree records (I3, 2I2, 2F5.1, F4.2, F8.4, F5.2, I3, T1, A3); record length 101 | V | Checked in this pass: `vorganon/org_intree.f:107-110`, `139-150`, `152-158`, `194-198`; `vorganon/orin.f:300` (RECL=101). |

#### 9.2.5 ORGANON growth and mortality estimates

Rmd lines 14385–14388. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.1 Large tree diameter growth

Rmd lines 14389–14394. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.2 Large tree height growth

Rmd lines 14395–14400. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.3 Small tree diameter and height growth

Rmd lines 14401–14404. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. Corrected on 2026-12-18: the sentence that non-valid records are small trees below 3.0 inches now refers to the XMIN and XMAX range of REGENT described under "Tree size limits". |

##### 9.2.5.4 Mortality

Rmd lines 14405–14408. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.5 Crown ratio change

Rmd lines 14409–14412. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

#### 9.2.6 Data exchange between FVS and ORGANON in each cycle (OC and OP)

Rmd lines 14413–14566. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14415–14566 | Data exchange each cycle (OC and OP) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B1, FVSoc run with DEBUG. |

#### 9.2.7 Checks of the projection cycle and the growth effective age (OC and OP)

Rmd lines 14567–14706. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14569–14706 | Edit checks and growth effective age (HS_HG, B_HG, F_HG) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B2, 60 random cases. |

#### 9.2.8 Height growth (OC and OP)

Rmd lines 14707–14959. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14709–14959 | Height growth (HTGRO1, HTGRO2, LIMIT, HTFORTY, RAGEA, RAH40, RASITE, CON_RASI) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B3, 4,700 comparisons. |

#### 9.2.9 Crown growth and crown closure (OC and OP)

Rmd lines 14960–15111. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14962–15111 | Crown growth and closure (CROWGRO, OLDGRO, …) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B4, 30,336 comparisons (cases A and B of CROWGRO not reachable in OC/OP). |

#### 9.2.10 Mortality (OC and OP)

Rmd lines 15112–15350. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15114–15350 | Mortality (MORTAL_RUN, PM_*, RAMORT, QUAD1, SUBMAX) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B5, 36,000 comparisons. |

#### 9.2.11 Red alder plantation model type (RAP) in the OC and OP source

Rmd lines 15351–15523. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15353–15523 | RAP model type routines | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B6 (driver over the RAP routines). |

#### 9.2.12 OSU volume equations (OC and OP)

Rmd lines 15524–15756. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15526–15756 | OSU volume (VOLCAL and the SWO/NWO/SMC/RAP equations) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B7, 5,000 comparisons. On 2026-12-18 the Scribner tables SVTBL, SVTBL16 and SVTBL32 and the coefficient values of the equations were removed from the Rmd and replaced with citations of `organon/voleqns.f`. |

#### 9.2.13 ORGANON keywords, output table and stored state (OC and OP)

Rmd lines 15757–15907. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15759–15907 | ORGANON keywords, ORGTAB output, stored state | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:868-983`) with numeric checks: batch B8 (read in the earlier review; stored-state sizes recorded; not reread in this pass). |

#### 9.2.14 Wood quality and pruning code that does not run (OC and OP)

Rmd lines 15908–15944. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15910–15944 | Wood quality and pruning code that does not run | V | Batch B9 (read in the earlier review; not reread in this pass). |

#### 9.2.15 First cycle and restart of ORGANON

Rmd lines 15945–15997. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15947–15997 | First cycle and restart | V | `OpenQuestions.md:853` (open points recorded; read in the earlier review, not reread in this pass). |

## 10 Regeneration establishment in FVS variants

Rmd lines 15998–16011. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16000–16010 | Chapter scope; full model from NI (11 species, IE 23 in 2003); LAUTAL, LINGRW, STOADJ defaults in ESINIT; NOAUTALY, NOINGROW and STOCKADJ 0 make the full model run like the partial one | V | Batch R1/R2 of the regeneration rewrite (`OpenQuestions.md:1039-1058`); facts `reg-r*`. NI history (11 species, 2003) N. Corrected on 2026-12-18 (code as the truth): the sentence that the AK regeneration period was adjusted from 20 to 50 years now says that only the header comment of `ak/esnutr.f` says so and that the code limits the tallies to 20 years (`ak/esnutr.f:10`, `203`, `257`). |
| 2 | 15998–18111 | Citations of the chapter | V | `ver/cites.py`: 388 citations; 351 use a short file name with several candidates (estab.f, essubh.f …, whose copy the text names), 1 range error (10.14.2), no unresolved file. |

### 10.1 Variants and source files

Rmd lines 16012–16045. Status: *done*. Checked against all 25 source lists in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16014 | Compiled in all 25 variants; five full (AK, CI, EM, IE, KT), 20 partial; `estb` 30 files, `strp` 21 | V | `ls estb/*.f` 30, `strp/*.f` 21. |
| 2 | 16018–16031 | Table: KT estb 30; IE, EM 23; CI 22; AK 15; BM … WS 20 strp; LS, CS, NE 19; BC, ON 18; essprt from `vestb` (full) or `vstrp` (partial) | V | Counts of `../estb/` and `../strp/` lines per source list match every row (HI, not in the table, has 20 strp files and `hi/essprt.f`). |
| 3 | 16044 | `estb` copies of the seven routines are KT's; IE, EM, CI have own copies | V | Source lists. |

### 10.2 Routines of the extension

Rmd lines 16046–16089. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16046–16089 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |
| 2 | 16053 | ESINIT sets the defaults and opens the report file "once for each run" | P | Checked in this pass: INITRE calls ESINIT in the block that runs when the first keyword of a stand is read (`vbase/initre.f:172-176`), and LFIRST is set true at every entry of INITRE (`vbase/initre.f:124`), so ESINIT runs once for each stand; the full-model ESINIT reopens the report file each time without testing the unit (`estb/esinit.f:70-83`). The economics table states the same block correctly (ECINIT "once for each stand"). |

### 10.3 Calls in the projection

Rmd lines 16090–16091. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16090–16091 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.1 Calls from the base

Rmd lines 16092–16122. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16090–16091 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |
| 2 | 16099–16109 | Call sites of ESINIT, ESIN, ESNOAU, ESEZCR, ESPLT2, ESPLT1, ESFLTR, ESTUMP, ESNUTR, ESKEY, ESOUT | V | Checked in this pass with `ver/cites.py -s`: all 16 cited lines hold the stated CALL. |

#### 10.3.2 Sequence in a cycle

Rmd lines 16123–16130. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16123–16130 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.3 The routine ESTAB

Rmd lines 16131–16136. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16131–16136 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

##### 10.3.3.1 Initialization steps

Rmd lines 16137–16146. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16123–16130 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

##### 10.3.3.2 Creating the tree records

Rmd lines 16147–16166. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16131–16136 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.4 Interfaces with other extensions

Rmd lines 16167–16170. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16167–16170 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048` (routines and calls read; no numeric check). Not reread in this pass. |

### 10.4 Initialization and keywords

Rmd lines 16171–16174. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16171–16174 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1049-1059` (read; "Numeric checks. None"). Not reread in this pass. |

#### 10.4.1 Defaults of ESINIT and ESBLKD

Rmd lines 16175–16211. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16175–16211 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1049-1059` (read; "Numeric checks. None"). Not reread in this pass. |
| 2 | 16177–16207 | Defaults table (STOADJ 1.0/0.0, LAUTAL and LINGRW true/false, LSPRUT, THRES1 0.10, THRES2 0.30, MINREP 50, CONFID 5.0, IPRINT 1, INADV 0, IBLK 0, LOAD, IPINFO, NTALLY, IDSDAT and IYRLRM −9999, KDTOLD −99, XTES, NPTIDS, ITRNRM, NBWHST, HTADJ 0.0, XESMLT 1.0) | V | Checked in this pass: `estb/esinit.f:43-69` and `strp/esinit.f:40-66` match every value of both columns; ESEZCR sets INADV = 1 (`estb/esinit.f:87-88`). |
| 3 | 16208 | CI has its own ESINIT with the partial-model defaults (STOADJ 0.0, LAUTAL and LINGRW false) | V | `ci/esinit.f:73-76`. |

#### 10.4.2 Keywords of the extension, ESIN

Rmd lines 16212–16256. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16212–16256 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1049-1059` (read; "Numeric checks. None"). Not reread in this pass. |

#### 10.4.3 Parameters of the variants

Rmd lines 16257–16288. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16167–16170 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1049-1059` (read; "Numeric checks. None"). Not reread in this pass. |

### 10.5 Tallies

Rmd lines 16289–16292. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16171–16174 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.1 Tally keywords and the regeneration period

Rmd lines 16293–16301. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16175–16211 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.2 Automatic tallies

Rmd lines 16302–16340. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16212–16256 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.3 Ingrowth and calls without a tally

Rmd lines 16341–16367. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16341–16367 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.4 Choice of the call in a cycle

Rmd lines 16368–16401. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16368–16401 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.5 ESNUTR in the partial model and in AK

Rmd lines 16402–16410. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16402–16410 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.6 Stop and restart

Rmd lines 16411–16414. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16411–16414 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1060-1069` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

### 10.6 Stump and root sprouts

Rmd lines 16415–16418. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16415–16418 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.1 Stump records, ESTUMP

Rmd lines 16419–16455. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16419–16455 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.2 Creation of the sprout records, ESUCKR

Rmd lines 16456–16506. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16456–16506 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.3 Rules of the variants, ESSPRT

Rmd lines 16507–16599. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16507–16599 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.4 Compression of the tree list, ESCPRS

Rmd lines 16600–16603. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16341–16367 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.5 Report of the sprouts

Rmd lines 16604–16607. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16368–16401 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1070-1080` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

### 10.7 Site preparation and the time since a disturbance

Rmd lines 16608–16611. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16402–16410 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.1 Plot data of the inventory

Rmd lines 16612–16667. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16411–16414 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.2 Site preparation keywords

Rmd lines 16668–16677. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16415–16418 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.3 Default percentages of the preparations

Rmd lines 16678–16716. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16419–16455 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |
| 2 | 16682–16699 | ESPREP logistic predictors {10.7.3.1} (none, mechanical, burn) with all 21 coefficients | V | Checked in this pass: `estb/esprep.f:27-38` (every coefficient matches). |

#### 10.7.4 Assignment of site preparation to the plot copies

Rmd lines 16717–16763. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16456–16506 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.5 Years since the disturbance

Rmd lines 16764–16814. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16507–16599 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.6 Budworm variables of the time

Rmd lines 16815–16884. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16815–16884 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.7 Delay between the disturbance and the germination

Rmd lines 16885–16977. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16885–16977 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1081-1096` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

### 10.8 Probability of stocking, trees and species of a plot

Rmd lines 16978–16981. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16978–16981 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.1 Calibration to the inventory

Rmd lines 16982–17017. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16982–17017 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.2 Probability of stocking by series, ESTOCK

Rmd lines 17018–17113. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17018–17113 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.3 Adjustment of the probability and the keyword STOCKADJ

Rmd lines 17114–17136. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17114–17136 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.4 Trees per stocked plot, ESTPP

Rmd lines 17137–17161. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17137–17161 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.5 Number of species on a stocked plot, ESNSPE

Rmd lines 17162–17206. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17162–17206 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.6 Choice of the species of the best trees

Rmd lines 17207–17238. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17207–17238 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1097-1107` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

### 10.9 Species and heights of the natural regeneration

Rmd lines 17239–17242. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17239–17242 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.1 Probabilities of the species

Rmd lines 17243–17304. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17243–17304 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.2 Advance and subsequent status of the best trees

Rmd lines 17305–17320. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17305–17320 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.3 Heights of the best trees, ESADVH and ESSUBH

Rmd lines 17321–17417. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17321–17417 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.4 Heights of the excess trees, ESXCSH

Rmd lines 17418–17440. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17418–17440 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.5 Growth of the new records to the end of the cycle, ESGENT

Rmd lines 17441–17480. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17441–17480 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.6 Best trees of the inventory, ESFLTR

Rmd lines 17481–17504. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17481–17504 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.7 Differences between the copies of the full model

Rmd lines 17505–17528. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16815–16884 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1108-1120` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

### 10.10 Planting and NATURAL

Rmd lines 17529–17532. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16885–16977 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.1 Requests of the cycle

Rmd lines 17533–17538. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16978–16981 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.2 Age, delay and height of the trees of a request

Rmd lines 17539–17585. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16982–17017 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.3 ADDTREES, requests from an external program

Rmd lines 17586–17598. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17018–17113 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

### 10.11 Allocation of regeneration to tree records

Rmd lines 17599–17602. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17114–17136 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.1 Plot replication

Rmd lines 17603–17617. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17137–17161 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.2 Planted trees

Rmd lines 17618–17640. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17162–17206 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.3 Natural regeneration

Rmd lines 17641–17674. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17207–17238 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.4 Best trees

Rmd lines 17675–17678. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17239–17242 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.5 Passing the records to the tree list

Rmd lines 17679–17775. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17243–17304 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1039-1048`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

### 10.12 Reports

Rmd lines 17776–17779. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17305–17320 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.1 The report file

Rmd lines 17780–17783. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17321–17417 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.2 Contents of the report of a tally

Rmd lines 17784–17814. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17418–17440 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.3 Report of ingrowth

Rmd lines 17815–17818. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17441–17480 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.4 Database tables

Rmd lines 17819–17841. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17481–17504 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1121-1133` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

### 10.13 The AK version

Rmd lines 17842–17845. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17842–17845 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.1 Forest type and plot size

Rmd lines 17846–17879. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17846–17879 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.2 Probability of stocking, trees and species

Rmd lines 17880–17950. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17880–17950 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.3 Probabilities of the species

Rmd lines 17951–17976. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17951–17976 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.4 Delay, time, heights and records

Rmd lines 17977–17986. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17977–17986 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

### 10.14 The partial model

Rmd lines 17987–17990. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17987–17990 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.14.1 What ESTAB does in the partial model

Rmd lines 17991–18014. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17991–18014 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |
| 2 | 18012 | Bounds of RAN in LS, CS and NE: -2.5 and 2.5 | V | Corrected on 2026-12-19: the citation was `ls/estab.f:345`; the statement is at `ls/estab.f:490`. |

#### 10.14.2 Heights of ESSUBH of the variants

Rmd lines 18015–18046. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18015–18046 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |
| 2 | 18033 | BC and ON: 1.0 foot for every species (`strp/essubh.f:45-120`) | P | The value is right (`HHT = 1.0` near the end of `strp/essubh.f`), but the citation range runs past the end of the file (113 lines); 120 is the statement label of the last CONTINUE, not a line number. Corrected on 2026-12-19: the citation is `strp/essubh.f:45-111`. |

#### 10.14.3 Report and metric versions

Rmd lines 18047–18052. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18047–18052 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1134-1151` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

### 10.15 Correspondence with the description of Ferguson and Carlson

Rmd lines 18053–18111. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18053–18111 | Statements of the subsection (written from the code in regeneration batch R10) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1152-1166, 1175-1176` (reconciliation; read). Not reread in this pass. |

## 11 Database Input and Output Extension

Rmd lines 18112–18115. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18114 | dbsqlite reads stand and tree data from SQLite and writes results to tables | V | `dbsqlite/`, `vdbsqlite/`. |

### 11.1 Overview and Architecture

Rmd lines 18116–18117. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18116 | Heading | D | — |

#### 11.1.1 Purpose and Benefits

Rmd lines 18118–18134. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18120–18134 | Input and output functions; benefits list | N | Descriptive (benefits are claims of use, not of code). |

#### 11.1.2 Technology Stack

Rmd lines 18135–18153. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18137–18142 | SQLite 3; `fvsqlite3.c` bridge; Fortran calls the C functions; .dll/.so | V | `dbsqlite/fvsqlite3.c`, `sqlite3.c`. |
| 3 | 18137–18142 | Reworded on 2026-12-19: `sqlite3.c` is compiled into FVS; 16 of the 47 Fortran files of `dbsqlite/` have `!DEC$ ATTRIBUTES DLLIMPORT` directives | V | Added on 2026-12-19. `bin/FVSie_sourceList.txt` and `bin/FVSbc_sourceList.txt` list `sqlite3.c`; `dbsqlite/dbscalib.f:16-20` and 15 other files. |
| 2 | 18144–18152 | Figure 11-1 | D | Interactive figure. |

#### 11.1.3 Database Structure

Rmd lines 18154–18164. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18156–18163 | Case-based organization; FVS_Cases columns CaseID, Stand_CN, StandID, MgmtID, RunTitle, KeywordFile, SamplingWt, Variant, Version, RV, Groups, RunDateTime | V | `dbsqlite/dbscase.f` (CREATE TABLE FVS_Cases: the 12 columns in this order). |

### 11.2 Implementation and Source Files

Rmd lines 18165–18166. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18165 | Heading | D | — |

#### 11.2.1 Directory Structure

Rmd lines 18167–18212. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18169 | `dbsqlite/` 47 Fortran files; `vdbsqlite/` six files (dbsstandin, dbssumry, dbsreference, dbscarbbiosumry, dbsfmpf, dbsfmpfc) | V | `ls dbsqlite/*.f` 47; `ls vdbsqlite/`. |
| 2 | 18171–18212 | Core, I/O and output files; DBSIN has 43 keywords | V | `dbsqlite/dbsin.f` (43 entries in TABLE); files exist. |

#### 11.2.2 Complete Table List

Rmd lines 18213–18281. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18215–18281 | Complete list of 45 output tables | V | 36 tables are created by literal CREATE TABLE statements and 9 through a table-name variable (FVS_TreeList, FVS_CutList, FVS_ATRTList, FVS_Summary2, FVS_InvReference and the four FVS_FIAVBC tables); together they match the 45 rows. The metric variants (BC, ON) create `_Metric` versions (`metric/dbsqlite`, `metric/vdbsqlite`), not listed. |

#### 11.2.3 C Interface Functions

Rmd lines 18282–18307. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18284–18307 | C interface functions fsql3_open, close, errmsg, exec, prepare, step, finalize, colcnt, colname, coltype, colint, coldouble, colreal, coltext, colisnull … | V | All 21 names occur in `dbsqlite/fvsqlite3.c`. |

### 11.3 Database Input Processing

Rmd lines 18308–18309. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18308 | Heading | D | — |

#### 11.3.1 Input Workflow

Rmd lines 18310–18321. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18312–18321 | Input workflow; substitution of %StandID% and other tokens | P | Earlier review (`OpenQuestions.md:1229-1230`): %FVSCase% is listed among the substitutions, but DBSPRSSQL inserts a leading blank and does not set KODE when it is the last token (statement fails), confirmed with a scratch build. |

#### 11.3.2 Input Keywords

Rmd lines 18322–18356. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18324–18356 | DSNIN, STANDSQL, TREESQL, SQLIN; %StandID% replaced by the stand identifier; one stand per query | V | Keywords in `dbsqlite/dbsin.f`; `dbsqlite/dbsprssql.f`. |

#### 11.3.3 Column Name Mapping

Rmd lines 18357–18395. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18359–18395 | Column name mapping table | V | Earlier audit (`OpenQuestions.md:1188`): names checked; three parallel names in one cell noted. |

#### 11.3.4 Column Matching, Data Types, and Keyword Order

Rmd lines 18396–18431. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18398–18431 | Column matching, data types and keyword order | V | Earlier mechanism audit (`OpenQuestions.md:1222-1230`); the Rmd follows the code where the guide differs. |

### 11.4 Database Output Processing

Rmd lines 18432–18433. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18432 | Heading | D | — |

#### 11.4.1 Output Workflow

Rmd lines 18434–18446. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18436–18446 | Output workflow | V | Descriptive; DBSOPEN, DBSCASE. Added on 2026-12-18: point 3 now says that a run without any database keyword still writes FVSOut.db with FVS_Cases and FVS_InvReference (`base/fvs.f:311` calls DBSREFERENCE for every stand; tested with FVSie and `rFVS/tests/iet01.key`). |

#### 11.4.2 Key Output Keywords

Rmd lines 18447–18517. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18449–18517 | Output keywords (37 named: SUMMARY, TREELIDB, CUTLIDB, ATRTLIDB, COMPUTDB, CALBSTDB, FUELREDB, POTFIRDB, … VBCSUMDB) | V | All 37 occur in the DBSIN keyword table. |
| 2 | 18494 | MISRPTS example lists FVS_DM_TreeList | P | The imperial `dbsqlite/dbsmis.f` creates only FVS_DM_Spp_Sum, FVS_DM_Stnd_Sum and FVS_DM_Sz_Sum; a DM tree list exists only in the metric variants, as FVS_DM_TreeList_Metric (`metric/dbsqlite/dbsmis.f:779-781`). Corrected on 2026-12-18: the example now lists the three imperial tables and FVS_DM_TreeList_Metric for BC only; ON compiles no `dbsmis.f` (`bin/FVSon_sourceList.txt`), BC compiles `metric/dbsqlite/dbsmis.f`. |

#### 11.4.3 FVS_Summary Table Structure

Rmd lines 18518–18544. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18520–18544 | FVS_Summary has 31 columns (CaseID … StkCls) with the stated types; FVS_Summary2 adds RmvCode | V | CREATE TABLE of `vdbsqlite/dbssumry.f`: 31 columns in the same order. |

#### 11.4.4 FVS_TreeList Table Structure

Rmd lines 18545–18574. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18547–18574 | FVS_TreeList 35 columns | V | Appendix C audit (`OpenQuestions.md:1193`): names and types from the CREATE TABLE statements. |

### 11.5 Case Management and Run-Time Behavior

Rmd lines 18575–18586. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18577–18586 | Case management and run-time behavior | V | Earlier mechanism audit (`OpenQuestions.md:1222-1242`). |

#### 11.5.1 Cases and the FVS_Cases Table

Rmd lines 18587–18626. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18589–18626 | Cases and FVS_Cases | V | `dbsqlite/dbscase.f`; earlier audit (the .KEY stripping concern is a code defect, recorded). |

#### 11.5.2 Event Monitor Interaction

Rmd lines 18627–18660. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18629–18660 | Event monitor interaction (DBSEXECSQL creates variables for unmatched columns; undefined tokens become NULL) | V | Earlier mechanism audit, scratch build of DBSPRSSQL. |

#### 11.5.3 Stop and Restart

Rmd lines 18661–18668. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18663–18668 | Stop and restart: DBSPPPUT/DBSPPGET | V | `pg/putstd.f:878`. |

#### 11.5.4 Releasing the Databases from an Interactive Session

Rmd lines 18669–18693. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18671–18693 | Releasing the databases from an interactive session | V | Earlier audit (`OpenQuestions.md:1222`). |

#### 11.5.5 Upgrading Existing Databases

Rmd lines 18694–18701. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18696–18701 | Upgrading existing databases (SCuFt, Compute variables, LocationCode) | V | Earlier audit: upgrades exist only for these columns. |

#### 11.5.6 The FVS_Error Table

Rmd lines 18702–18705. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18704 | FVS_Error table | V | `dbsqlite/dbserror.f`. |

#### 11.5.7 Relationships among Tables

Rmd lines 18706–18729. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18708–18729 | Relationships among tables (CaseID) | V | All tables carry CaseID (Appendix C audit). |

### 11.6 Practical Applications

Rmd lines 18730–18731. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18730 | Heading | D | — |

#### 11.6.1 Landscape-Scale Analysis

Rmd lines 18732–18776. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.2 Treatment Optimization

Rmd lines 18777–18822. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.3 GIS Integration Example

Rmd lines 18823–18849. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.4 Climate Change Scenario Analysis

Rmd lines 18850–18883. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

### 11.7 Technical Details and Troubleshooting

Rmd lines 18884–18885. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18884 | Heading | D | — |

#### 11.7.1 Transaction Management

Rmd lines 18886–18895. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18888–18895 | Transactions with Begin; and Commit; | V | `dbsqlite/dbs_fiavbc_trls.f` and other output files. |

#### 11.7.2 UUID Generation

Rmd lines 18896–18904. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18898–18904 | CaseID from uuidgen.f, 36 characters; "guarantees uniqueness" | P | `dbsqlite/uuidgen.f` makes a version 4 UUID from pseudo-random numbers, so a repeat is improbable, not impossible (`OpenQuestions.md:1237`). Corrected on 2026-12-18: the bullet now says that the version 4 UUID makes a repeat improbable but does not guarantee uniqueness. |

#### 11.7.3 Metric Units Support

Rmd lines 18905–18908. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18907 | In metric variants the table names end in _Metric and column names change | V | BC and ON compile `metric/dbsqlite` and `metric/vdbsqlite`, which create FVS_Summary_Metric, FVS_TreeList_Metric, FVS_CutList_Metric, FVS_Stats_Species_Metric, FVS_Regen_*_Metric, FVS_DM_*_Metric, … The note of `OpenQuestions.md:1189` that the code has no `_Metric` names is wrong (it searched only the imperial directories). Added on 2026-12-18: the sentence now names BC and ON as the metric variants. |

#### 11.7.4 Platform-Specific Considerations

Rmd lines 18909–18934. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18911–18934 | Platform-specific considerations | N | Not tested. |

#### 11.7.5 Common SQL Errors

Rmd lines 18935–18956. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18937–18956 | Common SQL errors | N | Descriptive. |

#### 11.7.6 Performance Optimization

Rmd lines 18957–18984. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18959–18984 | Performance optimization | N | Descriptive. |

### 11.8 References and Integration

Rmd lines 18985–18999. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18987–18999 | References | N | External. |

## 12 Fire and Fuels Extension

Rmd lines 19000–19003. Status: *done*. The FFE chapter was written from the code in batches F1–F10 of the earlier review (`OpenQuestions.md:1252-1362`); 566 `ffe-*` facts and the other FFE facts hold.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19002 | Pointer paragraph | D | — |
| 2 | 19000–21303 | Citations of the chapter | P | `ver/cites.py`: 677 citations; 120 use a short name with several candidates (fmcons.f, fmdout.f, fmfout.f …); one wrong path, `fire/base/gradd.f:122` (12.10.3). |

### 12.1 Overview

Rmd lines 19004–19062. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19006 | Compiled in all 25 variants (`fire/base/fmmain.f` in every source list) | V | 25 source lists. |
| 2 | 19008–19011 | `fire/base/` 42 files; `fire/vbase/` 14; FOFEM 51 files in every variant; CFIM 12 files only in BC and ON; ak takes `fire/ie/fmcons.f`, `fmmois.f`, `fire/pn/fmsfall.f` | V | `ls` counts; `bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt` (CFIM); `bin/FVSak_sourceList.txt`. |
| 3 | 19013 | Canadian metric and `canada/fire/` files | V | Batch F1 (source lists). |
| 4 | 19015 | LFMON false in FMINIT, true in FMIN; FMMAIN, FMSDIT, FMKILL return when false; FMATV | V | `fire/base/fminit.f:125`, `fire/base/fmin.f:137`, `fire/base/fmmain.f:52`. |
| 5 | 19016–19062 | Routine table | V | Batch F1/F10 (all routines named; facts). |

### 12.2 Calls in the projection

Rmd lines 19063–19104. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19065–19104 | Calls of the base model into the extension; CUTS uses FMATV for YARDLOSS | V | Batch F1; `vbase/cuts.f:367`. |

### 12.3 Sequence of the extension in a cycle

Rmd lines 19105–19124. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19107 | Order: FMSDIT (GRINCR), CUTS with FMSALV, FMSCUT, FMTREM, FMPRUN, growth and mortality, FMMAIN, FMKILL(1), pests, FMKILL(2) | V | `base/grincr.f:227`; `base/gradd.f:118-135`. |
| 2 | 19109–19124 | FMSDIT and FMMAIN steps; FMKILL(1) | V | Batch F1 (`fire/base/fmmain.f`, `fmsdit.f`, `fmkill.f`); not reread in this pass. |

### 12.4 Initialization and inputs

Rmd lines 19125–19128. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19125–19128 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1274-1285` (read; facts). Not reread in this pass. |

#### 12.4.1 Defaults of FMINIT

Rmd lines 19129–19148. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19129–19148 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1274-1285` (read; facts). Not reread in this pass. |

#### 12.4.2 Defaults of the variant, FMVINIT

Rmd lines 19149–19213. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19149–19213 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1274-1285` (read; facts). Not reread in this pass. |

#### 12.4.3 Keywords of the extension, FMIN

Rmd lines 19214–19312. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19214–19312 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1274-1285` (read; facts). Not reread in this pass. |

#### 12.4.4 Stored variables

Rmd lines 19313–19413. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19313–19413 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1274-1285` (read; facts). Not reread in this pass. |

### 12.5 Live fuels

Rmd lines 19414–19417. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19414–19417 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.1 Crown component weights

Rmd lines 19418–19423. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19418–19423 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

##### 12.5.1.1 Western equations, FMCROWW

Rmd lines 19424–19486. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19424–19486 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

##### 12.5.1.2 Eastern equations, FMCROWE

Rmd lines 19487–19561. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19487–19561 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.2 Canopy fuel profile, canopy base height and canopy bulk density

Rmd lines 19562–19620. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19562–19620 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.3 Crown lifting, litterfall and branch breakage

Rmd lines 19621–19678. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19621–19678 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1286-1293` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

### 12.6 Dead fuels

Rmd lines 19679–19682. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19679–19682 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1294-1300` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.1 Initial live and dead fuels, FMCBA

Rmd lines 19683–19744. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19683–19744 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1294-1300` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.2 Decay, duff and the change from hard to soft, FMCWD

Rmd lines 19745–19805. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19745–19805 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1294-1300` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.3 Moving fuel between classes, FUELMOVE and the activity fuels

Rmd lines 19806–19841. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19806–19841 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1294-1300` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

### 12.7 Snags

Rmd lines 19842–19845. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19842–19845 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1301-1308` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.1 The snag list and new snags, FMSSEE and FMSADD

Rmd lines 19846–19891. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19846–19891 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1301-1308` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.2 Annual change of the snags, FMSNAG

Rmd lines 19892–20002. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19892–20002 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1301-1308` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.3 Debris from falling and breaking snags, CWD1 and CWD2

Rmd lines 20003–20035. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20003–20035 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1301-1308` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.4 Crowns of snags, FMSCRO

Rmd lines 20036–20059. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20036–20059 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1301-1308` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

### 12.8 Treatments and the harvest interface

Rmd lines 20060–20063. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20060–20063 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1309-1317` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.1 Salvage of snags, FMSALV

Rmd lines 20064–20103. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20064–20103 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1309-1317` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.2 Cut trees, removed crowns and pruning, FMSCUT, FMTREM and FMPRUN

Rmd lines 20104–20148. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20104–20148 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1309-1317` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.3 Pile and jackpot burns and the treatment of the fuels, FMTRET and FMUSRFM

Rmd lines 20149–20176. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20149–20176 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1309-1317` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.4 Tree records of the extension, FMTRIP, FMCMPR and FMTDEL

Rmd lines 20177–20184. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20177–20184 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1309-1317` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

### 12.9 Fire behavior

Rmd lines 20185–20188. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20185–20188 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.1 Sequence of the calculation

Rmd lines 20189–20205. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20189–20205 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.2 Keywords of the fire

Rmd lines 20206–20236. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20206–20236 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.3 Wind and moisture

Rmd lines 20237–20283. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20237–20283 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |
| 2 | 20253–20283 | Six FMMOIS versions and their variants (ie 12, ws 4, ut 3, ls 2, sn 2, ne 1); the four presets of `fire/ie/fmmois.f` (4/4/5/10/15/70/70; 8/8/10/15/50/110/110; 12/12/14/25/125/150/150; 16/16/18/50/200/150/150 percent) | V | Checked in this pass: source-list counts (`fire/ie/fmmois.f` also in HI); `fire/ie/fmmois.f:55-93`. |

#### 12.9.4 Selection of the fuel model

Rmd lines 20284–20470. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20284–20470 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.5 Surface fire, FMFINT

Rmd lines 20471–20660. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20471–20660 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.6 Crown fire, FMCFIR

Rmd lines 20661–20756. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20661–20756 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.7 Flame length and scorch height

Rmd lines 20757–20795. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20757–20795 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |
| 2 | 20761–20795 | Scorch height {12.9.7.1} (κ1/(κ2 − T)·I^(7/6)/(I + FWIND³)^(1/2), I = BYRAM/60); crown-fire intensity and flame {12.9.7.2} (heat of the canopy fuel and the surface and crown flame relations) | V | Checked in this pass: `fire/vbase/fmburn.f:470-472`, `540-542`. (The bounds MAXINT and MININT at `554-555` use another constant than FLT; recorded in OpenQuestions.md section 10.) |

#### 12.9.8 Potential fire, FMPOFL

Rmd lines 20796–20821. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20796–20821 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.9 Crown fire model of the Canadian variants

Rmd lines 20822–20858. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20822–20858 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1318-1331` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

### 12.10 Fire effects

Rmd lines 20859–20862. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20859–20862 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.1 Mortality of the trees and burning of the crowns, FMEFF

Rmd lines 20863–20989. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20863–20989 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.2 Bark thickness, FMBRKT

Rmd lines 20990–21006. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20990–21006 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |
| 2 | 20992–20998 | FMBRKT: own file per variant, 24 named in the source lists; BT = DBH·B1(ISP) in 19 variants and B1(EQNUM(ISP)) in cs, ls, ne, on and sn | V | Checked in this pass: 24 distinct `fmbrkt.f` files plus `hi/fmbrkt.f` (HI, excluded by decision); EQNUM appears only in the cs, ls, ne, sn and `canada/fire/on` files; `fire/ie/fmbrkt.f:45`, `fire/sn/fmbrkt.f:118`. |

#### 12.10.3 Reconciliation with the base model, FMKILL

Rmd lines 21007–21017. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21007–21017 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |
| 2 | 21009 | FMKILL called twice by GRADD (`fire/base/gradd.f:122`, `135`); ICALL 1: FIRKIL ≤ PROB, ESTUMP, WK2 ≥ FIRKIL, ICR = −FMICR when FMICR < abs(ICR) | P | Checked in this pass: `fire/base/fmkill.f:75`, `79-80`, `86`, `92-94` match, and the calls are at lines 122 and 135, but of `base/gradd.f`; there is no `fire/base/gradd.f` (citation path error). Corrected on 2026-12-19: the citation is `base/gradd.f`. |
| 3 | 21014 | A negative ICR present at FMMAIN (API `cratio` written at stop points 1 to 4, or another extension) becomes FMICR 1 and ICR -1, a crown ratio of 1 percent; stop points 5 and 6 come after FMKILL and give the same result with FFE on and off; `cratio` at 5 and 6 returns the live flags, and writing back absolute values removes them | V | Added on 2026-12-19. `fire/base/fmmain.f:111`, `fire/base/fmkill.f:92-95`, `ne/crown.f:171-172`; order `base/grincr.f:227`, `252`, `264`, `349`, `361`, `base/gradd.f:118`, `122`, `170`, `210`, `250`. Tested 2026-12-18 in a scratch build of FVSne through the API (27 trees: -30 at stop point 1 gave 1 percent with FFE on and 30 with FFE off; at stop points 5 and 6 the same with FFE on and off; 110 records after a simulated fire: absolute values written at stop point 5 changed 26 records). Stop points 2 to 4 and the extension route were not tested. |

#### 12.10.4 Fuel consumption, smoke and mineral soil, FMCONS

Rmd lines 21018–21107. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21018–21107 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.5 Soil heating, FMSOILHEAT and FOFEM

Rmd lines 21108–21122. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21108–21122 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1332-1341` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

### 12.11 Carbon

Rmd lines 21123–21126. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21123–21126 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.11.1 Biomass of the trees, FMCBIO

Rmd lines 21127–21146. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21127–21146 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |
| 2 | 21129–21146 | FMCBIO {12.11.1.1}: ABIO from b0 + b1 ln Dcm (group IGRP); RBIO and MBIO ratios (group JGRP); MBIO only at DBH ≥ DBHMIN; 2.5 cm rule; kg to tons; callers FMCRBOUT, FMSCUT, FMSADD | V | Checked in this pass: `fire/base/fmcbio.f:72-101`; callers by grep. |

#### 12.11.2 Pools and the stand carbon report, FMDOUT and FMCRBOUT

Rmd lines 21147–21186. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21147–21186 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.11.3 Carbon of the harvested products, FMCHRVOUT

Rmd lines 21187–21206. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21187–21206 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

### 12.12 Reports and Event Monitor variables

Rmd lines 21207–21208. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21207–21208 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.12.1 Reports

Rmd lines 21209–21247. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21209–21247 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.12.2 Event Monitor variables and functions

Rmd lines 21248–21303. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21248–21303 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1342-1349` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

## 13 Economics Extension

Rmd lines 21304–21307. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21306 | Pointer paragraph | D | — |
| 2 | 21304–21803 | Citations of the chapter | V | `ver/cites.py`: 168 citations, all resolve. |

### 13.1 Overview

Rmd lines 21308–21339. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21310 | Files in the source lists of 23 variants (22 named); BC and ON link `base/execon.f` | V | `econ/eccalc.f` is in 23 source lists (the 22 named and HI, whose name was removed by decision; the count keeps it); `bin/FVSbc_sourceList.txt:173`, `bin/FVSon_sourceList.txt:191`. |
| 2 | 21312–21336 | File table; ECNCOM and ECNCOMSAVES; option routines | V | Files exist (`econ/*.f`, `pg/ecnput.f`, `pg/ecnget.f`, `base/execon.f`). |
| 3 | 21338 | CHEAPO sets LECON; ECVOLS, ECREMS, ECOUT, ECEND, ECLBL in `base/ecvols.f` | V | `vbase/disply.f:400`, `416`; see 5.1.1. |

### 13.2 Calls in the projection

Rmd lines 21340–21372. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21342–21370 | Call sites: ECINIT `vbase/initre.f:195`; ECIN `4161`; ECSETP `base/fvs.f:148`; ECSTATUS `base/grincr.f:273`, `370`; getIsPretendActive `vbase/cuts.f:381`; ECHARV `vbase/cuts.f:1673`; ECCALC `base/gradd.f:239`; ECNPUT/ECNGET `pg/putstd.f:873`, `pg/getstd.f` | V | Each line holds the stated call (checked in this pass). |
| 2 | 21371 | Order in a cycle; ECVOL tests isEconToBe | V | Call order above; `econ/ecvol.f:40` (not reread). |

### 13.3 Keywords and stored inputs

Rmd lines 21373–21404. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21373–21404 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.3.1 Units of measure and rate changes

Rmd lines 21405–21433. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21405–21433 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21410–21417 | Units of measure: codes 1–7 (TPA, BF_1000, FT3_100, BF_1000_LOG, FT3_100_LOG, PER_ACRE, TPA_1000) and their echo labels | V | Checked in this pass: `common/ECNCOM.F77:12-20`. |

### 13.4 Start of the analysis and the pretend mode

Rmd lines 21434–21457. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21434–21457 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.5 Harvest accumulation

Rmd lines 21458–21517. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21458–21517 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.6 Costs and revenues

Rmd lines 21518–21519. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21518–21519 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.6.1 Appreciation of an amount

Rmd lines 21520–21539. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21520–21539 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21538 | Time of an annual cost or revenue: j runs from beginTime to endTime, counted from the start of the analysis, so the years before the cycle are counted twice after the first cycle; test 334 against 205 dollars | V | Added on 2026-12-19. `econ/eccalc.f:88`, `101-102`, `382`, `392`. Tested in a scratch build of FVSie (IE, 6 cycles of 10 years, ANNUCST 10 dollars, 5 percent for 100 years): cumulative undiscounted cost 126, 460, 1345, so 334 and 885 in cycles 2 and 3, the sums for the times 20 to 29 and 40 to 49. |

#### 13.6.2 Thinning costs and harvest revenue

Rmd lines 21540–21588. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21540–21588 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21587 | HRVVRCST durations go to fixHrvDur(fixHrvCnt); PCTVRCST alone has no effect and with HRVVRCST of the same index uses its amount; the variable cost is not appreciated and replaces the durations of the last HRVFXCST (0 without rate changes); index 0 without HRVFXCST | V | Added on 2026-12-19. `econ/ecin.f:156-221`, `452-473`, `econ/eccalc.f:227-247`, `1037-1039`. Tested in a scratch build of FVSie (IE, thinning in 2000 removing 386 trees per acre): PCTFXCST 100 alone and with PCTVRCST 50 per tree gave 100; with HRVVRCST 2 per tree added, 872; HRVFXCST 100 with 10 percent for 20 years and HRVVRCST 2 per tree without rate changes gave 872 (fixed cost not appreciated), with the same rate change on HRVVRCST 1057 (fixed cost 285, variable cost 772 not appreciated); the echo of HRVVRCST shows the durations as 0. The index-0 case ran without an error. |

#### 13.6.3 Annual, special and establishment items

Rmd lines 21589–21596. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21589–21596 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.7 Economic measures

Rmd lines 21597–21598. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21597–21598 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.1 Present value and net present value

Rmd lines 21599–21629. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21599–21629 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.2 Forest value, benefit cost ratio and realizable rate of return

Rmd lines 21630–21683. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21630–21683 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.3 Internal rate of return

Rmd lines 21684–21697. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21684–21697 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.4 Soil expectation value

Rmd lines 21698–21750. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21698–21750 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.8 Event Monitor variables and output

Rmd lines 21751–21752. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21751–21752 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.8.1 Event Monitor variables

Rmd lines 21753–21786. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21753–21786 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21755–21786 | Event Monitor variables and their indices (DISCCOST 30 … SEV 39, DISCRATE 46 … ECBDFT 50) | V | Checked in this pass: `econ/eccalc.f:42-49` (all 15 indices match; RPRODVAL's parameter is named EC_RPRODVAL). |

#### 13.8.2 Tables

Rmd lines 21787–21792. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21787–21792 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.9 Interaction with the rest of FVS

Rmd lines 21793–21803. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21793–21803 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1445-1456`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

## 14 Cover Extension

Rmd lines 21804–21807. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21806 | Pointer paragraph | D | — |
| 2 | 21804–22905 | Citations of the chapter | V | `ver/cites.py`: 156 citations, all resolve. |

### 14.1 Overview

Rmd lines 21808–21841. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21810 | Compiled in 19 variants (18 named); cs, ls, ne, sn and the metric variants use the stub | V | `covr/cvcnop.f` is in 19 source lists (the 18 named and HI, kept in the count by decision). |
| 2 | 21812–21839 | File table | V | Files exist in `covr/`, `vcovr/`, `pg/`. |

### 14.2 Calls in the projection

Rmd lines 21842–21851. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21844 | CVGO true with LCOV or the activity 900 | V | `covr/cvgo.f` (not reread). |
| 2 | 21846 | Initial inventory: FVS calls CVBROW then CVCNOP; CVCNOP returns when LCOV false | V | `base/fvs.f:295`, `301`; `covr/cvcnop.f:32`. |
| 3 | 21847 | After a thinning: CVBROW and CVCNOP with LTHIN true | V | `base/grincr.f:336`, `339`. |
| 4 | 21848 | End of cycle: CVBROW after UPDATE and DENSE, CVCNOP after CROWN and CWIDTH | V | `base/gradd.f:180`, `192`, `200`, `250`, `254`, `261`. |
| 5 | 21850 | CVCNOP calls CVCW, CVSHAP, CVCBMS, CVSUM, CVCLAS | V | `covr/cvcnop.f:40-67` (not reread). |

### 14.3 Crown width and crown area

Rmd lines 21852–21853. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21852–21853 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.3.1 Crown width

Rmd lines 21854–21857. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21854–21857 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.3.2 Crown area of the stand

Rmd lines 21858–21875. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21858–21875 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.4 Foliage biomass

Rmd lines 21876–21881. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21876–21881 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.4.1 Variables of the equations

Rmd lines 21882–21908. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21882–21908 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.4.2 Trees of 3.5 inches and larger

Rmd lines 21909–21925. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21909–21925 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21911–21925 | Foliage biomass of trees ≥ 3.5 in, COVOPT 2 {14.4.2.1}: coefficients c_1 to c_6; no bias correction | V | Checked in this pass: `vcovr/cvcbms.f:342-346`. |

#### 14.4.3 Trees smaller than 3.5 inches

Rmd lines 21926–21942. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21926–21942 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21928–21942 | Trees < 3.5 in, COVOPT 2 {14.4.3.1}: k_1·exp(b1 + b2 ln CL + c_7 ln TPA + c_8 ln H) | V | Checked in this pass: `vcovr/cvcbms.f:348-350`. |

#### 14.4.4 Equations with the tree age (COVOPT of 1)

Rmd lines 21943–21964. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21943–21964 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21945–21964 | COVOPT 1 {14.4.4.1}: k_2·exp(… d_1 ln D … d_2 ln AGE + d_3 ln TPA …) and k_3·exp(b3 + d_4 ln AGE + b4 ln CL + d_5 ln TPA); AGE = ITRE + IY(ICYC+1) − IY(1) | V | Checked in this pass: `vcovr/cvcbms.f:320-340`. The TPA coefficient here differs from that of COVOPT 2 in the fifth decimal, as in the source. |

### 14.5 Crown shape

Rmd lines 21965–21987. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21965–21987 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.6 Crown profile, volume and foliage by height class

Rmd lines 21988–21991. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21988–21991 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.1 Crown dimensions and slabs

Rmd lines 21992–22024. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21992–22024 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.2 The five solids

Rmd lines 22025–22098. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22025–22098 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.3 Values by height class

Rmd lines 22099–22121. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22099–22121 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.4 Canopy closure

Rmd lines 22122–22141. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22122–22141 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.7 Canopy cover statistics display

Rmd lines 22142–22145. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22142–22145 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.8 Shrub models

Rmd lines 22146–22198. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22146–22198 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.1 Site codes

Rmd lines 22199–22252. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22199–22252 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.2 Time since disturbance

Rmd lines 22253–22288. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22253–22288 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 22259–22260 | RESETAGE with SHRUBS stops the run at `cvbrow.f:516` in a build with the makefile; a thinning of all trees uses the stale CRAREA and does not reset SAGE; OCVCUR(7) of 0 gives 0/0 and stops the run at `cvbrow.f:532` | V | Added on 2026-12-19. `vcovr/cvbrow.f:500-537`, `covr/cvcw.f:64-72`, `bin/makefile:61`. Tested in a scratch build of FVSie with the makefile flags: SHRUBS 20 with RESETAGE 2000 (ages 5 and 40) stopped with SIGFPE at `cvbrow.f:516` (return code 136, twice); THINDBH of all trees in 2000 left SAGE at 50 in 2020, THINBTA to 20 reset it (50 in 2050); a seedling stand with 0 total cubic volume thinned in 1990 stopped with SIGFPE at `cvbrow.f:532`. |

#### 14.8.3 Total shrub cover

Rmd lines 22289–22320. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22289–22320 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.4 Probability of occurrence of the species

Rmd lines 22321–22349. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22321–22349 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.5 Height of the species

Rmd lines 22350–22417. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22350–22417 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.6 Cover of the species

Rmd lines 22418–22515. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22418–22515 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.7 Totals

Rmd lines 22516–22553. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22516–22553 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.8 Dormant biomass and twigs

Rmd lines 22554–22583. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22554–22583 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.9 Constants of the site

Rmd lines 22584–22708. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22584–22708 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.9 Calibration of the shrub predictions

Rmd lines 22709–22712. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22709–22712 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.1 Calibration by layer

Rmd lines 22713–22772. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22713–22772 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.2 Calibration by species

Rmd lines 22773–22810. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22773–22810 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.3 Application of the factors

Rmd lines 22811–22828. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22811–22828 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.10 Successional stage

Rmd lines 22829–22830. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22829–22830 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.10.1 Shrub-dominated stages

Rmd lines 22831–22857. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22831–22857 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.10.2 Tree-dominated stages

Rmd lines 22858–22896. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22858–22896 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.11 Shrub displays

Rmd lines 22897–22905. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22897–22905 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1459-1486`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

## 15 Literature Cited

Rmd lines 22906–22945. Status: *done*. Cross-check of author names cited in the text (lines 1–24128) against the 18 entries of the list.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22908–22945 | Literature Cited covers the works cited in the text | P | Present: Crookston (1990), Crookston and Stage (1991), Crookston and others (2003), Curtis (1982), Dixon (2002), Ferguson and Crookston (1984, 1991), Marquis and Ernst (1992), Moeur (1981, 1985), Reineke (1933), Wykoff and others (1982), Zeide (1983). Cited in the text but not in the list: Westfall and others (2023) (NSVB, 4.7; added to the list as 2024 on 2026-12-17), Lu et al. (2017) and Shaw (2000) and Stage (1968) and Krajicek et al. (1961) (4.10), Schreuder and Hafley (4.2.1.1.2.7, no year), Hann and Scrivani (1987) and Hann and Hanus (2002) (chapter 9, cited from source comments), Monserud (1981, given inline in 4.5.1). |
| 2 | 22912 | Database Extension guide entry: the citation printed in the guide (eight authors, revised April 2024, 64 p.) | V | Corrected on 2026-12-19. https://fs.usda.gov/fmsc/ftp/fvs/docs/gtr/DBSUserGuide.pdf, read through a web fetch. |
| 3 | 22928 | McGaughey 2002 URL | V | Corrected on 2026-12-19. The URL serves the SVS 3.30 manual of McGaughey (Pacific Northwest Research Station), read through a web fetch. |
| 4 | 22934 | Rebain 2010 entry: revised July 10, 2026, 413 p. | V | Corrected on 2026-12-19 from the citation block of the document at the URL, read through a web fetch. |

## Appendix A: Organization of the FVS Source Code

Rmd lines 22946–22963. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22948–22955 | METRIC and FIRE/CFIM omitted because they "are not used in any production variants" | P | BC and ON, built by `make Canada` (`bin/makefile` CANprgs), compile 59 files of `metric/` (BC) and link the 12 files of `fire/cfim/` (`bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt`); the statement holds only if BC and ON are not counted as production variants. |
| 2 | 22958–22962 | COMMON at two levels; BIN contents; the makefile passes git version, organization, branch, hash and date (-DFVS_GIT_VERSION …); FVSvar_buildDir | V | `bin/makefile:69-105`. |
| 3 | 22950–22952 | METRIC and FIRE/CFIM are compiled in BC and ON | V | Corrected on 2026-12-19 (the text said that no production variant uses them). `bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt` (59 and 53 metric files; 12 cfim files each). |

### Directories containing files that are used in all executables

Rmd lines 22964–23002. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22964–23002 | Directories used in all executables | V | All listed directories exist (case-insensitive match). |
| 2 | 22990 | FIAVBC used in all variants except BC and ON | V | Corrected on 2026-12-19. Source lists of `bin`. |

### Directories containing variant-specific files

Rmd lines 23003–23141. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23003–23141 | Variant directories | V | All listed directories exist. `hi/` is not listed (removed by decision) and `githooks/`, `working/` and `FvsProcessingDocumentation/` are top-level directories that the appendix does not list. |
| 2 | 23079–23123 | VVOLUME all except BC; CANADA/FIRE/BC in BC and ON; NEWMIST BC only | V | Corrected on 2026-12-19. Source lists of `bin`. |

### Directories for extensions

Rmd lines 23142–23268. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23142–23268 | Extension directories | V | All listed directories exist (124 `FVS/…` entries in the three tables, none missing). |
| 2 | 23229–23256 | FIRE/PN, FIRE/SN, FIRE/UT variants; VCOVR 18 variants; VDBSQLITE all except BC and ON; DFB, DFTM, LPMPB, WPBR, WSBWE, WWPB in no source list | V | Corrected on 2026-12-19. Source lists of `bin`. |

## Appendix B: Stand Visualization (SV)

Rmd lines 23269–23272. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23271 | SV component writes files for SVS (McGaughey 2002) | V | `base/svout.f`; reference N. |

### FVS and SV representations of a stand

Rmd lines 23273–23282. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23275–23282 | SVNTR: object trees = integer part of PROB plus one when a uniform draw (SVRANN) is below the fraction | V | `base/svntr.f` (for PROB ≤ 1 the integer part is 0 and the draw uses PROB itself). |

### SV Object Types

Rmd lines 23283–23294. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23285–23294 | Object trees, snags, SVSNAGE with FMSFALL, CWD objects from the FFE pools, FMSVOUT from FMEFF | V | `base/svsnage.f`, `base/svcwd.f`; earlier Appendix B review (`OpenQuestions.md:1616-1624`). |

### Programming and Data

Rmd lines 23295–23366. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23297 | Common blocks SVDEAD, SVDATA, SVRCOM | V | `common/SVDEAD.F77`, `SVDATA.F77`, `SVRCOM.F77`. |
| 2 | 23299 | 32 SV source files in base and vbase | V | `ls base/sv*.f vbase/sv*.f` = 32. |
| 3 | 23301–23366 | Table B-1: SVINIT, SVKEY (INITRE); SVSTART, SVOUT (FVS); SVOUT (GRINCR); SVCUTS (CUTS); SVTDEL (TREDEL); SVCMP1–3 (COMPRS); SVTRIP (TRIPLE); SVMORT, SVESTB (GRADD) | V | `CALL` statements in those files; SVCMP1–3 are also called by TREDEL and SVOUT also by CUTS, SVCUTS and SVSTART (not in the table). |

## Appendix C: Database Output Table Reference

Rmd lines 23367–24434. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23367–24434 | Column names and types of the 45 tables are those of the CREATE TABLE statements | V | Script comparison of the 45 tribbles with the CREATE TABLE statements of \`dbsqlite/\` and \`vdbsqlite/\` (9 tables through a table-name variable): 872 columns, 0 differences in name, order or type. Descriptions come from the Crookston guide (not checkable against code). Corrected on 2026-12-18 (descriptions, not columns): the Year of FVS_Regen_Sprouts and FVS_Regen_Tally is the last year of the cycle plus 1 and that of FVS_Regen_Ingrow the last year of the cycle (`dbsqlite/dbssprt.f:98`, `dbstally.f:130`, `dbsingrow.f:88`); TallyNumber is NTALLY and can exceed 2 (`estb/esnutr.f:298-306`); TpaSmall and PctOfTotalSmall use REGNBK (0.499 in CR, 1.000 in AK, 2.999 elsewhere). Added on 2026-12-18: the 26 blank descriptions were filled: TreeVal, MortTPA, FIA_AbvGrdCarb and Carbon_Released_From_Fire with the guide wording of TreeValue, MortPA, FIA_AbvGrdCrb and Carbon_Released_From_Fire; TreeAge from `dbsqlite/dbstrls.f:205-211`; the FVS_PotFire_Cond columns from `vdbsqlite/dbsfmpfc.f` and `fire/vbase/fmpofl.f:279-297` (units from the echo formats of `fire/base/fmin.f`); the species columns of FVS_RD_Det with the wording of the other tables. |

### Base FVS System Tables

Rmd lines 24435–24435. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24435–24435 | Heading | D | — |

#### FVS_Cases

Rmd lines 24436–24442. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24436–24442 | Columns, types, source file, keyword and control variable of FVS_Cases | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Summary

Rmd lines 24443–24449. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24443–24449 | Columns, types, source file, keyword and control variable of FVS_Summary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Summary2

Rmd lines 24450–24456. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24450–24456 | Columns, types, source file, keyword and control variable of FVS_Summary2 | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Compute

Rmd lines 24457–24463. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24457–24463 | Columns, types, source file, keyword and control variable of FVS_Compute | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_TreeList

Rmd lines 24464–24470. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24464–24470 | Columns, types, source file, keyword and control variable of FVS_TreeList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_CutList

Rmd lines 24471–24477. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24471–24477 | Columns, types, source file, keyword and control variable of FVS_CutList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_ATRTList

Rmd lines 24478–24484. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24478–24484 | Columns, types, source file, keyword and control variable of FVS_ATRTList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_CalibStats

Rmd lines 24485–24491. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24485–24491 | Columns, types, source file, keyword and control variable of FVS_CalibStats | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_StrClass

Rmd lines 24492–24498. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24492–24498 | Columns, types, source file, keyword and control variable of FVS_StrClass | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Stats_Species

Rmd lines 24499–24505. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24499–24505 | Columns, types, source file, keyword and control variable of FVS_Stats_Species | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Stats_Stand

Rmd lines 24506–24512. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24506–24512 | Columns, types, source file, keyword and control variable of FVS_Stats_Stand | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_InvReference

Rmd lines 24513–24519. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24513–24519 | Columns, types, source file, keyword and control variable of FVS_InvReference | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Error

Rmd lines 24520–24527. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24520–24527 | Columns, types, source file, keyword and control variable of FVS_Error | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Climate Extension Table

Rmd lines 24528–24528. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24528–24528 | Heading | D | — |

#### FVS_Climate

Rmd lines 24529–24536. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24529–24536 | Columns, types, source file, keyword and control variable of FVS_Climate | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Fire and Fuels Extension Tables

Rmd lines 24537–24537. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24537–24537 | Heading | D | — |

#### FVS_Fuels

Rmd lines 24538–24544. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24538–24544 | Columns, types, source file, keyword and control variable of FVS_Fuels | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_PotFire

Rmd lines 24545–24551. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24545–24551 | Columns, types, source file, keyword and control variable of FVS_PotFire | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_PotFire_East

Rmd lines 24552–24558. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24552–24558 | Columns, types, source file, keyword and control variable of FVS_PotFire_East | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_PotFire_Cond

Rmd lines 24559–24565. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24559–24565 | Columns, types, source file, keyword and control variable of FVS_PotFire_Cond | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Consumption

Rmd lines 24566–24572. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24566–24572 | Columns, types, source file, keyword and control variable of FVS_Consumption | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_BurnReport

Rmd lines 24573–24579. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24573–24579 | Columns, types, source file, keyword and control variable of FVS_BurnReport | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Mortality

Rmd lines 24580–24586. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24580–24586 | Columns, types, source file, keyword and control variable of FVS_Mortality | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_SnagSum

Rmd lines 24587–24593. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24587–24593 | Columns, types, source file, keyword and control variable of FVS_SnagSum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_SnagDet

Rmd lines 24594–24600. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24594–24600 | Columns, types, source file, keyword and control variable of FVS_SnagDet | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Carbon

Rmd lines 24601–24607. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24601–24607 | Columns, types, source file, keyword and control variable of FVS_Carbon | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Hrv_Carbon

Rmd lines 24608–24614. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24608–24614 | Columns, types, source file, keyword and control variable of FVS_Hrv_Carbon | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Down_Wood_Vol

Rmd lines 24615–24621. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24615–24621 | Columns, types, source file, keyword and control variable of FVS_Down_Wood_Vol | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Down_Wood_Cov

Rmd lines 24622–24628. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24622–24628 | Columns, types, source file, keyword and control variable of FVS_Down_Wood_Cov | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_CanProfile

Rmd lines 24629–24636. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24629–24636 | Columns, types, source file, keyword and control variable of FVS_CanProfile | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Economics Extension Tables

Rmd lines 24637–24637. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24637–24637 | Heading | D | — |

#### FVS_EconSummary

Rmd lines 24638–24644. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24638–24644 | Columns, types, source file, keyword and control variable of FVS_EconSummary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_EconHarvestValue

Rmd lines 24645–24652. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24645–24652 | Columns, types, source file, keyword and control variable of FVS_EconHarvestValue | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Dwarf Mistletoe Tables

Rmd lines 24653–24653. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24653–24653 | Heading | D | — |

#### FVS_DM_Spp_Sum

Rmd lines 24654–24660. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24654–24660 | Columns, types, source file, keyword and control variable of FVS_DM_Spp_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_DM_Stnd_Sum

Rmd lines 24661–24667. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24661–24667 | Columns, types, source file, keyword and control variable of FVS_DM_Stnd_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_DM_Sz_Sum

Rmd lines 24668–24675. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24668–24675 | Columns, types, source file, keyword and control variable of FVS_DM_Sz_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Root Disease Tables

Rmd lines 24676–24676. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24676–24676 | Heading | D | — |

#### FVS_RD_Sum

Rmd lines 24677–24683. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24677–24683 | Columns, types, source file, keyword and control variable of FVS_RD_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_RD_Det

Rmd lines 24684–24690. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24684–24690 | Columns, types, source file, keyword and control variable of FVS_RD_Det | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_RD_Beetle

Rmd lines 24691–24698. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24691–24698 | Columns, types, source file, keyword and control variable of FVS_RD_Beetle | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### Regeneration Establishment Tables

Rmd lines 24699–24699. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24699–24699 | Heading | D | — |

#### FVS_Regen_Sprouts

Rmd lines 24700–24706. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24700–24706 | Columns, types, source file, keyword and control variable of FVS_Regen_Sprouts | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Regen_SitePrep

Rmd lines 24707–24713. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24707–24713 | Columns, types, source file, keyword and control variable of FVS_Regen_SitePrep | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Regen_HabType

Rmd lines 24714–24720. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24714–24720 | Columns, types, source file, keyword and control variable of FVS_Regen_HabType | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Regen_Tally

Rmd lines 24721–24727. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24721–24727 | Columns, types, source file, keyword and control variable of FVS_Regen_Tally | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_Regen_Ingrow

Rmd lines 24728–24735. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24728–24735 | Columns, types, source file, keyword and control variable of FVS_Regen_Ingrow | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

### FIA Volume and Biomass Tables

Rmd lines 24736–24736. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24736–24736 | Heading | D | — |

#### FVS_FIAVBC_Summary

Rmd lines 24737–24743. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24737–24743 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_Summary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_FIAVBC_TreeList

Rmd lines 24744–24750. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24744–24750 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_TreeList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_FIAVBC_CutList

Rmd lines 24751–24757. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24751–24757 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_CutList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

#### FVS_FIAVBC_ATRTList

Rmd lines 24758–24765. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24758–24765 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_ATRTList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1193\`). |

## Appendix D: Keywords

Rmd lines 24766–24811. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24766–24811 | Keyword record layout and the six groups of the guide; keywords outside the groups | N | From the keyword reference guide (external). |
| 2 | 24766–24811 | Every keyword of the appendix exists in a keyword table of the source | V | Script over the 358 keyword names of the appendix: all occur as keyword strings in the source except ORGVOL and POINTGRP (both flagged in their rows as guide names not in the source; PTGROUP is TABLE(142) of \`base/keywds.f\`) and XSALVAGE (the disabled \`xSALVAGE\` of TABLE(30)). |
| 3 | 24766–24811 | IF: expression length and default wait from the source (MXEXPR 2000; IWAIT 1) | V | \`common/OPCOM.F77:11\`; \`base/evif.f:57-58\`. |

### Program Control

Rmd lines 24812–24839. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24812–24839 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |
| 2 | 24827 | RESETAGE row: the age is set to field 2 in the year or cycle of field 1 (cycle 1 by default); a blank field 2 gives 0 | V | Corrected on 2026-12-19 (the row said that the age is set to zero). `vbase/initre.f:3289-3314`, `base/keyrdr.f:161-162`, `base/resage.f:31-38`; the user's decision of 2026-12-19: follow the code and note the default. |

### Stand and Tree Information

Rmd lines 24840–24867. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24840–24867 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Growth and Mortality Modifiers

Rmd lines 24868–24911. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24868–24911 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |
| 2 | 24882 | MORTMSB variants: those whose morts.f calls MSBMRT | V | Corrected on 2026-12-19 (the guide list). `bm`, `ca`, `cr`, `ec`, `em`, `nc`, `oc`, `sn`, `so`, `tt`, `ut`, `ws` and `vls` (CS, LS, NE) morts.f and `canada/on/morts.f` call MSBMRT; `ak/morts.f` does not. |
| 3 | 24897 | PRMFROST field 2 required; LPERM set for 0 or 1 only; echo OFF for other values | V | Added on 2026-12-19. `vbase/initre.f:6348-6359`, `base/grincr.f:209-213`. |

### Thinning Keywords

Rmd lines 24912–24949. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24912–24949 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |
| 2 | 24934 | POINTGRP is the guide's name of PTGROUP; no POINTGRP in the table | V | Corrected on 2026-12-19. `base/keywds.f:56`, `base/fndkey.f:33-38`. |
| 3 | 24944 | SPGROUP stores up to 90 species codes; the code beyond 90 replaces the last one | V | Corrected on 2026-12-19 (the guide gave 50). `vbase/initre.f:4817`, `common/CONTRL.F77:27`. |

### Volume Controls

Rmd lines 24950–24972. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24950–24972 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |
| 2 | 24967 | BFVOLUME sets the board foot limits, form class and method; the sawlog cubic limits are VOLUME fields 8 to 10 | V | Corrected on 2026-12-19. `base/volkey.f:76-104`, `124-147`. |

### Input/Output Control Keywords

Rmd lines 24973–25062. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24973–25062 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Event monitor keywords

Rmd lines 25063–25083. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25063–25083 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Forest health

Rmd lines 25084–25089. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25084–25089 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Forest health keywords of the guide

Rmd lines 25090–25109. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25090–25109 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Dwarf Mistletoe Extension keywords

Rmd lines 25110–25131. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25110–25131 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Western Root Disease Extension keywords

Rmd lines 25132–25185. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25132–25185 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Forest health entries of the source keyword table

Rmd lines 25186–25200. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25186–25200 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Extension keyword tables in no source list

Rmd lines 25201–25228. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25201–25228 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Economics

Rmd lines 25229–25258. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25229–25258 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Cover

Rmd lines 25259–25290. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25259–25290 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |
| 2 | 25272 | SHRUBS row: a RESETAGE request with the option stopped IE runs with a floating-point exception | V | Added on 2026-12-19. Same tests as 14.8.2 row 2. |
| 3 | 25270 | COVER variants: the 18 variants whose source lists have `covr/` (HI not referenced) | V | Corrected on 2026-12-19 (the guide list, with NI). `bin/FVS*_sourceList.txt`. |

### Regeneration Establishment

Rmd lines 25291–25330. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25291–25330 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). Added on 2026-12-18: MINPLOTS now says that a value below 20 gives 20 (`estb/esin.f:587-588`). |

### Fire and Fuels Extension

Rmd lines 25331–25401. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25331–25401 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Climate Extension

Rmd lines 25402–25421. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25402–25421 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### ORGANON

Rmd lines 25422–25440. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25422–25440 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

### Other

Rmd lines 25441–25446. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25441–25446 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

#### Keywords of the source table and of the guide that do not match

Rmd lines 25447–25469. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25447–25469 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1503-1564, 1493-1516\`). |

