# Verification of ModelStructure_FVS.Rmd against the codebase

This file tracks the verification of each factual statement of `FvsProcessingDocumentation/ModelStructure_FVS.Rmd` against the source code of this repository. The sections follow the headings of the document, with the rendered section number and the lines of the Rmd that the section covers (line numbers of the Rmd after the corrections made for sections 2 and 3 of OpenQuestions.md; the statements in the rows were checked at commit `4ee54d7` plus the description fixes of lines 339, 341 and 1272, and some have since been corrected). The document is not changed by this work; discrepancies are recorded here.

## Method and legend

Each statement is checked by reading the cited or relevant source files (and, where noted, by running code). Results:

- **V**: verified; the code agrees with the statement.
- **X**: contradicted; the code disagrees with the statement (an error in the document).
- **P**: partly correct, imprecise or incomplete; the note says what differs.
- **N**: not checkable against the codebase (history, people, external documents, opinion).
- **D**: a statement about the document itself (cross-reference, structure), checked within the document.

On 2026-12-18 the fitted coefficient values were removed from the Rmd (the user's decision of 2026-12-17, `OpenQuestions.md` section 1). Rows that quote such values record the check of the text as it was; the text now gives a symbol and the file and lines of the value.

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
- 3.7.1 Final initialization subroutines, row 7 (Rmd 4154): FVS calls NATCRZ to write the cycle 0 information for the National Cruise Program
- 3.7.1 Final initialization subroutines, row 9 (Rmd 4158): The maximum number of tree records is 3000 "(2000 in the ORGANON-FVS variants)"; MAXTP1 is 3001 "(2001 in ORGANON-FVS variants)"
- Event Monitor and Harvest, row 2 (Rmd 4292–4375): ONTREM(): OUTCOM, REAL(MAXTRE), "trees removed by thinning (TPA)"
- Growth and Mortality, row 4 (Rmd 4384–4462): OMORT(): REAL(MAXTRE), "mortality trees per acre by tree"
- Regeneration Establishment, row 2 (Rmd 4605–4658): MAXTRE: "3000 in all variants"
- 4.2.1.2.2 Growth estimation and calibration, row 5 (Rmd 8362): "Diameter growth is estimated and then scaled to a 10-year basis for rescaling in subroutine UPDATE"
- 4.2.1.2.3.14 The SMHGDG equations of OP, PN and WC, row 4 (Rmd 8874): "AVHT … (5/FINT)·AVH + ((FINT − 5)/FINT)·ATAVH, where ATAVH is the average height at the end of the cycle"
- 4.3.2 Mortality auxiliary subroutines, row 2 (Rmd 10829–10829): MULTS is used by MORTS to retrieve MORTMULT multipliers
- 7.1 Event monitor logic and structure, row 4 (Rmd 13235–13267): Table 7-1: codes 109 (BTOPHT), 1001 ("constant number 1 … stored in the first location of array PARMS"), 6 (GT), 0
- 7.1 Event monitor logic and structure, row 7 (Rmd 13271–13309): Table 7-2: 1002 (10, "second location of PARMS"), 107 (BBA), 205 (ABA), 1001 (1, first location), 10904, 0

All of these except the two rows of section 7.1 have been corrected in `ModelStructure_FVS.Rmd` since the check.

---

### Front matter (title, citation, abstract)

Rmd lines 1–43. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2–6 | Title, authors (Dixon and Crookston), "Revised: October 5, 2018" | D | The date in the YAML (October 5, 2018) does not match the citation at line 39 ("2016 … Revised: June 29, 2016"). |
| 2 | 39 | Citation: internal report, FMSC Fort Collins, 128 p. | N | Publication facts; the page count is that of the original report, not of this document. |
| 3 | 41 | The document covers the base model, including the regeneration establishment and event monitor extensions | P | The document now also has full chapters on ORGANON, the Database, Fire and Fuels, Economics and Cover extensions. In the code, the event monitor is part of the base model (`base/evmon.f`, `base/algevl.f` and others in every source list), not a separate extension directory. |
| 4 | 41 | The document discusses common programming tasks of maintenance and enhancement | D | Sections such as "Steps in adding a new event monitor variable to FVS" exist. |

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
| 1 | 655 | Heading | D | — |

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
| 3 | 999 | EXTREE is the only EX-named base routine that is not a container of external references | V | Among `base/ex*.f`, only `base/extree.f` (example trees) is not a stub. |
| 4 | 1001 | The default maximum number of tree records is 3000 | P | MAXTRE is 3000 in 22 of the 25 PRGPRM files; it is 4000 in BC and 6000 in ON (and in HI). |
| 5 | 1001 | MAXTRE should not be below about 1000 and should be a multiple of 3 for record tripling | P | Advice (N). The BC value, 4000, is not a multiple of 3. |

#### 2.1.5 Accessing Tree Records

Rmd lines 1003–1079. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 1005 | The tree list holds up to 3000 records by default | P | See 2.1.4 row 4 (BC 4000, ON 6000). |
| 2 | 1007 | ITRN, in /CONTRL/, is the number of tree records; records are indexed 1 to ITRN | V | `common/CONTRL.F77:187`. |
| 3 | 1011–1026 | QMD loop example | D | Illustrative code; not from a source file. |
| 4 | 1028 | Three arrays of /ARRAYS/ (IND, IND1, IND2) support looping by size and species | V | All three are in /ARRAYS/ (`common/ARRAYS.F77:9`). |
| 5 | 1030 | IND is sorted by descending diameter | V | `common/ARRAYS.F77:135-136`. |
| 6 | 1032 | IND1 is divided into one sector per species; ISCT(i,1) and ISCT(i,2) point to the first and last record of species i, and are 0 when there are none | V | `base/setup.f:33-54`; ISCT is zeroed by LNKINT and SPESRT (`base/lnkint.f:23-24`, `base/spesrt.f:30-31`). |
| 7 | 1034–1077 | Species loop example from DGF | V | Matches `ie/dgf.f:443-520` (CONSPP, the tree loop through IND1, the ln(DDS) equation and the bound −9.21); the document copy omits some intermediate statements. |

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
| 9 | 1624–1758 | Table 3-1, base and FFE units: ISTDAT 2, JOLIST 3, JOSUM 4, JOSCRN 6, JOTREE 8, JOSUME 13, IREAD 15, JOSTND 16, JCOUT 30, JSNOUT 35, JLOUT(1–3) 36–38, JSVOUT 90, JSVPIC 91, JOSCRT 93, JSTASH 71, JDSTASH 72, JOREGT 17, FNO 101, JCVNOH 24 | V | DATA statements and assignments (`ie/blkdat.f`, `fire/base/fmin.f`, `fire/base/fminit.f`, `base/svkey.f`, `base/svinit.f`, `base/genrpt.f:26`, `base/cmdline.f`, `estb/esblkd.f`, `estb/esaddt.f`, `covr/cvinit.f`). |
| 10 | 1624–1758 | Table 3-1, root disease units: IRUNIT 18, IOUNIT 22, IRGEN(2) 24, IMCOUT 26, IBBOUT 27 | V | `rd/rdblk1.f`, `rd/rdinit.f:182` (ITEMP3), `rd/rdin.f`, `rd/rdinca.f`. |
| 11 | 1624–1758 | Table 3-1, insect and blister rust units: JOMPB 7, JODFTM 10, JODFEC 11, JODFB 19, JODFBX 21, JBMCYC 25, JOWSBW 26, JBMTRE 27, JBMBKP 28, JBMLPY 29, JOMPBX 29, JBMVOL 30, JOWE 40, JOBWP1–8 41–48, ICIN 55, IDTOUT 56, IDCOUT 57 | P | The values match the sources (`lpmpb/mpblkd*.f`, `dftm/tminit*.f`, `dfb/dfbint.f`, `dfb/dfbin.f`, `wwpb/bminit.f`, `wwpb/bmppin.f`, `wsbwe/bweint.f`, `wpbr/brblkdso.f:87`), but none of the directories lpmpb, dftm, dfb, wsbwe, wpbr and wwpb is in any current source list; every variant links the EX stubs. |
| 12 | 1624–1758 | JOMPDK unit 9, MPB plot scratch file | X | No variable JOMPDK exists in the code. |
| 13 | 1624–1758 | JOCALB unit 13 | P | GRINIT sets 0; the CALBSTAT keyword sets JOSUME (13) or field 1 (`vbase/initre.f:2963-2964`). |
| 14 | 1624–1758 | KOLIST unit 27 in /FVSSTDCM/; KOLIST unit 30 local in NATCRZ (CRUZFILE) | P | Unit 27: `ie/blkdat.f:243`. Unit 30 is set in `vbase/natcrz.f:57`, `95` (file `.ncp`), but no source list compiles `vbase/natcrz.f`; BC and ON compile `canada/bc/natcrz.f`, which has no KOLIST, and NATCRZ is called only from `canada/on/cuts.f`, which no source list compiles (ON compiles `vbase/cuts.f`). The unit is therefore not used by any build. |
| 15 | 1624–1758 | JONEWF unit 92, local in GENRPT | X | No variable JONEWF exists, and GENRPT opens only unit JOSCRT. |
| 16 | 1624–1758 | JOSCRT local in GENRPT | P | In COMMON /GENRCM/ declared in GENRPT (`base/genrpt.f:15`). |
| 17 | 1624–1758 | BGC extension units 60–78 | N | The BGC extension's source is not in this repository (only the stub `base/exbgc.f`). |
| 18 | 1759–1795 | Table 3-2: default suffixes .key, .out, .tre, .trl, .sum, .chp | V | See rows 5 and 6 of section 3.1. |
| 19 | 1797 | Database connections are made when DATABASE – END is processed | V | DBSIN is called from the keyword processing (Database Extension). |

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
| 16 | 1922–1924 | SDEFLN processes BFFDLN and MCFDLN; SDEFET schedules MCDEFECT and BFDEFECT | V | The four INITRE sections call SDEFLN or SDEFET. |
| 17 | 1926 | SPDECD decodes a species number, alpha code, group name, or 0 for all | V | Used by DEFECT, SPCODES, CWEQN and the species keywords. |
| 18 | 1928 | SVKEY processes the SVS keyword | V | The SVS section of INITRE calls SVKEY. |
| 19 | 1930–1932 | TRNASP multiplies the aspect by 0.0174533; TRNSLO divides the slope by 100 | V | `base/trnasp.f`, `base/trnslo.f` (TRNSLO also sets a negative slope to 0, as the STDINFO table says). |
| 20 | 1934–1936 | LOCATE stores TLAT, TLONG, ISTATE, ICNTY; FORTYP's California test; EVTSTV sets LAT, LONG, STATE, COUNTY when ICYC ≤ 1; NE and CS FORKOD set TLAT and TLONG by forest | V | `vbase/initre.f:4040-4048`, `vbase/fortyp.f:1117-1129`, `vbase/evtstv.f:299-308`, `ne/forkod.f:185-208`, `cs/forkod.f:171-186`. |
| 21 | 1938 | MODTYPE: field 1 to IMODTY in CR only; field 2 unused; field 3 forest type, above 999 constant (LFLAGV); FORTYP checks it | V | `vbase/initre.f:3745-3791`, `cr/ccfcal.f:136-142`, `vbase/setcubicdflts.f:143`, `vbase/fortyp.f:139-172`, `190`. |
| 22 | 1940 | STDIDENT and MGMTID: NPLT 26 characters, ITITLE, MGMID (A4, default NONE); written by GHEADS, OPLIST and DBSCASE | V | `vbase/initre.f:977-1007`, `2792-2801`; `ne/grinit.f:208`, `221`; `vbase/gheads.f:39-40`, `82`; `base/oplist.f:121`; `dbsqlite/dbscase.f:256-273`. |
| 23 | 1942–1966 | STDINFO fields 1–9, their variables and the cited lines | V | `vbase/initre.f:884-975` and the cited lines. |
| 24 | 1970–1996 | Defaults of IFOR, ELEV and SLOPE for the 24 variants | V | All 72 values match the IFOR, ELEV and SLOPE assignments of each variant's `grinit.f`. |
| 25 | 1998–2015 | SITECODE processing (single species, group, all species, Dunning codes); SITSET of NE; STNDSI | V | `vbase/initre.f:3317-3410`, `ne/sitset.f:184-203`, `base/grincr.f:191-196`. |
| 26 | 2017–2047 | DESIGN: equation {3.3.2.1}, defaults BAF 40 (62.5 in AK), FPA 300, BRK 5.0, IPTINV and NONSTK −9999, SAMWT, GROSPC | V | `base/notre.f:43-69`; the BAF, FPA, BRK and GROSPC defaults of all 24 `grinit.f` files; `vbase/initre.f:324-381`, `797-828`. |
| 27 | 2049–2072 | GROWTH fields IDG, FINT, IHTG, FINTH, FINTM; IFINT and IFINTH are set by GRINIT and DBSSTANDIN, not by the keyword | V | `vbase/initre.f:851-882`, `common/CONTRL.F77:134-141`, and the cited NE lines. |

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
| 4 | 2104 | AGPLABEL and SPLABEL relate activity groups to stand policies; THEN and ALSOTRY groups are alternatives | V | LBAGLR and LBSPLR; ENTRY EVALSO in `base/evtact.f:43`. |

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
| 3 | 2175–2179 | INTREE is called by INITRE at TREEDATA, or at PROCESS when no tree data was read; PROCESS is required | V | `vbase/initre.f:263-276`, `664`. |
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
| 2 | 2333 | Sample: HT > 4.5, NORMHT not negative, DBH at least the minimum (3.0 by default) | V | `ie/cratet.f:333`; the same test in all 24 CRATET versions. |
| 3 | 2335–2355 | Table of minimum diameters of 5.0 inches (AK, OP, WC, PN all species; BM, EC, SO, WS, CI, TT, UT for the species listed) | V | All 11 rows match: `ak/cratet.f:307`, `op/cratet.f:606`, `wc/cratet.f:289` (PN uses it), `bm/cratet.f:315-316` (species 13, 14, 16, 18 = PY, YC, CW, OH), `ec/cratet.f:340` (BKPT, 19 species), `so/cratet.f:299` (13 species), `ws/cratet.f:344` (SIZE, 12 species), `ci/cratet.f:381` (MC), `tt/cratet.f:360` (BI, MC), `ut/cratet.f:367` (MC, BI); species numbers mapped to the JSP codes of each `blkdat.f`. |
| 4 | 2359–2365 | Calibration only when K1 ≥ 3 and LHTDRG; AA from equation {3.6.2.3.2}; AA < 0 discarded; IABFLG = 0 otherwise; no upper limit | V | `ie/cratet.f:334-337` (sum of ln(H − 4.5) − B2/(D + 1)), `359-366`. |
| 5 | 2389 | REGENT inverts the equation for small trees, at the start and the end of the cycle | V | Checked in the small-tree diameter work (section 4.2.1.2.3). |
| 6 | 2399 | REGENT refers to AA in AK, BM, CA, CI, CR, CS, EC, EM, IE, LS, NC, NE, OC, ON, OP, SN, SO, TT, UT, WC, WS (and PN through WC) | V | A search of the 23 REGENT versions: AA appears in all of these; not in KT and BC. |
| 7 | 2400–2405 | KT does not use AA or IABFLG; BC uses HHT1 and HHT2; HTDBH replaces the inversion when not calibrated; BM, EC, TT, UT special rules | V | `kt/regent.f` (no AA, no IABFLG); `canada/bc/regent.f` (HHT1, 6 references, no AA); CALL HTDBH in the REGENT of the variants with HTDBH. |
| 8 | 2407–2463 | Default LHTDRG table (on: BC, CI, CR, EM, IE, KT, TT, UT, WS; off: the others) and its exceptions | V | All 24 rows match the GRINIT code: `bm/grinit.f:151-154` (WJ, WB, LM, AS on), `ci/grinit.f:130` (MC off), `tt/grinit.f:145-146` (BI, MC off), `ut/grinit.f:125-126` (MC, BI off), `ws/grinit.f:178-183` (13 species off: LP, WB, PM, KP, FP, CP, LM, GP, WE, WJ, UJ, CJ, MC). |

###### 3.6.2.3.2 Dubbing missing heights

Rmd lines 2464–2520. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2466 | DBH ≤ 0.1 gives 1.01 feet; otherwise equation {3.6.2.3.1} with AA or HT1; below 4.5 set to 4.5 | V | `ie/cratet.f:383-390`. |
| 2 | 2468 | Broken or dead top: NORMHT dubbed; ITRUNC 80 percent of the measured or dubbed height when 0; height raised to ITRUNC | V | `ie/cratet.f:396-413`. (When the height is missing and ITRUNC is given, the height is set to ITRUNC, line 410; the document does not mention this case.) |
| 3 | 2470–2491 | HTDBH forms by variant; OP uses PN's HTDBH, OC uses CA's | V | `htdbh.f` in bm, ec, nc, pn, so, wc, sn, ca, ws, cs, ls, ne, canada/on; `bin/FVSop_sourceList.txt` lists `pn/htdbh.f`, `bin/FVSoc_sourceList.txt` lists `ca/htdbh.f`. |
| 4 | 2493–2507 | Equation {3.6.2.3.4} (Curtis-Arney) and the linear interpolation to 4.51 feet at 0.3 inch below 3.0 inches | V | `pn/htdbh.f:231-236`. |
| 5 | 2509 | PN: DF on forests 2, 4 and 6 joins at 5.0 inches; SS on forests 1 and 3 with DBH ≥ 100 gets 0.25 DBH + 248 | V | `pn/htdbh.f:228-234`, `254-257` (species 6 = SS, 16 = DF). |

###### 3.6.2.3.3 Variant differences in height calibration and dubbing

Rmd lines 2521–2553. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2524 | AK uses the Chapman-Richards equation (HTT11–13) and multiplies by 0.45 for AD, WI, OH and 0.65 for SU | V | `ak/cratet.f:388-396`. |
| 2 | 2544 | CI (MC), TT (BI, MC), UT (MC, BI): 0.0994 + 4.9767 DBH below 5.0 inches when calibrated | V | `ci/cratet.f:467`, `559`; `tt/cratet.f:446`, `544`; `ut/cratet.f:453`, `549`. |
| 3 | 2532–2550 | KT, BC, ON, CR, BM/EC/OP/PN/SO/WC/WS and WS rules | V | Consistent with the CRATET sources (KT square-root regression, BC LMHTDUB, ON HTONT, CR model type 3); not every coefficient was re-read. |

###### 3.6.2.3.4 ORGANON height calibration (OC and OP)

Rmd lines 2554–2654. Status: *done*. The 21 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2556 | CRATET calls PREPARE once; skipped when LORGPREP, no records, not LORGANON, or no major species; PREPARE calls HDCALIB, CRCALIB, DGCALIB | V | `oc/cratet.f:146`, `206-219`; `op/cratet.f:139`, `195-208`; `organon/prepare.f:119-141`. |
| 2 | 2558–2571 | Valid species, NSPN, IB and model types of OC and OP | V | `oc/cratet.f:166-205`, `op/cratet.f:155-194` (cited in the caption); species lists not re-mapped one by one. |
| 3 | 2573–2587 | Model types 1 SWO, 2 NWO, 3 SMC, 4 RAP | V | Sources of the caption. |
| 4 | 2589–2613 | Ratio estimator {3.6.2.3.6} computed with ≥ 2 measured heights; CALTST t test with TVAL (63.657 at 1 df, 2.750 at 30, interpolation to 2.576 above 1000); β limited to 0.5–2.0 | V | `organon/start2.f:162-167`, `1037-1085` (the TVAL table and the interpolation bands 30–40, 40–60, 60–120, 120–1000 match exactly). |
| 5 | 2625–2629 | Missing heights dubbed with equation {3.6.2.3.8}, minimum 4.6 feet; CRATET loads them back and counts KNTOHT; the FVS calibration then runs on all records | V | `organon/start2.f:225-226`; `oc/cratet.f:350-360`, `210-213`. |
| 6 | 2640 | CALIB(1) blends ACALIB toward 1 with 0.5^(0.5 CYCLG), CYCLG = ICYC − 1, when CALH | V | `organon/execute2.f:232-240`; `oc/dgdriv.f:180`, `op/dgdriv.f:175`; used in `organon/htgrowth.f`, `organon/diamcal.f:256-257`. |
| 7 | 2653 | Height calibration on by default (INDS(1) = 1), changed by ORGANON keyword field 4; user values read in ORG_INTREE; values outside 0.5–2.0 flagged (SERROR(20)) | V | `oc/grinit.f:356`, `op/grinit.f:354`, `vorganon/orin.f:186-196`, `vorganon/org_intree.f:141-148`, `oc/cratet.f:394-400`, `organon/execute2.f:591-596`. |

###### 3.6.2.3.5 ORGANON predicted height (PTRHT)

Rmd lines 2655–2848. Status: *done*. The 39 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2657 | Species groups from the FIA code of ORGSPC, by SPGROUP_EDIT and SPGROUP_RUN | V | `oc/orgspc.f:55-65`, `op/orgspc.f:47-55`, `organon/prepare.f:309`, `organon/execute2.f:917-961`. |
| 2 | 2702–2708 | Species group form {3.6.2.3.10} with HDPAR; A_HD_SWO for all trees, HD_SWO for undamaged trees; INGRO_FILL uses HD_SWO but is never called | V | `organon/start2.f:236-237`, `259-276`; `organon/htgrowth.f:752`, `773-790`; no CALL INGRO_FILL in any source. |
| 3 | 2721 | Stand form {3.6.2.3.11} with HD40PAR (SWO: DF, true fir, PP; NWO/SMC: DF, WH) | V | `organon/start2.f:931-934`, `955-958`, `980-983`. |
| 4 | 2736 | The stand form is used only in even-aged stands (INDS(4) = 1) for a species with ≥ 80 percent of the basal area; INDS(4) default 1, ORGINFO field 2, set to 0 by SITSET when IAGE is 0 | V | `organon/start2.f:84-150`, `189-220`; `oc/grinit.f:359`, `op/grinit.f:357`; `vorganon/orin.f:163-170`; `oc/sitset.f:317-321`, `op/sitset.f:315-319`. |
| 5 | 2759 | D40 from DFORTY: 0.1-inch classes of the major groups, from the largest down to 40 trees per acre, the crossing class prorated, 0 when none | V | `organon/start2.f:833-877`. For model type 4 (RAP), DFORTY uses only group 1 (IIB = 1, line 848), which the text does not mention. |
| 6 | 2772 | SPMIX proportions for FIA codes 202, 15 and 17, 122, 263, 351 | V | `organon/start2.f:879-918`. |
| 7 | 2785–2847 | Breast-height age, SI defaults from SITEAR, SI conversions (1.062934, 0.940792), and the site curves HS_H40, B_H40, F_H40 | V | `oc/cratet.f:257-264`, `op/cratet.f:246-253`, `oc/sitset.f:324-325`, `op/sitset.f:322-323`, `organon/prepare.f:356-368`, `organon/start2.f:606-831`. |

##### 3.6.2.4 Add dead trees to the snag list

Rmd lines 2849–2852. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2851 | CRATET calls FMSSEE, a subroutine with the FFE or an entry of EXFIRE without it | V | `ie/cratet.f:487`; `fire/base/fmssee.f`; `base/exfire.f:96`. |

##### 3.6.2.5 Dub missing crown ratios

Rmd lines 2853–2905. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2855–2904 | CRATET dubs missing crown ratios of live and dead records; variable table | V | The variables are those of the CROWN, DUBSCR and CRNMULT code checked in 3.6.2.5.6–3.6.2.5.9. |

###### 3.6.2.5.1 ORGANON crown ratio dubbing and calibration (OC and OP)

Rmd lines 2906–3063. Status: *done*. The 41 citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 2908–2912 | CR1 from ICR; MISSCR when CR ≤ 0, TERROR(i,4) when CR > 1; HCB equations A_HCB_SWO, HCB_NWO, HCB_SMC with HCBPAR; MCW; CCFL, SSUM, OLDGROWTH | V | `oc/cratet.f:235`, `organon/prepare.f:262-267`, `organon/start2.f:353-373`, `426-523`, `organon/crngrow.f:155-614`, `organon/diamcal.f:486-611`. |
| 2 | 2945 | CCFL(500) for trees of 50 inches or less (0.1-inch classes) and CCFLL(51) above 50 inches (1-inch classes), the same for BAL and BALL; GET_CCFL and GET_BAL lookups (0 above 100 inches) | V | `organon/diamcal.f:540-557`, `organon/statsorg.f:47-65`, `organon/start2.f:1021-1035`, `organon/crngrow.f:1334-1348`, `organon/diamcal.f:618-632`. |
| 3 | 3013–3030 | CR calibration CALIB(2) by CALTST; dubbed CR = PCR × CALIB(2), limited to 0.05–1.0 | V | `organon/start2.f:337-387`, `447-449`. |
| 4 | 3047–3062 | ICR loaded back from CR1; CROWN skips them; CALIB(2) blended over the cycles when INDS(2) = 1 (default on, ORGANON keyword field 5) | V | `oc/cratet.f:359`, `oc/crown.f:228`, `organon/execute2.f:94-96`, `241-246`, `oc/grinit.f:357`, `vorganon/orin.f:206-209`, `organon/crngrow.f:69-110`. |

###### 3.6.2.5.2 ORGANON PREPARE: EDIT checks (OC and OP)

Rmd lines 3064–3188. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3072–3109 | SERROR(1)–SERROR(13) and TERROR(i,1)–TERROR(i,5) conditions | V | `organon/prepare.f:199-232`, `254-270`, `310-355` (each condition matches; any SERROR stops PREPARE, lines 233–238). |
| 2 | 3111–3129 | Site index conversions: SWO 1.062934 / 0.940792; NWO and SMC 0.480 + 1.110 SI_2 and −0.432 + 0.899 SI_1; RAP 4.776377 SI_1^0.763530587 | V | `organon/prepare.f:356-375`. |
| 3 | 3131–3159 | SWARNING(1)–SWARNING(8) limits (SI ranges 40–150, 50–140, 90–142, 20–90, 70–160; BHAGE; 50 records; old-growth ages) | V | `organon/prepare.f:378-460`. |
| 4 | 3066–3070 | EDIT is called first; PREPARE returns IERROR = 1 on error; CRATET's TMPCAL/ACALIB handling | V | `organon/prepare.f:67-75`, `172-175`, `484-487`; `oc/cratet.f:129-134`, `393-401`; `op/cratet.f:122-127`, `380-388`. |

###### 3.6.2.5.3 ORGANON diameter growth calibration (OC and OP)

Rmd lines 3189–3312. Status: *done*. The citations were read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3191–3201 | DGCALIB runs when radial growths are present (RADGRO = DG/2); backdating with DIB/DOB, RATIO by group (AVRAT when 5 or fewer), PHTS, crown ratio, MORTAL, SSUM | V | `organon/prepare.f:133-141`, `484-487`; `oc/cratet.f:237`; `organon/diamcal.f:57-181`, `235-306`, `308-464`. |
| 2 | 3287 | Calibration ratio tested with CALTST; groups with fewer than 2 radial growths skipped | V | `organon/diamcal.f:166-181`, `178`; `organon/start2.f:1037-1054`. |
| 3 | 3300 | CALIB(3) blended over cycles when INDS(3) = 1 (default on, keyword field 6); applied in DIAMGRO_RUN | V | `organon/execute2.f:98-100`, `247-252`; `oc/grinit.f:358`; `vorganon/orin.f:218-223`; `organon/diagro.f:82`. |

###### 3.6.2.5.4 ORGANON diameter growth equation (OC and OP)

Rmd lines 3313–3442. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3315–3317 | DIAMGRO_RUN calls DG_SWO, DG_NWO_RUN or DG_SMC; the site index used (SI_2 for western hemlock in NWO and SMC) | V | `organon/diagro.f:24-85`, `42-50`, `61-70`; `organon/grow.f:93-109`, `161-165`; `organon/execute2.f:322-323`. |
| 2 | 3319–3442 | Equation and its coefficients | V | Coefficients checked with the coefficient arrays of 3.6.2.5.5 (DG_SWO, DG_NWO_RUN, DG_SMC, including ADJ and the crown ratio adjustment CRADJ, `organon/diagro.f:213-214`). |

###### 3.6.2.5.5 ORGANON coefficient arrays (OC and OP)

Rmd lines 3443–3523. Status: *done*. Checked by a script (scratchpad `ver/orgcoef.py`) that reads the 34 coefficient tables of the section and searches the DATA statements of `organon/`, `vorganon/`, `oc/` and `op/` for each array's values, in the column order in which Fortran stores them. On 2026-12-18 the coefficient values of the 34 tables were removed from the Rmd (the user's decision of 2026-12-17, `OpenQuestions.md` section 1); the text now names each array and the file of its DATA statement. The rows below record the check of the tables as they were.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3443–3523 | 76 coefficient arrays of the 34 tables (HDPAR, HD40PAR, crown, growth, mortality, RAP, volume and taper arrays) | V | 73 arrays match a DATA statement exactly in column order (e.g. A_HD_SWO and HD40 in `organon/start2.f`, HG, HD in `organon/htgrowth.f`, crown arrays in `organon/crngrow.f`, PM in `organon/mortality.f`, volume and taper in `organon/voleqns.f`, DIB/DOB in `organon/diamcal.f`, DGRES/HGRES in `organon/tripleorg.f`). |
| 2 | 3443–3523 | The ADJ column of the DG_SWO, DG_NWO_RUN and DG_SMC table | V | ADJ is not a DATA array but an IF block in each subroutine; all 40 values match (`organon/diagro.f:218-233` for SWO, `343-354` for NWO, `462-473` for SMC; 0.8 for the groups not named). The B and K columns of the three arrays match the DATA statements of `organon/diagro.f`. |

###### 3.6.2.5.6 Missing crown ratios and subroutine CROWN

Rmd lines 3524–3531. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3526 | INTREE: crown class 1–9 becomes 10 × code − 5; above 99 becomes 99; 0 or negative is missing | V | `base/intree.f:298-303`. |
| 2 | 3528 | CRATET sets MISSCR and calls CROWN only then | V | `ie/cratet.f:511-527`. |
| 3 | 3530 | CROWN dubs when LSTART and skips ICR > 0; GRADD calls it each cycle for the change | V | `oc/crown.f:228`; `base/gradd.f`. |

###### 3.6.2.5.7 Crown ratio models

Rmd lines 3532–3575. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3536–3563 | Table of the live-tree model and the use of DUBSCR by variant | V | CALL DUBSCR is absent from the CROWN of CR, CS, LS, NE and ON; SN calls it once (dead trees, `sn/crown.f:385`); the other CROWN versions call it twice, with a 1.0-inch threshold (3.0 inches in KT; mixed 1.0 and 3.0 in EM, IE and BC). |

###### 3.6.2.5.7.1 TWIGS model (CS, LS, NE and ON)

Rmd lines 3576–3591. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3578–3590 | Equation {3.6.2.5.1}; BCR4 negative in LS, NE and ON, positive in CS with the exponent −BCR4·DBH | V | `ls/crown.f:179`, `ne/crown.f`, `canada/on/crown.f:180` (`EXP(BCR4*D)`); `cs/crown.f:186-187` (`EXP(-1.*BCR4*D)`, BCR4 DATA positive). |

###### 3.6.2.5.7.2 Weibull model

Rmd lines 3592–3669. Status: *done*. Checked in the WC CROWN (also used by PN and OP).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3594–3612 | RELSDI = SDIAC/SDIDEF (1.0 when SDIDEF ≤ 0), limited to 1.5; ACR = C0 + C1·100·RELSDI; A, B, C from WEIBA, WEIBB0/1, WEIBC0/1; C ≥ 2.0; minimum B | V | `wc/crown.f:207-217` (minimum B 3.0 in WC). |
| 2 | 3598–3614 | X = ISORT/ITRN × SCALE, random rank for a zero diameter, limited to 0.05–0.95; SCALE limited to 0.30–1.0 | V | `wc/crown.f:294-307` (`SCALE = 1 − 0.00167(RELDEN − 100)`). |
| 3 | 3616–3669 | Variant table of SCALE and minimum B; SN and WS details | V | Not re-read for every variant; WC matches. |

###### 3.6.2.5.7.3 Crown length equations

Rmd lines 3670–3711. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3672–3710 | CR (GEMCR) and some species of CI, EM, IE, TT and UT use crown length equations, CL limited to 1.0 … HF | V | CR calls GEMCR (`cr/crown.f:165`); the per-species table was not re-read coefficient by coefficient. |

###### 3.6.2.5.7.4 Subroutine DUBSCR

Rmd lines 3712–3733. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3714 | OC uses the DUBSCR of CA; OP and PN use that of WC; result limited to 0.05–0.95 | V | Source lists; bounds in each `dubscr.f`. |
| 2 | 3726 | The error is always added in AK, BM, CA, EC, NC, OC, OP, PN, SO, WC and WS; only when DGSD ≥ 1.0 in CI, EM, IE, KT, TT, UT and BC; not implemented in SN | V | `IF (DGSD.GE.1.0) FCR=BACHLO(…)` in `ci/dubscr.f:152`, `em/dubscr.f:141`, `ie/dubscr.f:103`, `kt/dubscr.f:57`, `tt/dubscr.f:150`, `ut/dubscr.f:161`, `canada/bc/dubscr.f:67`; no DGSD test in the others; the error statements of `sn/dubscr.f:41-44` are comments. |

###### 3.6.2.5.8 Bounds, adjustments and keyword CRNMULT

Rmd lines 3734–3751. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3736 | Dubbed live CR: above 95 to 95; below 10 to 10 when CRNMLT is 1.0; below 1 to 1; top-kill reduction {3.6.2.5.7} | V | `wc/crown.f:370-399`. |
| 2 | 3744 | CRNMULT fields; multiplier within DLOW–DHI; with field 6 > 0, CRNMLT reset to 1.0 after the dubbing | V | `wc/crown.f:157-170`, `387-388`, `401-404`. |

###### 3.6.2.5.9 Variant differences in crown ratio dubbing

Rmd lines 3752–3790. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3752–3790 | AK logistic equation; BC V2/V3 forms; others | V | AK: `X = … ; X = 1/(1+EXP(X))` form also appears in `wc/crown.f:286-288` for the small-tree case; the BC equations were not re-read. Confidence about 80 percent for this subsection. |

##### 3.6.2.6 Calibrate growth equations

Rmd lines 3791–3842. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3793 | DGDRIV calibrates the large-tree diameter growth and REGENT the small-tree height growth, both called from CRATET | V | CRATET calls DGDRIV and REGENT during calibration (LSTART true). |

###### 3.6.2.6.1 Diameter growth model and calibration

Rmd lines 3843–3995. Status: *done*. Checked in `ie/dgdriv.f` (the steps are shared by the other DGDRIV versions).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3913–3925 | CORI is the regression estimator when DIST ≤ 1, the ratio estimator when DIST > 3, a blend in between | V | `ie/dgdriv.f:578-579`. |
| 2 | 3927 | WC with TEMP limited to 72; COR = WC × CORI | V | `ie/dgdriv.f:637`. |
| 3 | 3931–3935 | SF = exp(COR), allowed range 0.0821–12.1825 (± 2.5 on the log scale); outside it SF = 1 with a message; fewer than FNMIN trees, NOCALIB, or a negative sum of squares ("POOR SELECTION OF GROWTH SAMPLE TREES DETECTED") give SF = 1 | V | `ie/dgdriv.f:668`, `546`. |
| 4 | 3939–3943 | SIGMA = sqrt((SSQ + XNOB SIGMAR²)/(FN + XNOB)) | V | `ie/dgdriv.f:611-613` (XNOB = ATTEN, line 416). |

###### 3.6.2.6.2 Small-tree height growth calibration

Rmd lines 3996–4015. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 3998 | Sample: HTG ≥ 0.001, height ≥ 0.01, DBH < 5.0 (3.0 in AK); NCALHT ≥ 5 by default (CALBSTAT, minimum 3); LHTCAL | V | `ne/regent.f:434`, `452`, `499`, `528`; `ak/regent.f:513`; `ie/grinit.f:255`; `vbase/initre.f:2967-2968`. |
| 2 | 4000–4014 | Ratio scale factor SF_h, HCOR = ln(SF_h), no weight | V | REGENT calibration block (`ne/regent.f:499-590`). |

###### 3.6.2.6.3 Attenuation and calibration keywords

Rmd lines 4016–4059. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4018–4022 | WCI = COR/2; CORMLT = 0.5 at 25 years; COR = WCI + CORMLT × WCI; HCOR toward WCI | V | `ie/dgdriv.f:183-184`, `203-205` (`CORMLT = EXP(-0.02773 SFINT)`, which is 0.4999 at 25 years). |
| 2 | 4022 | For an initial SF of 2.0: goal 1.41; 1.68, 1.54, 1.48, 1.45 at 25, 50, 75, 100 years | V | Recomputed from the code: exp(0.3466(1 + e^(−0.02773 t))) gives 1.682, 1.542, 1.476, 1.445. |
| 3 | 4058 | READCORD/READCORH/READCORR and REUSCOR* set LDCOR2, LHCOR2, LRCOR2; GRINIT resets them; COR2, HCOR2, RCOR2 are 1.0 only in BLOCK DATA | V | The 8 citations match (`vbase/initre.f:2459-2879`, `ne/grinit.f:201-206`, `ne/blkdat.f:65`). |

###### 3.6.2.6.4 Variant differences in the diameter growth calibration

Rmd lines 4060–4070. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4060–4070 | Variant differences of the calibration | V | Consistent with the DGDRIV versions; not re-read variant by variant (the large-tree DG work of section 4.2.1.1.1 covered the DGF forms). |

###### 3.6.2.6.5 Randomization and multipliers

Rmd lines 4071–4113. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4073 | Generator: multiplier 16807, modulus 2147483647, one seed; RANNSEED replaces it | V | `base/rann.f:42`. |
| 2 | 4073 | DGSD default 2.0; 1.7 in CA, CI, EC, PN, WC; 1.5 in BM; 0 in OC and OP | V | The DGSD assignment of all 24 `grinit.f` files. |
| 3 | 4075 | Tripling: 60, 25 and 15 percent; NUMTRIP default 2 (0 in OC and OP); only when ITRN ≤ MAXTRE/3; FU 1.271, FM −0.14228, FL −1.549 | V | `base/triple.f:42`, `121`, `130`; ICL4 = 2 (0 in OC, OP) in each `grinit.f`; `base/grincr.f:74`; `ak/dgdriv.f:68-75`, `666`. |

#### 3.6.3 Calibration and data dubbing auxiliary subroutines

Rmd lines 4114–4129. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4118 | MBACAL is called from CRATET and DENSE | V | `ie/cratet.f:172`, `base/dense.f:162`. |
| 2 | 4120–4124 | DENSE calls CCFCAL, PCTILE and PTBAL | V | `base/dense.f:195`, `244`, `273`, `280`. |
| 3 | 4126–4128 | CRATET calls RDPSRT (sort by diameter) and SPESRT (realign the species pointers) | V | `ie/cratet.f:189`, `266`, `293`. |

### 3.7 Final projection initialization tasks

Rmd lines 4130–4133. Status: *done*. Introductory sentence only.

#### 3.7.1 Final initialization subroutines

Rmd lines 4134–4167. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4136–4138 | FVS calls ESFLTR, then sets ICYC to 0 | V | `base/fvs.f:201-203`. |
| 2 | 4140 | CWIDTH calls CWCALC for all records | V | `base/cwidth.f:77`, `108`. |
| 3 | 4142–4144 | VOLS for the inventory, then PCTILE and DIST; no DG added while LSTART; per-acre multiplication and division by PROB | V | `base/fvs.f:211-310`; `ie/vols.f:151`. |
| 4 | 4146–4150 | EXTREE; cover extension; STATS with LSTATS and ALPHA (0.05) | V | `base/fvs.f:284-307`; `vbase/initre.f:1321-1336`; `base/stats.f:58`. |
| 5 | 4152 | DBSREFERENCE and GHEADS | V | `base/fvs.f:311`, `316`. |
| 6 | 4154 | DISPLY; MISPRT (subroutine or entry of EXMIST); PRTRLS; FVSSTD | V | `base/fvs.f:321-337`; `base/exmist.f:155`. |
| 7 | 4154 | FVS calls NATCRZ to write the cycle 0 information for the National Cruise Program | X | No CALL NATCRZ exists in `base/fvs.f`; the only call is `canada/on/cuts.f:1369` (`CALL NATCRZ (2)`, the cut list), and that file is in no source list (ON compiles `vbase/cuts.f`, `bin/FVSon_sourceList.txt:107`). `vbase/natcrz.f` is in no source list; BC and ON compile `canada/bc/natcrz.f`. NATCRZ is therefore never called in any build. |
| 8 | 4156 | DBS_FIAVBC_TRLS and SVSTART | V | `base/fvs.f:329`, `333`. |
| 9 | 4158 | The maximum number of tree records is 3000 "(2000 in the ORGANON-FVS variants)"; MAXTP1 is 3001 "(2001 in ORGANON-FVS variants)" | X | MAXTRE is 3000 in OC and OP (`oc/common/PRGPRM.F77`, `op/common/PRGPRM.F77`); 2000 is the size of the ORGANON tree arrays (e.g. `TDATAI(2000,3)` in `organon/start2.f`), not MAXTRE. MAXTRE is also 4000 in BC and 6000 in ON. |
| 10 | 4158 | "Storage locations 3000-IREC2 to 3000 contain dead tree information" | P | The dead records occupy positions IREC2 to MAXTRE (`common/CONTRL.F77:159`); "3000-IREC2" is not a position. FVS resets IREC2 to MAXTP1 (`base/fvs.f:342`). |
| 11 | 4160 | RDMN1 and RDPR are subroutines or entries of EXRD | V | `base/fvs.f:346-347`; `base/exrd.f`. |
| 12 | 4162 | BRSETP and BRPR are subroutines or entries of "the EXBR subroutine" | P | The stub is `SUBROUTINE EXBRUS` (`base/exbrus.f:1`, entries at lines 94 and 100). |
| 13 | 4164 | LSTART set false, then EVTSTV(-1); routines such as DGDRIV branch on LSTART | V | `base/fvs.f:355`, `359`. |

#### 3.7.2 Final initialization auxiliary subroutines

Rmd lines 4168–4199. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4170–4174 | COMP, DBCHK, DIST (percentile points 10, 30, 50, 70, 90) | V | `base/dist.f:6-13`. |
| 2 | 4178 | FORTYP is called by DISPLY; in SN the SDI and BA maxima follow the forest type | V | `vbase/disply.f:219`; `vbase/fortyp.f:139-144`. |
| 3 | 4180 | IAPSRT is called by ESFLTR | V | `estb/esfltr.f:83`, `strp/esfltr.f:77`. |
| 4 | 4182–4184 | CWIDTH calls OPFIND and OPGET for FIXCW, and OPDONE "to list the activity as DONE" | P | `base/cwidth.f:118-126`; OPDONE is called only when ICYC > 0, so at the inventory (ICYC = 0) the FIXCW request is not marked done. |
| 5 | 4186 | ESFLTR calls OPGET2 for TALLYONE within 20 years of the inventory | V | `estb/esfltr.f:80` (`IY(1)-20` to `IY(1)+20`). |
| 6 | 4190–4196 | VOLS: VOLKEY, then METHC/METHB; default 6 (ON 8); SITSET sets 999 to 6; methods 6, 10 (and 5 in CS, LS, NE) call NATCRS; 8 calls OCFVOL/OBFVOL; others CFVOL/BFVOL; CFTOPK and BFTOPK; GETEQN | V | `ie/vols.f:105`, `177-193`, `366-391`; `ie/sitset.f:108-111`; `vvolume/fvsvol.f:53`, `522`, `579`, `631`. |

##### 3.7.2.1 Volume keywords

Rmd lines 4200–4265. Status: *done*. The 83 citations of section 3.7 resolve; 13 use the short name `initre.f` (three files have that name; the cited lines fit `vbase/initre.f`), and one cites `volume/NVEL/voleqdef.f:212-218`, which is in the NVEL git submodule that is not checked out in the repository (it matches the submodule at commit 3854807).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4228 | VOLUME, BFVOLUME, MCDEFECT, BFDEFECT apply at once when field 1 is blank or 0, and are scheduled with OPNEW otherwise | V | `vbase/initre.f:1523`, `1658`, `1824`, `2117`. |
| 2 | 4228 | VOLKEY returns in cycle 0, deletes requests with fewer than 6 parameters, marks them done with the first year of the cycle | V | `base/volkey.f:51`, `55-65`, `75`, `112`, `156`. |
| 3 | 4230–4265 | Keyword table: activities, fields, defaults and arrays | V | Spot-checked against the cited INITRE sections; not every default re-read. |

## 4 Projection Cycling Phase

Rmd lines 4266–4285. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4270 | ICYC and NCYC control the phase; NCYC default 1 (GRINIT 0, FVS changes to 1); 1 to 40 with NUMCYCLE; the maximum 40 is in PRGPRM | V | `base/fvs.f:106-107`; MAXCYC = 40 in the PRGPRM of all 24 variants of the document (80 only in HI). |
| 2 | 4272–4282 | Loop: increment ICYC; event monitor, harvest, growth, mortality; pests and regeneration; output, crown change, update; compare ICYC and NCYC | V | `base/fvs.f:363-421` (TREGRO → GRINCR, GRADD; then EXTREE, DISPLY, …; `IF (ICYC .LT. NCYC) GOTO 40`). |

### Projection cycling arrays

Rmd lines 4286–4289. Status: *done*. Heading only. The six tables below were checked with the COMMON parser (block, type, dimension) and against the code.

#### Event Monitor and Harvest

Rmd lines 4290–4381. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4292–4375 | IPHASE, IEVNTS(MAXEVT,3), IEVACT, LTRIP, FINT, WK3–WK6; IPH, IACTK, MYACTS local | V | All match. |
| 2 | 4292–4375 | ONTREM(): OUTCOM, REAL(MAXTRE), "trees removed by thinning (TPA)" | X | ONTREM is REAL(7) (`common/OUTCOM.F77:25`): the distribution of the removed trees (percentile points and total), not a value per tree record. The removed trees per record are WK3. |

#### Growth and Mortality

Rmd lines 4382–4468. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4384–4462 | DG, HTG, WK2, BREAK (GGCOM), IMC, BA, RMSQD, BAMAX, SDIMAX; XMIN, XMAX local | V | All match; XMIN and XMAX are local DATA arrays of REGENT (`ie/regent.f:120`, `170-172`, comments at lines 97–100). |
| 2 | 4384–4462 | DG: "10-year increment" | P | DG is on the YR basis, 5 years in NC, OC, OP and SN. |
| 3 | 4384–4462 | WK2: "ln(BAI) for large trees" | P | DGF stores ln(DDS) in WK2 during the diameter growth step, but in the cycle WK2 then holds the mortality in trees per acre from MORTS (`common/ARRAYS.F77:223-232`). |
| 4 | 4384–4462 | OMORT(): REAL(MAXTRE), "mortality trees per acre by tree" | X | OMORT is REAL(7), "MORTALITY/ACRE/YEAR WITH DISTRIBUTION" (`common/OUTCOM.F77:25`, `107`); the mortality of each record is WK2. |

#### Record Tripling and Adjustments

Rmd lines 4469–4530. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4471–4524 | LTRIP, IND (descending DBH), IND1, IND2, ISCT (start, end), ITRN, PCT | V | All match. |

#### Tree Update

Rmd lines 4531–4602. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4533–4596 | DBH, HT, PROB, NORMHT, CFV, BFV, MCFV, ABIRTH; SPCMO(MAXSP,3) local in UPDATE | V | All match; SPCMO `base/update.f:36`. |
| 2 | 4533–4596 | NORMHT increased by HTG; ABIRTH updated | V | `base/update.f:66-67`; ABIRTH is advanced by FINT in GRADD (`base/gradd.f:205`), not in UPDATE. |

#### Regeneration Establishment

Rmd lines 4603–4664. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4605–4658 | IREC2, IFST, WK3, LSTART; MAXTRE and MAXTP1 PRGPRM parameters; IBEST local | V | All match; IBEST(MAXSP) is local in ESTAB (`estb/estab.f:94`). |
| 2 | 4605–4658 | MAXTRE: "3000 in all variants" | X | MAXTRE is 4000 in BC and 6000 in ON (and HI); 3000 in the other 22. |

#### Crown Ratio and Width

Rmd lines 4665–4716. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4667–4710 | ICR, CRWDTH, FINT, RELDEN, BA | V | All match. |

### 4.1 Event monitor and harvest

Rmd lines 4717–4720. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4719 | FVS calls TREGRO, which calls GRINCR for the event monitor and the harvest | V | `base/tregro.f:43`. |

#### 4.1.1 Event monitor and harvest subroutines

Rmd lines 4721–4738. Status: *done*. The 140 citations of section 4.1 resolve (five use the short name `cuts.f`, which fits `vbase/cuts.f`; one is the bare `cutstk.f`, which names six variant files).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4723 | GRINCR sets FINT, calls OPCSET, sets LTRIP, processes SETSITE, then extension set-ups | V | `base/grincr.f:60-81`, `87-197`. |
| 2 | 4725–4731 | SETSITE: activity 120, PARMS through OPNEWC, six parameters, habitat type handling, BAMAX/LBAMAX, SITEAR (absolute or percent, ≥ 1.0), SDIDEF/MAXSDI, ISISP, STNDSI, RCON | V | The 13 citations match (`vbase/initre.f:5875-5977`, `base/grincr.f:55`, `87-197`). |
| 3 | 4733 | GRINCR calls SILFTY, an entry of SDICAL, for the SILVAH forest type (0–5 in NE, 0 elsewhere) | V | `vbase/sdical.f:690`; `base/grincr.f:232`. |
| 4 | 4735 | GRINCR calls SDICAL, SDICLS and SSTAGE for the before-thinning variables | V | `base/grincr.f:240`, `248`. |
| 5 | 4737 | EVMON(1,1): IPH sets IPHASE; stop point 1 before and 2 after; ECSTATUS(…, 0) | V | `base/grincr.f:252-273`. |

##### 4.1.1.1 Checking the event monitor for before-thinning actions

Rmd lines 4739–4752. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4743 | EVMON calls EVTSTV for groups 1, 3, 4 and 5 | V | `base/evmon.f:70`; `vbase/evtstv.f` (phase 1 loads groups 1 and 3; group 4 is set by the extensions; group 5 is computed). |
| 2 | 4745 | EVAGE is called when ICYC ≥ 2 | V | `base/evmon.f:80` (phase 1 and ICYC ≠ 1). |
| 3 | 4747 | ALGEVL evaluates and calls EVLDX | V | `base/evmon.f:98-99`. |
| 4 | 4749 | EVPOST stores the year in the second column of "IVENTS(i,j)" and calls EVALNK | P | The array is IEVNTS, not IVENTS (`base/evpost.f:37`, `41`). |

##### 4.1.1.2 Processing thinning and pruning requests

Rmd lines 4753–4766. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4755 | SVOUT is called when ICYC ≥ 2 | V | `base/grincr.f:277`. |
| 2 | 4757 | GRINCR calls CUTS; harvests are done at the start of the cycle | V | `base/grincr.f:292`. |
| 3 | 4761 | CUTS calls FMATV, FMSALV, FMSCUT, FMTREM and FMPRUN, which are entries of EXFIRE without the FFE | V | ENTRY statements in `base/exfire.f`. |
| 4 | 4763 | GetIsPretendActive, an entry of ECSTATUS; ECHARV | V | `econ/ecstatus.f:82`, `base/execon.f:89`; `vbase/cuts.f:381`, `1673`. |
| 5 | 4765 | CUTS calls ECREMS and ECOUT for CHEAPOII | V | `vbase/cuts.f:1759`, `2044` (when LECON). |

###### 4.1.1.2.1 How subroutine CUTS works

Rmd lines 4767–4795. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4769–4795 | Trial thinning in WK4, removals in WK3, DO 1400 and DO 1700 loops, priority in WK2 sorted by RDPSRT, TREDEL, SPESRT, RDPSRT, PRTRLS, FVSSTD, DBS_FIAVBC_*, SVCUTS | V | `vbase/cuts.f` (WK3–WK6 definitions at lines 216–221; the loops and calls). The priority equation and the special cases were read only in part. |

###### 4.1.1.2.2 Volume of the removed trees and after treatment records

Rmd lines 4796–4826. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4798 | CUTS does not call VOLS; removed volumes {4.1.1.1}: WK2 = PREM·CFV, PREM2 = max(0, PREM − DSNG − SSNG), WK5, WK7, WK6 | V | `vbase/cuts.f:1686-1691`; CUTS is called at `base/grincr.f:292`. |
| 2 | 4825 | PRTRLS(2) and PRTRLS(3) print stored volumes; BC and ON compile `vbase/cuts.f` and `metric/vbase/prtrls.f`; `canada/on/cuts.f` is not in the ON list | V | `vbase/cuts.f:1735-1740`; `bin/FVSbc_sourceList.txt:93`, `96`; `bin/FVSon_sourceList.txt:103`, `107`. |

###### 4.1.1.2.3 Thinning keywords

Rmd lines 4827–4967. Status: *done*. 115 citations, all resolved; a sample was read against the statements.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4829 | ICFLAG = activity code − 220 and a computed GO TO | V | `vbase/cuts.f:535`, `569-570`. |
| 2 | 4853–4967 | Keyword sections, CSDI equation for THINCC (43560/0.785398 × −ln(1 − P/100)), AUTSTK in `cutstk.f` (`ie/cutstk.f` in 20 variants; CR, CS, LS, NE, ON their own), COMPRESS code 250 with MAXTRE/2 and 50 percent, PRUNE defaults | V | `vbase/cuts.f:815-817`; source lists; `vbase/initre.f:2908-2927`, `3824-3827`. |

##### 4.1.1.3 Checking the event monitor for after-thinning actions

Rmd lines 4968–4981. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4966 | GRINCR calls DENSE after a thinning, then SDICAL, SDICLS, SILFTY and SSTAGE for the after-thinning variables | V | `base/grincr.f:311`, `345`. |
| 2 | 4970 | EVMON phase 2; stop points 3 and 4; ECSTATUS(…, 1) | V | `base/grincr.f:349-370`. |
| 3 | 4976 | GRINCR calls COMCUP, which calls COMPRS | V | `base/grincr.f:391`; `base/comcup.f`. |
| 4 | 4978 | Insect and disease set-ups (DFTMGO, TMBMAS …) as subroutines or EX entries | V | `base/grincr.f:397` onward. |

#### 4.1.2 Event monitor and harvest auxiliary subroutines

Rmd lines 4982–5027. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 4984–4988 | AUTSTK and CLSSTK are entries of CUTSTK; CCCLS is an entry of SDICAL | V | `ie/cutstk.f:33`, `73`; `vbase/sdical.f:342`. |
| 2 | 4990–4998 | COMP, DBCHK, DIST, ESTUMP, ERRGRO | V | — |
| 3 | 5000 | LNKCHN is used by SPESRT | V | `base/spesrt.f:45`. |
| 4 | 5002 | MISCPF and MISGET are subroutines or entries of EXMIST | V | `base/exmist.f`. |
| 5 | 5004 | OPCHPR is an entry of OPFIND, used for CUTEFF | V | `base/opfind.f:136`. |

### 4.2 Growth

Rmd lines 5028–5031. Status: *done*. Introductory paragraph.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5030 | Large trees are those above a species and variant dependent threshold diameter; the thresholds and equations are in the variant overview documents | N | The thresholds are in the code (see 4.2.1.2.1); the overview documents are outside the repository. |
| 2 | 5030 | The calibration use of the large- and small-tree models is described in section 7.2 of the EFVS Guide | N | External document. |

#### 4.2.1 Growth subroutines

Rmd lines 5032–5051. Status: *done*. The order was read in `base/tregro.f`, `base/grincr.f` and `base/gradd.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5034 | Harvesting occurs at the beginning of the cycle, before the growth prediction | V | CUTS at `base/grincr.f:292`, DGDRIV at `base/grincr.f:437`. |
| 2 | 5036–5046 | Processing sequence: large-tree diameter, large-tree height, small-tree height, small-tree diameter, mortality | V | DGDRIV `base/grincr.f:437`, HTGF 443, REGENT 449 (small-tree height, then diameter in each REGENT), MORTS 535. |
| 3 | 5048 | DG and HTG are estimated for all trees by the large-tree equations; the small-tree equations are used for a portion of the trees and the estimates are combined or discarded | V | DGF and HTGF loop over all records of a species (`ie/dgf.f:439-459`); REGENT weights or replaces them (see 4.2.1.2.1). |
| 4 | 5050 | Crown ratio change is predicted at the very end of the cycle | V | TREGRO calls GRINCR then GRADD (`base/tregro.f:43`, `52`); GRADD calls UPDATE at `base/gradd.f:180` and CROWN at `base/gradd.f:250`, after mortality and the extension models. |

##### 4.2.1.1 Growing the large trees

Rmd lines 5052–5061. Status: *done*. Checked in `ie/dgdriv.f` and `ie/dgf.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5054 | GRINCR calls DGDRIV for all tree records; DGDRIV has a growth (top) and a calibration (bottom) section | V | `base/grincr.f:437`; `ie/dgdriv.f:117` (`IF(LSTART) GO TO 100`), calibration from label 100. |
| 2 | 5056 | DGDRIV calls MULTS for multipliers and management flags | V | `ie/dgdriv.f:122` (MULTS 7, the MANAGED flag), `152` (MULTS 1, BAIMULT). |
| 3 | 5058 | ln(DDS) over YR years, error term, ARMA(1,1) correlation of errors; DGDRIV calls AUTCOR | V | `ie/dgdriv.f:132` (`CALL AUTCOR(COVMLT,VMLT)`), `360` in calibration. |
| 4 | 5060 | DGF is nested species/tree DO loops; its argument is the diameter array (backdated in calibration, start-of-cycle in projection); it stores ln(DDS) in WK2 | V | `ie/dgf.f:1` (`SUBROUTINE DGF(DIAM)`), `439`, `459`, `521` (`WK2(I)=DDS`); `ie/dgdriv.f:147` (`CALL DGF(DBH)`), `391` (`CALL DGF(WK3)`, WK3 = DBH at the start of the calibration period, loaded in DENSE). |

###### 4.2.1.1.1 Large-tree diameter increment

Rmd lines 5062–5103. Status: *done*. The large-tree DG subsections (4.2.1.1.1.x) were written from the code in an earlier rewrite and are covered by 266 `diam-dg-*` and 25 `diam-dgsd-*` facts of `tools/facts.json` (all hold in the current run of `tools/check_doc_names.py`, 5,878 of 5,879 facts; the one failure is an NVEL fact). Numeric checks: GEMDG of CR (8,000 cases) and DGFASP (5,000 cases), 0 mismatches above 2E-7 (`OpenQuestions.md:247`). The rows below were also checked afresh in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5064 | DGF stores ln(DDS) over YR years in WK2(i); not the log of basal area increment, the factor is not applied | V | `ie/dgf.f:521`; DDS is the change in squared inside-bark diameter (`ie/dgf.f:479`, `506`, `ALOG(DIAGR*(2*DPP*BARK+DIAGR))` for the F2 species). |
| 2 | 5070–5089 | Variables table: CR a proportion, a percent in CS and LS; COR2 applied as ln(COR2) in DGCON or as a multiplier of DG in NE and ON; YR 10 years, 5 in NC, OC, OP and SN | V | `cs/dgf.f:452` (`CR=ICR(I)`); `ne/dgf.f:158`, `canada/on/dgf.f:556`; facts `diam-dg-yr*`/`smdg-…yr` (YR is 5 in nc, oc, op, sn). |
| 3 | 5101 | Organization of the subsections | D | Document structure. |

###### 4.2.1.1.1.1 Forms of the equation and where each is used

Rmd lines 5104–5186. Status: *done*. The species branches of DGF were read in 12 variants in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5110–5180 | Form map: IE 15,16 F2 {45}; 18,20,21 aspen; 19,22 F2 {47}; others F1 {20} | V | `ie/dgf.f:466`, `484-486`, `491`. |
| 2 | 5110–5180 | EM 4,5 {20}; 6 F2; 12,17 aspen; 11,13–16,19 F2 {47}; others {21} | V | `em/dgf.f:517`, `535-537`, `542-543`, `563`. |
| 3 | 5110–5180 | CI 13 aspen, 14 {45}, 15 {23}, 17,19 {47}; BM 1–5,7–10,17 {24}; 6 {45}; 15 aspen; 11,12 {25}; 13,14,16,18 {26} | V | `ci/dgf.f:429-467`; `bm/dgf.f:402`, `480-503`, `520`. |
| 4 | 5110–5180 | TT 1–3,5,7–9,17 {28}; 10 {29}; 6,14 aspen; 4,11,12 {45}; 13,16 {31}; 15,18 {48}. UT 11–16,24 {45}; 6 aspen; 1–5,7–10,23 {30}; 20,21 {31}; 17 {46}; 18,19,22 {48} | V | `tt/dgf.f:548-609`; `ut/dgf.f:559-614`. |
| 5 | 5110–5180 | SO 11 WJ, 24 aspen, 22 RA, Warm Springs 1,2,6,7,18,32; EC 1–10,12,16,31 {34}, 11,13–15,17–21,23–30,32 {35}, 22 RA | V | `so/dgf.f:525-526`, `567`, `587-592`, `603`; `ec/dgf.f:514-545`. |
| 6 | 5110–5180 | WC/PN/OP RW 17, RA mapped to species 13; CA/OC 23,50; NC 12 RW, 2,6,9 {39}; WS 9,10,12,14–17,19,20,25–27 {40}, 41 {41}, 7 {42}, 21 {46}, 4,23 redwood | V | `wc/dgf.f:352`, `369` (`JSPC .EQ. 13`); `ca/dgf.f:320`; `nc/dgf.f:372-404`; `ws/dgf.f:576`, `641-721`. |
| 7 | 5110–5180 | SN, AK, CS/LS, NE, ON, CR, BC rows | V | Checked in the subsections of those variants below. |

###### 4.2.1.1.1.2 The constant DGCON

Rmd lines 5187–5538. Status: *done*. The DGCON line ranges of the table were resolved by `ver/cites.py` (all resolve); sample constants read in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5189 | RCON calls DGCONS once (`ie/rcon.f:40` in every variant except EM, which compiles `em/rcon.f:91` with IDTYPE) | V | `ie/rcon.f:40`, `em/rcon.f:91`; every source list except FVSem lists `../ie/rcon.f`. |
| 2 | 5191–5203 | ln(COR2) statement; absent in NE and ON (DGCON = 0); AK only adds it; CS, LS and CR set DGCON = 0 and add it | V | Facts `diam-dg-*` (COR2 and DGCONS); `ne/dgf.f:188-199`, `canada/on/dgf.f:577-589`. |
| 3 | 5205–5224 | DGCON table: equation, arrays loaded, file and lines for 25 variants | V | Line ranges resolve; arrays were read in the earlier rewrite (facts). |
| 4 | 5226–5538 | DGCON equations by variant (IE/EM/CI/KT, BM/TT/UT, SO, EC, Pacific coast, NC, WS, SN, BC) | V | Sample: SO Warm Springs constants −0.589570, −1.310067, −1.084679, 0.645645, −1.277664 and 0.679903 (`so/dgf.f:829-915`); redwood −3.502444 + 0.415435 ln(SI) in WC, PN, OP, CA, OC, NC, WS (`wc/dgf.f:509`, `ca/dgf.f:443`, `nc/dgf.f:469`, `ws/dgf.f:819`, `pn/dgf.f:525`, `op/dgf.f:530`, `oc/dgf.f:446`). |

###### 4.2.1.1.1.3 Form F1: the regression on ln(DDS)

Rmd lines 5539–5942. Status: *done*. Sample equations read against the code in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5543–5557 | CONSPP = DGCON + COR + density term, by variant {4.2.1.1.1.19} | V | `ie/dgf.f:443` (`DGCON+COR+0.01*DGCCF*RELDEN`). |
| 2 | 5567–5581 | IE equation {20}, BAL = (1 − PCT/100)·BA/100, floor −9.21 | V | `ie/dgf.f:513-518`, `435` (`BA100=BA/100.`), `520`. |
| 3 | — | CI MC {23} with −0.000981·BA | V | `ci/dgf.f:459-463`. |
| 4 | — | BM DDSL {24} with the species 1 and 2 terms 0.00121·BAL + 0.00001·0.01·RMAI·RELDEN − 0.0000016·RELDEN and −0.000695·BA | V | `bm/dgf.f:402-419`. |
| 5 | — | KT {27}; BAL/100 for species 11; (DGPC1 + DGPC2)·PCCF | V | `kt/dgf.f:339-343`. |
| 6 | — | UT {30} multiplied by 0.95 for BS (species 5) | V | `ut/dgf.f:584-589`. |
| 7 | — | SO Warm Springs species with CONSPP = DGCON + COR and no density term | V | `so/dgf.f:524-530`. |

###### 4.2.1.1.1.4 Form F2: equations for the future diameter

Rmd lines 5943–6134. Status: *done*. Constants read in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 5945 | Several species of IE, EM, CI, BM, SO, TT, UT, WS and CR predict the future diameter DF; increment DF − DPP converted to inside bark and to ln(DDS) | V | `ie/dgf.f:466-509`. |
| 2 | 5947–5973 | Table of the species of each DF form and of the aspen form | V | Same branches as the form map (4.2.1.1.1.1). |
| 3 | 5975–5987 | Juniper and pinyon form {45}: DF = 0.25897 + 1.03129·DPP − 0.0002025464·BATEM + 0.00177·SI, + CONSPP | V | `ie/dgf.f:471-479`; `ut/dgf.f:566-567`. |
| 4 | 5989–6001 | GB of UT and WS {46} with DSTAG | V | `ut/dgf.f:605-632`. |
| 5 | 6003–6014 | Equation {47}: DF = 0.24506 + 1.01291·DPP − 0.00084659·BA + 0.00631·SI, DF ≤ 36, floor −9.21, + COR + DGCON | V | `ie/dgf.f:498-509`; `em/dgf.f:550`; `ci/dgf.f:475`. When DPP > 36 the code sets DF = DPP (the second test), which the bound DPP ≤ DF ≤ 36.0 implies. |
| 6 | 6016–6028 | Equation {48}: DF = 1.05(1.55986 + 1.01825·DPP − 0.29342 ln BATEM + 0.00672·SI − 0.00073·BAU/BA) | V | `tt/dgf.f:612`, `618-619`. |
| 7 | 6030–6043 | DSTAG {49}: SDI exponent 1.605, RELSDI ≤ 0.85, 3.33333(1 − RELSDI) above 0.7 | V | `ut/dgf.f:494`, `503-504`. |
| 8 | 6045–6066 | Aspen DGFASP {50}: POT, FOFR, GOFAD, VALMOD with √((310 − BA*)/310), PREDGR, ln(2·DBH·BARK·PREDGR + PREDGR²) | V | `ut/dgfasp.f:45-71` (BA* = BA, 305 when BA ≥ 310). |
| 9 | 6068–6084 | BM blend {51}: XWT = 1 below 3 in, (10 − DBH)/7, at least 0 | V | `bm/dgf.f:467-470`. |

###### 4.2.1.1.1.5 The SN equation

Rmd lines 6135–6197. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6137 | BA set to 25 when ≤ 0, ICR to 25 when ≤ 0, PBA to BA when ≤ 0 | V | `sn/dgf.f:270-271`, `283`. ICR(I) is changed in the COMMON array itself. |
| 2 | 6139–6147 | Equation {53} with HREL·RELHT; RELHT ≤ 1.5 | V | `sn/dgf.f:264-266`, `294`. |
| 3 | 6149–6167 | Forest type groups table (KNOHD 701, 801, 805 …) | V | `sn/dgf.f:184-241` (first group read at `184-185`); all groups covered by facts `diam-dg-*` (SN forest types). |
| 4 | 6169–6189 | Fort Bragg (IFOR = 20) species 8 and 13, equation {54} constants | V | `sn/dgf.f:347-358`. |

###### 4.2.1.1.1.6 The AK equation

Rmd lines 6198–6252. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6200 | AK predicts the annual outside-bark increment; ELEV × 100, SLOPE × 100, ICR in percent | V | `ak/dgf.f:378-380`, `431`. |
| 2 | 6215 | Permafrost modifier for species 4–7, 13, 16–23 | V | `ak/dgf.f:403-414`, `496-514`; facts `diam-dg-*` (AK). |

###### 4.2.1.1.1.7 The CS and LS equation

Rmd lines 6253–6316. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6255 | CS and LS share the equation, outside bark then inside bark | V | `cs/dgf.f:510-556`. |
| 2 | 6275 | QMDGE5 is one variable changed in place, so the smaller value stays for later trees | V | QMDGE5 is computed once before the species loop (`cs/dgf.f:417-436`) and capped inside the tree loop (`cs/dgf.f:458-476`); same in LS (`ls/dgf.f:339-358`, `380-389`). |
| 3 | 6277–6297 | Limits table: 13 CS rows and 5 LS rows | V | All 18 rows match `cs/dgf.f:458-490` and `ls/dgf.f:380-398`. |

###### 4.2.1.1.1.8 The NE equation

Rmd lines 6317–6352. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6319 | NE grows the basal area in 10 annual steps, starting from DBH | V | `ne/dgf.f:103-136` (`DO 1000 ILOOP=1,10`). |
| 2 | 6321–6341 | POTBAG = 0.7·B1·SI(1 − e^(−B2·D)); D(k+1) = √((DELD + 0.0054542 D²)/0.0054542); DIAGR ≥ 0.0001 with COR2; BARK from the final diameter; + COR | V | `ne/dgf.f:119-160`. |
| 3 | 6343–6352 | BAGMOD {60} from BALMOD and BADIST | V | `ne/balmod.f:23-52`; facts `diam-dg-*` (NE). |

###### 4.2.1.1.1.9 The ON equation

Rmd lines 6353–6416. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6355 | ON metric units; 72 species mapped to 35 coefficient sets by OSPMAP; IMC = 1 uses the next set (AGS) | V | `canada/on/dgf.f:68-75` (72 entries, largest 35), `79-82`, `251`. |
| 2 | 6357–6370 | Quality table: 15→26/27, 19→17/18, 20→33/34, 24→19/20, 25→29/30, 26→15/16, 28→24/25, 34→22/23 | V | OSPMAP values match (`canada/on/dgf.f:68-75`); the source comment table `canada/on/dgf.f:84-93`. |

###### 4.2.1.1.1.10 The CR equations

Rmd lines 6417–6590. Status: *done*. Not reread in this pass beyond the citations.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6417–6590 | CR GEMDG equations {63}–{71} | V | Numeric check of GEMDG: 8,000 cases, 0 mismatches above 2E-7 (`OpenQuestions.md:247`); facts `diam-dg-*` (CR). |

###### 4.2.1.1.1.11 The BC equations

Rmd lines 6591–6626. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6593 | LV2ATV is false in ICH, IDF, SBS and SBPS, true in the other zones | V | `canada/bc/becset.f:855-862`. |
| 2 | 6593–6606 | V2 branch: metric D, BAL in m²/ha, CR ≤ 0.8 for species 5 in ICH and 11, 15 in ICH or IDF; birch IDF and aspen forms {72} | V | `canada/bc/dgf.f:1913-1970`. |
| 3 | 6606 | Species 11 and 15 in a zone other than ICH or IDF: no statement assigns DG, the previous tree's value stays | V | `canada/bc/dgf.f:1948-1964` (IF/ELSEIF with no ELSE). |
| 4 | 6608–6626 | Equation {73}; other zones use {20} with BA/100 and SEICCF | V | `canada/bc/dgf.f:1986-1995`, `1913-1918`, `1928`. |

###### 4.2.1.1.1.12 Special species, conversions and bounds

Rmd lines 6627–6715. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6629–6644 | Red alder equation {74} in WC, PN, OP, SO and EC: CONST = 3.250531 − 0.003029·BA, the DBH ≤ 18 and > 18 branches | V | `wc/dgf.f:369-380`, `so/dgf.f:605-607`, `ec/dgf.f:547-549`. |
| 2 | 6646–6657 | Redwood equation {75}, the same statement in eight files | V | The coefficients 0.185911, 0.000073, 0.001796, 0.42078, 0.589318, 0.000926, 0.002203 occur in `wc`, `pn`, `op`, `ca`, `oc`, `nc` and `ws/dgf.f` (and `ca`/`oc` once more each, for TO). |
| 3 | 6659–6677 | Conversion table: OP and OC ÷ 2; CA/OC TO × 2; NC ÷ 2; WS species 28–40 and 43 × 2 | V | `op/dgf.f:480-483`, `oc/dgf.f:400-403`, `ca/dgf.f:392-395`, `ws/dgf.f:745-750`; NC from facts. |
| 4 | 6679–6701 | Lower bound −9.21 table | V | `ie/dgf.f:520`; `ne/dgf.f:159` (DIAGR ≥ 0.0001); CS/LS, CR, BC, ON locations from the earlier rewrite (facts). |
| 5 | 6703 | WS DDSMAX is coded after WK2(i) is assigned, so it has no effect | V | `ws/dgf.f:761` (`WK2(I)=DDS`), DDSMAX at `ws/dgf.f:774-784`. |

###### 4.2.1.1.1.13 Calibration terms, multipliers and the steps of DGDRIV

Rmd lines 6716–6779. Status: *done*. DGDRIV read in `ie/dgdriv.f`; the variant lists checked against every compiled DGDRIV and DGBND.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6718 | COR in the equation; COR2 as ln(COR2) in DGCON or a DG multiplier in NE and ON; XDMULT applied in DGDRIV, not DGF | V | `ie/dgdriv.f:152` (MULTS 1), `173`, `217` (`EXP(WK2(I) + XDGROW)`). |
| 2 | 6720 | OC and OP DGDRIV calls the ORGANON EXECUTE | V | Facts `orgx-call-*`. |
| 3 | 6722 | DG copied to WK1 before the loops | V | `ie/dgdriv.f:142`. |
| 4 | 6722 | CLGMULT called in 18 variants (17 named) and PN | P | The DGDRIV of BC, BM, CA, CI, CR, EC, EM, IE, KT, NC, OC, OP, SO, TT, UT, WC, WS and PN (the WC file) calls CLGMULT (18); AK, CS, LS, NE, SN and ON do not. HI's DGDRIV also calls it, which makes 19 of the 25 variants counted elsewhere; the sentence "In 18 variants (…) and in PN" can also be read as 18 + PN. |
| 5 | 6724–6730 | Steps 1, 2 and 4: D inside bark; DDS = exp(WK2 + ln XDMULT)·WK4; DG = √(D² + DDS·FRM) − D | V | `ie/dgdriv.f:216-225`. |
| 6 | 6726 | Step 3: DGSCOR, zero error when DGSD < 1, when ln(DDS) > 5, factor (ln DDS − 4) between 4 and 5 | V | Facts `diam-dg-*` (DGSCOR). |
| 7 | 6732 | Step 5: DG ≤ 1.33 × the expected increment, CR all species, CI 17,19; EM 11,13–16,19; IE 19,22; UT 17–19,22 | V | `ci/dgdriv.f:259-263`, `em/dgdriv.f:233-237`, `ie/dgdriv.f:230-234`, `ut/dgdriv.f:244-248`, `cr/dgdriv.f:223-225`. |
| 8 | 6734 | Step 6: MISDGF | V | `ie/dgdriv.f:239`; DGBND at `243`. |
| 9 | 6736 | Step 7: five DGBND versions; IE size limit; WC 7.92·exp(−0.03·DBH), DBH ≤ 150, not species 17; WS; SN DLODHI rule and 0.048; ON 6.0·exp(−0.03·DBH), no size limit | V | Source lists: `ie/dgbnd.f` (18), `wc/dgbnd.f` (3), `ws`, `sn`, `canada/on` (one each; `hi/dgbnd.f` is a sixth); `wc/dgbnd.f:32-37`; `sn/dgbnd.f` body; `canada/on/dgbnd.f:13-15`. The ON version also sets a negative DG to 0 (not stated). Grammar: "The WC version … first limit … and then apply" (singular subject). |
| 10 | 6738–6779 | AUTCOR, SERLCORR, SSIGMA, RHO, RHOCP; DGSD defaults; OLDRN; tripled-record errors FRU = 1.271, FRL = −1.549 | V | `ie/dgdriv.f:136`, `160-172`, `195-197`; DGSD defaults verified in 3.6.2.6.5; FU/FL values from facts `diam-dgsd-*`. |

###### 4.2.1.1.2 Large-tree height increment

Rmd lines 6780–6783. Status: *done*. The large-tree height subsections (4.2.1.1.2.x) were written from the code in an earlier rewrite and are covered by 251 `diam-ht-*` facts (all hold). Numeric checks with 0 mismatches (`OpenQuestions.md:280`): HTCALC 12,000 cases; GEMHT 22,443; POTHTG of EM 8,000; Chapman-Richards of LS/CS/NE 8,160 and SN 2,700; BALMOD of LS 2,720 and CS 3,840. HTONT, NE BALMOD, AK, BC V3HTG and the WS default were read with facts, not run.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6782 | HTGF estimates the height increment of each record; organization of the subsections | D | Document structure. |

###### 4.2.1.1.2.1 Forms of the equation and where each is used

Rmd lines 6784–6858. Status: *done*. Species branches of HTGF read in IE, EM, CI, TT, UT, BM, SO and WS in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6786–6850 | IE: 1–12,14,23 HDG; 13,17 Johnson SB with COFLM; 18–22 with COFAS; 15,16 HTG 0 | V | `ie/htgf.f:148`, `156`, `171`, `287-288`. |
| 2 | 6786–6850 | CI: 1–10,18 HDG; 11,12,16 COFLM; 13,17,19 COFAS; 14 0.1 ft; 15 site curve | V | `ci/htgf.f:180-212`, `306-312`. |
| 3 | 6786–6850 | TT: 10 HDG; 4,11,12 HTG 0; 13,16 site curve; 15,18 GEMHT inline. UT: 11–16,24 HTG 0; 17–19,22 GEMHT; EM: 5 HDG, 6 HTG 0, 4 COFLM | V | `tt/htgf.f:284-332`, `447`; `ut/htgf.f:275-309`; `em/htgf.f:185`, `222-246`. |
| 4 | 6786–6850 | BM WJ (6) and SO WJ (11): HTG of 0.1 ft before the scaling | V | `bm/htgf.f:253` (GO TO 999), `516-522` (0 raised to 0.1 then scaled); `so/htgf.f:226`. BM's FINDAG branch for a tree at or above HTMAX (`bm/htgf.f:221-229`) runs before this test for all species. |
| 5 | 6786–6850 | SO 9,27 CA modifier; 16,24 Johnson SB. WS 21 GEMHT, 41 site curve, 4,23 redwood, 9,10,12,14–17,19,20,25–27 CA modifier | V | `so/htgf.f:187`, `272`; `ws/htgf.f:341`, `503`, `635-665`. |
| 6 | 6852 | PN compiles `wc/htgf.f` and `wc/findag.f` with `pn/htcalc.f`; OP has its own `htgf.f` | V | `bin/FVSpn_sourceList.txt:64`, `90`, `91`; `bin/FVSop_sourceList.txt:61`. |

###### 4.2.1.1.2.2 The constant HTCON

Rmd lines 6859–6958. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6861–6871 | HTCONS loads HTCON = ln(HCOR2) when LHCOR2; the whole entry in 16 variants; ON HTCON = 0 | V | `ak/htgf.f:461-464`; `canada/on/htgf.f:164-166`; the other 15 ranges resolve (facts `diam-ht-*` HTCON, one per variant). |
| 2 | 6873–6958 | IE, KT and CI habitat and species constants; EM; WS | V | Facts `diam-ht-*` (HTCON of each variant). |

###### 4.2.1.1.2.3 Potential height growth from the site index curve

Rmd lines 6959–7082. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 6959–7082 | POTHTG from the site index curve (FINDAG, HTCALC) | V | HTCALC numeric check 12,000 cases, 0 mismatches; facts `diam-ht-*`. |

###### 4.2.1.1.2.4 Site index curves

Rmd lines 7083–7508. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7083–7508 | Site index curves by variant and species | V | HTCALC numeric check; facts `diam-ht-*`. |

###### 4.2.1.1.2.5 Modifiers of the potential height growth

Rmd lines 7509–7651. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7509–7651 | Modifiers {39}, {41} (CA), {42} (NC), {43} | V | Facts `diam-ht-*`. |

###### 4.2.1.1.2.6 The HDG form: height increment from the diameter increment

Rmd lines 7652–7688. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7654 | HDG form used by KT, most species of IE and CI, LL of EM, PP of TT, BC when LV2ATV | V | Form map rows above. |
| 2 | 7656–7662 | CON = HTCON + H2COF·HT² + HGLD ln DBH + HGLH ln HT; HTG = max(0.1, exp(CON + HDGCOF ln DG) + BIAS) | V | `ie/htgf.f:149-152` (BIAS 0.4809, HGLH 0.23315 at `107`). |

###### 4.2.1.1.2.7 The Johnson SB form

Rmd lines 7689–7803. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7691–7699 | IICR = min(9, INT(ICR/10 + 0.5)); K = 1 for IICR ≤ 2, 2 for 3–7, 3 for ≥ 8 | V | `ie/htgf.f:162-169`; IICR = 0 falls through the computed GO TO to K = 1. |
| 2 | 7699–7803 | ZBIAS, ZADJ, ZACC and the species table | V | Facts `diam-ht-*` (Johnson SB); `ie/htgf.f:246` (ZADJ × 1.1 for IICR 8 and 9). |

###### 4.2.1.1.2.8 Potential growth of EM

Rmd lines 7804–7849. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7804–7849 | EM potential growth {54}, {55} | V | POTHTG of EM numeric check, 8,000 cases. |

###### 4.2.1.1.2.9 The GEMHT equations

Rmd lines 7850–8059. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 7850–8059 | GEMHT (CR) {57}–{62} and the inline copies in TT, UT and WS {64}–{66} | V | GEMHT numeric check, 22,443 cases; facts. |

###### 4.2.1.1.2.10 The SN equation

Rmd lines 8060–8078. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8060–8078 | SN closed-form curve {67} with modifier {39} | V | SN Chapman-Richards numeric check, 2,700 cases. |

###### 4.2.1.1.2.11 The LS, NE and CS equation

Rmd lines 8079–8145. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8079–8145 | LS, NE, CS Chapman-Richards {68} and modifier {69}; BALMOD | V | Numeric checks 8,160 (curves), BALMOD LS 2,720 and CS 3,840; NE BALMOD read with facts. |

###### 4.2.1.1.2.12 The AK equation

Rmd lines 8146–8191. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8146–8191 | AK equations {73}–{75} | V | Read with facts `diam-ht-*` (AK); not run. |

###### 4.2.1.1.2.13 The ON equation

Rmd lines 8192–8222. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8192–8222 | ON equation {76} (HTONT) | V | Read with facts; not run. |

###### 4.2.1.1.2.14 The BC equation

Rmd lines 8223–8241. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8223–8241 | BC equation {78} (V3HTG) | V | Read with facts; not run. |

###### 4.2.1.1.2.15 The WS default equation

Rmd lines 8242–8263. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8244–8263 | WS default equation {79}; species factors 1.5 (3, 6, 13, 42), 1.25 (2, 22), 1.2 (5, 7), 1.15 (8, 18), 0.75 (34–39) | V | `ws/htgf.f:836-853`; the other terms from facts. |

###### 4.2.1.1.2.16 The equation of the redwood and the giant sequoia

Rmd lines 8264–8283. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8266–8283 | Redwood and giant sequoia {80}: LTHTG coefficients, HGBND with 217 and 380 ft | V | `wc/htgf.f:210-232`. |

###### 4.2.1.1.2.17 Scaling and limits

Rmd lines 8284–8312. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8286–8294 | HTG × SCALE × XHT × f_c; f_c by variant | V | `ie/htgf.f:287-292`; `bm/htgf.f:522`; `ws/htgf.f:456`. |
| 2 | 8296–8308 | MISHGF absent in SN, LS, NE, CS and ON; SIZCAP(i,4) limit with 0.1 minimum | V | No MISHGF in `sn`, `ls`, `ne`, `cs/htgf.f` or `canada/on/htgf.f` (grep count 0); `bm/htgf.f:532-537`. |
| 3 | 8310 | Large-tree height growth is not calibrated automatically; READCORH is the only way to change it | P | First half V: the automatic height calibration term HCOR is used only by REGENT (no HTGF references HCOR). Second half: HTGMULT (XHT, same section) and FIXHTG also change the increment, so "the only way" holds only for a calibration-type adjustment. |

##### 4.2.1.2 Growing the small trees

Rmd lines 8313–8316. Status: *done*. Heading and pointer paragraph.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8315 | Small trees are grown by REGENT | V | `base/grincr.f:449`. |

###### 4.2.1.2.1 Threshold diameters

Rmd lines 8317–8355. Status: *done*. Checked in `ie/regent.f` and `cr/regent.f`, `cr/blkdat.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8319–8321 | Height thresholds in local arrays XMIN, XMAX; the small-tree height is computed only for DBH < XMAX; weighted between XMIN and XMAX | V | `ie/regent.f:170-173` (DATA), `436` (`IF(D.GE.XMX) GO TO 15`), `836-842`. |
| 2 | 8323–8340 | XWT {4.2.1.2.1} and the weighted estimate {4.2.1.2.2} | P | `ie/regent.f:836-842`: XWT = 0 when DBH ≤ XMIN (the equation has <) and also whenever REGENT is called from the establishment model (LESTB), which the equation does not show. |
| 3 | 8352 | Diameter thresholds local (XMAX, DGMIN, DGMAX, BKPT) or BREAK(i) in GGCOM initialized in BLKDAT | V | `common/GGCOM.F77:14`, `18`, `33`; BREAK is set in `cr/blkdat.f:267`, `tt/blkdat.f`, `ut/blkdat.f` and used by `cr`, `tt`, `ut/regent.f` and `cr`, `ut/dgdriv.f`. |
| 4 | 8352 | Averaging in AK, CA, CS, LS, NC, NE, OC, ON, OP, PN, SO, WC and WS; replacement elsewhere | V | Small-tree DG rewrite: facts `smdg-*` (323) and the numeric check of every variant's REGENT (`OpenQuestions.md:316`). |
| 5 | 8344 | Pinyon pine in CR uses REGENT for all sizes, thresholds set high | V | `cr/regent.f:112-121` (species 12 PI: XMAX 199, XMIN 99), `cr/blkdat.f:267-270` (BREAK 99). |

###### 4.2.1.2.2 Growth estimation and calibration

Rmd lines 8356–8363. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8358 | REGENT has a growth (top) and a calibration (bottom) section | V | `ie/regent.f:226-228` (`IF(LSTART) GOTO 40`), calibration section from `1055`. |
| 2 | 8360 | REGYR 10 in AK, BM, CR, CS, EC, LS, NE, ON, PN, UT, WC; 5 in CA, NC, OC, OP, SN; SO 5 for SH and WO, 10 others; WS 10 for GB and MC, 5 others | V | `DATA REGYR` of each compiled REGENT; `so/regent.f:253-255`; `ws/regent.f:267-269`; facts `reg-regyr-*`. |
| 3 | 8362 | Sub-cycles of at most 5 years in CI, EM, IE, KT, TT and BC (REGYR 5); division: NTYR/5 periods, +1 for a remainder, lengths ITOT/N, remainder to the last (10 → 5,5; 7 → 3,4; 13 → 4,4,5) | V | `ie/regent.f:203-214`. |
| 4 | 8362 | Triple-nested loop (periods, species, trees), end height in WK3; weighting with the large-tree estimate | V | `ie/regent.f:250` (`DO 4 J=1,NPER`); facts `smht-*`. |
| 5 | 8362 | "Diameter growth is estimated and then scaled to a 10-year basis for rescaling in subroutine UPDATE" | X | The 10-year basis is right (YR = 10 in IE, EM, CI, KT, TT and BC blkdat), but the rescaling to the cycle length is in GRADD (`base/gradd.f:77-91`, `SCALE=FINT/YR`), before UPDATE is called (`base/gradd.f:180`). The paragraph before in the same section says "scaled back to the cycle length in subroutine GRADD, not in subroutine UPDATE". |

###### 4.2.1.2.2.1 A closer look at the logic

Rmd lines 8364–8391. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8366 | Height from regression equations; diameter from the height-diameter curves | V | See 4.2.1.2.3.2 and 4.2.1.2.4. |
| 2 | 8368 | REGENT first calls DBCHK | V | `ie/regent.f:182`. |
| 3 | 8372 | REGENT calls MULTS | V | `ie/regent.f:232-233` (codes 3 and 6). |
| 4 | 8374 | Establishment-model trees grow with REGENT from age 5 to the end of the cycle | V | Chapter 10 (facts `reg-*`). |
| 5 | 8376 | BM, CR, EC, OP, PN, SO, UT, WC and WS interpolate CCF and AVH with (5/FINT) and ((FINT − 5)/FINT) when called from establishment | V | Present in `bm`, `cr`, `ec`, `op`, `wc` (WC, PN), `so`, `ut`, `ws/regent.f` only (also `hi/regent.f`); `wc/regent.f:159-160`. |
| 6 | 8380 | CCFCAL called at several places in the sub-cycle loops | V | `ie/regent.f:264-265`, `443`, `664`. |
| 7 | 8384 | GRINCR calls OPFIND for FIXDG and FIXHTG; OPGET; OPDONE | V | `base/grincr.f:453-458`, `492-497`. |
| 8 | 8386 | FIXDG: species or group (0 all), lower ≤ DBH < upper, negative multiplier and lower limit 0, upper ≤ 0 → 999, tripled records; FIXHTG same test, limits not changed | V | `base/grincr.f:459-490`, `499-531`. |

###### 4.2.1.2.3 Small-tree diameter increment

Rmd lines 8392–8415. Status: *done*. The small-tree DG subsections (4.2.1.2.3.x) were written from every compiled REGENT in an earlier rewrite and are covered by 327 `smdg-*` facts (all hold). Numeric check: the real `regent.f` diameter statements of each variant except HI, 1,120 random trees per variant, 0 mismatches (`OpenQuestions.md:316`). Rows below were checked afresh.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8394 | Except OP, PN and WC, the increment is the difference of two diameters of a height-diameter relation at H and H + HTG | V | Facts `smdg-*`; numeric check. |
| 2 | 8396 | Step 1: HK ≤ 4.5 (or < 4.5) gives DG 0 and DBH + 0.001·HK | V | `cs/regent.f:292-294` (≤), `wc/regent.f:315-317` (<), `ie/regent.f:881-883`. |
| 3 | 8397 | Step 2: (D1 − D0)·BARK·XRDGRO; 0.2·HTG·BARK·XRDGRO when a diameter is negative | V | `ie/regent.f:958`. |
| 4 | 8398–8400 | Steps 3–5 | V | Facts; see the rows of {4.2.1.2.3.1} below. |
| 5 | 8404–8415 | {4.2.1.2.3.1}: DDS = G(2·BARK·D + G)·SCALE2, SCALE2 = YR/FNT; FNT = FINT, IFINTH, or FINT − 5 for the establishment call when FINT > 5; KT, EM and BC name it SCALE = YR/FINT | V | `ca/regent.f:124-133`; `kt/regent.f:220`, `em/regent.f:218`, `canada/bc/regent.f:1142`. |

###### 4.2.1.2.3.1 Forms of the equation and where each is used

Rmd lines 8416–8502. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8418 | XMAX below the threshold only for BM species 2 and 5 (2.0 in) and SO species 5 (2.0 in) | V | `bm/regent.f:129-130` (XMAX 2.0 for species 2 and 5); SO from facts. |
| 2 | 8420–8502 | Threshold, combination, relation and equation of each variant and species group | V | Facts `smdg-*`; numeric check of all variants except HI. |

###### 4.2.1.2.3.2 Height-diameter relations of the small-tree model

Rmd lines 8503–8620. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.3 Averaging with the large-tree increment

Rmd lines 8621–8641. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8623–8641 | Weighted mean {4.2.1.2.3.10}; form A (DGMIN in CA/OC for 23, 50; NC 12; DGMAX in AK; 7.0 for species 17 of OP and WC; BKPT in WS) and form B ((D − 1.5)/1.5, ≤ 1) | V | `ca/regent.f:321-327`; `so/regent.f:647-649`; facts. |
| 2 | 8639 | CS, LS, NE and ON: "the weight of the small-tree increment is the weight XWT of the height increment", lower limit 0.1 | P | `cs/regent.f:248-249`, `374-376`: DGGR = DGSM·(1 − XWT) + XWT·DG, so XWT is the weight of the large-tree increment (the role of XDWT) and the small-tree weight is 1 − XWT; the 0.1 limit and XWT = 0 for D ≤ XMN or LESTB are right. |
| 3 | 8640 | OC gives XDWT = 1 to valid ORGANON trees | V | `oc/regent.f:359`. |

###### 4.2.1.2.3.4 The CS, LS, NE and ON equations

Rmd lines 8642–8666. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.5 The CA and OC equations

Rmd lines 8667–8684. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.6 The NC equations

Rmd lines 8685–8705. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.7 The SN equations

Rmd lines 8706–8725. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.8 The AK equations

Rmd lines 8726–8746. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.9 The BM equations

Rmd lines 8747–8769. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.10 The EC equations

Rmd lines 8770–8790. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.11 The CR and UT equations

Rmd lines 8791–8811. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.12 The SO equations

Rmd lines 8812–8838. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.13 The WS equations

Rmd lines 8839–8860. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.14 The SMHGDG equations of OP, PN and WC

Rmd lines 8861–8949. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 8863 | OP, PN and WC use SMHGDG for species other than 17; DGMIN 3.0 (7.0 for 17) | V | `wc/regent.f:118`, `309`; `op/regent.f:122`, `327`. |
| 2 | 8863 | "`vwc/smhgdg.f` (WC and PN, 39 species)" | P | 39 species is right (MAXSP 39), but OP also compiles `vwc/smhgdg.f` (`bin/FVSop_sourceList.txt:87`), as the section title implies. |
| 3 | 8865–8876 | DGS {21}; RELHT ≤ 1.5; WC species 16 SI = 5.21486 + 0.66486·SITEAR; BOOST {22} | V | `vwc/smhgdg.f:244-270`. |
| 4 | 8874 | "AVHT … (5/FINT)·AVH + ((FINT − 5)/FINT)·ATAVH, where ATAVH is the average height at the end of the cycle" | X | ATAVH is the average height after thinning at the start of the cycle (`common/PLOT.F77:53`; set only at `base/grincr.f:318`, after CUTS and DENSE). The REGENT paragraph of 4.2.1.2.2.1 states it correctly (start of cycle after thinning). |
| 5 | 8877–8949 | HG5, DG5 and the species 17 statements | V | Facts `smdg-*`; numeric check. |

###### 4.2.1.2.3.15 The variants with 5-year sub-cycles

Rmd lines 8950–9043. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.3.16 The diameter at the end of each period

Rmd lines 9044–9064. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smdg-*` and the numeric check of the REGENT diameter statements (all variants except HI, 1,120 trees each, 0 mismatches; IE, EM, CI and TT matched with a constant BARK, and their differences with the real BRATIO are the stale-BARK cases recorded in `OpenQuestions.md`; LESTB branches not run; `OpenQuestions.md:316`). |

###### 4.2.1.2.4 Small-tree height increment

Rmd lines 9065–9068. Status: *done*. The small-tree height subsections (4.2.1.2.4.x) were written from every compiled REGENT in an earlier rewrite; 245 `smht-*` facts hold and the numeric check of every variant's height statements had 0 mismatches (`OpenQuestions.md:353`).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9067 | Pointer to the subsections | D | Document structure. |

###### 4.2.1.2.4.1 Forms of the equation and where each is used

Rmd lines 9069–9130. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9073–9125 | Form map of the small-tree height increment | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |
| 2 | 9127 | PN compiles `wc/regent.f`; OC compiles `ca/smhtgf.f` | V | `bin/FVSpn_sourceList.txt:93`; `bin/FVSoc_sourceList.txt:82`. |

###### 4.2.1.2.4.2 The common steps

Rmd lines 9131–9181. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9133 | Species loop over records below XMAX; XRHGRO, XRDGRO, CON, scale; crown ratio of new records | V | Facts `smht-*`. |
| 2 | 9135–9141 | SCALE = FNT/REGYR {1}; REGYR by variant; SO 5 years for species 9 and 27; WS 10 for 21 and 41 | V | `so/regent.f:252-257`; `ws/regent.f:266-271`; `DATA REGYR` of each REGENT (see 4.2.1.2.2). |
| 3 | 9143 | FINT ≤ 5 in the establishment call: LSKIPH, HTG 0; inventory records skipped | V | `cs/regent.f:116-124`, `181-184`, `164-165`; `ca/regent.f:124-131`. |
| 4 | 9145–9151 | CR of new records {2}: 0.89722 − 0.0000461·PCCF + 0.07985·RAN, 0.20 to 0.90 | V | `cs/regent.f:169-173`; `ca/regent.f:167-171`. |
| 5 | 9154–9181 | HTGR {3}: (HTGR0 + a·ZZRAN)·XRHGRO·SCALE·m; ZZRAN redrawn above 0.5 or below −2.0, 0 when DGSD < 1; (a, m, min) by variant | V | `bm/regent.f:354-359`; other variants from facts. |

###### 4.2.1.2.4.3 The CS, LS, NE, ON and SN equations

Rmd lines 9182–9229. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.4 The AK equations

Rmd lines 9230–9261. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.5 The NC equations

Rmd lines 9262–9298. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.6 The SMHTGF equations of BM, EC, SO, CA, OC and WS

Rmd lines 9299–9459. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.7 The potential growth, density and vigor equations

Rmd lines 9460–9540. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.8 The SMHGDG height statements of OP, PN and WC

Rmd lines 9541–9572. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

###### 4.2.1.2.4.9 The variants with 5-year sub-cycles

Rmd lines 9573–9738. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Facts `smht-*` (245) and the numeric check of the REGENT height statements (the REGENT of each of the 25 variants, 840 or 980 random trees each, 0 mismatches; the establishment-model (LESTB) branches were not run; `OpenQuestions.md:353`). |

##### 4.2.1.3 Diameter increment through the projection cycle

Rmd lines 9739–9837. Status: *done*. The table was followed through `ie/dgdriv.f`, `ie/regent.f`, `base/grincr.f`, `base/gradd.f`, `base/update.f` and `ie/vols.f`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9741 | DG is inside bark; DBH outside bark at all times; BRATIO converts | V | `base/update.f:115`. |
| 2 | 9808 | Steps 1–3: DGDRIV, REGENT, FIXDG | V | `base/grincr.f:437`, `449`, `453-490`. |
| 3 | 9808 | Step 4: FFERT recomputes DG on the DDS scale for fertilizer | V | `base/grincr.f:564` (after MORTS at `535`); `base/ffert.f:8`, `40-41`. |
| 4 | 9808 | Step 5: MPBCUP and DFBDRV before the scaling; comment "DG MUST BE ON A YR-PERIOD BASIS FOR MPBMOD" | V | `base/gradd.f:58-74`. |
| 5 | 9808 | Step 6: GRADD scaling DDS·FINT/YR when FINT ≠ YR; DG ≤ 0 set to 0 | V | `base/gradd.f:77-91`. |
| 6 | 9808 | Step 7: MISTOE, TMCOUP after the scaling; TMCOUP subtracts DGLOSS | V | `base/gradd.f:96`, `103`; `dftm/tmcoup.f:784-786`. |
| 7 | 9808 | Step 8: stop point 5 | V | `base/gradd.f:170`. |
| 8 | 9808 | Steps 9–10: UPDATE calls VOLS at D = DBH + DG/BARK, then DBH = DBH + DG/BRATIO with HT already updated | V | `base/update.f:65` (HT), `108` (VOLS), `115`; `ie/vols.f:150-151`. |
| 9 | 9808 | Step 11: DG copied to WK1 in the next cycle | V | `ie/dgdriv.f:142`. |
| 10 | 9830 | DGSCOR is not called in any REGENT | V | No `CALL DGSCOR` in any `regent.f` (it is called by DGDRIV). |
| 11 | 9832 | YR is 10 years, 5 in NC, OC, OP and SN; set in BLKDAT | V | `DATA YR` of the blkdat files; facts. |

#### 4.2.2 Growth auxiliary subroutines

Rmd lines 9838–9863. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9840 | DBCHK | V | `ie/regent.f:182`. |
| 2 | 9842 | DGBND is called by REGENT | V | Every compiled `regent.f` calls DGBND (24 files incl. `hi`); DGDRIV also calls it (`ie/dgdriv.f:243`). |
| 3 | 9844 | DUBSCR called by REGENT in IE, KT, EM and BC when the end diameter reaches 3.0 in (2 cm in BC V3); IE, EM and BC only when the tree has no crown ratio | V | `ie/regent.f:1008-1009`, `em/regent.f:1037-1038`, `kt/regent.f:626` (no ICRK test), `canada/bc/regent.f:1652-1664` (XCRIT 3.0 or 2.0·CMtoIN); no other REGENT calls DUBSCR. |
| 4 | 9846–9852 | MULTS used by DGDRIV (MANAGED, BAIMULT), HTGF (HTGMULT, code 2), REGENT (REGHMULT, REGDMULT) | V | `ie/dgdriv.f:122`, `152`; `ak/htgf.f:222`; `ie/regent.f:232-233`. |
| 5 | 9854–9858 | OPFIND, OPGET, OPDONE | V | `base/grincr.f:453-458`. |
| 6 | 9860 | CLGMULT is a subroutine of the climate extension or an entry of EXCLIM returning 1.0 | V | `base/exclim.f:103-105`. |
| 7 | 9862 | fvsGetRestartCode, getAmStopping, fvsGetRtnCode and fvsStopPoint are in the CMDLINE source | V | `base/cmdline.f:255`, `386`, `400`, `480` (getAmStopping is an ENTRY). |

### 4.3 Mortality

Rmd lines 9864–9867. Status: *done*. The mortality subsections were written from the code in an earlier rewrite; 105 `mort-eq-*` facts and 31 other `mort-*` facts hold. Numeric checks with 0 mismatches (`OpenQuestions.md:414`): Prognosis-type MORTS of IE, CI and KT (5,831 values); SDI-based MORTS with VARMRT-type routine and MSBMRT for CA, SN, NC, BM, CR, EC, SO, UT, WS, CS, LS and NE (43,955 values); survival MORTS of AK, WC, PN and OP (10,293 values); the 13 distribution files (19,429), ON VARMRT (1,562), MSBMRT (4,401). Not run: MORTS of EM, TT, OC, ON and BC, FIXMORT, MORTMSB inside MORTS, CLMORTS.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9866 | Four kinds: Prognosis-type, SDI-based, individual tree survival (AK; PN, WC, OP), ORGANON; EM and TT combine two | V | Table of 4.3.1.1 below. |
| 2 | 9866 | TWIGS mortality replaced by SDI-based in LS, CS and NE | V | `vls/morts.f` calls VARMRT (SDI-based) in CS, LS and NE. |
| 3 | 9866 | General description in section 7.3 of the EFVS Guide (Dixon 2002); ORGANON in the overview documents | N | External documents. |

#### 4.3.1 Mortality subroutines

Rmd lines 9868–9912. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9870 | Mortality predicted for the cycle using the growth of the cycle | V | MORTS is called after DGDRIV, HTGF and REGENT (`base/grincr.f:437-449`, `535`). |
| 2 | 9872 | MORTS stores the trees that die in WK2; PROB not changed; UPDATE subtracts | V | `base/update.f:71-76`. |
| 3 | 9872 | DG at the call is inside bark on the YR basis (5 in SN, NC, OC, OP); GRADD scales later | V | `base/gradd.f:77-91`. |
| 4 | 9874–9912 | Variable table | V | Names as in the code (RZ, RIP, RIPP, PMSDIL 0.55, PMSDIU 0.85 from facts). |

##### 4.3.1.1 Mortality models by variant

Rmd lines 9913–9956. Status: *done*. Checked against every compiled MORTS file in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9915 | Table: MORTS file of each variant | V | Source lists: `vls/morts.f` in CS, LS, NE; `vwc/morts.f` in PN and WC; the others their own. |
| 2 | 9915 | Table: distribution subroutine (BMTMRT, VARMRT, NWCMRT, SCOMRT, TTMRT, UTMRT, none) | V | `CALL` statements of each compiled MORTS match every row. |
| 3 | 9915 | Table: CLMORTS Yes in AK, BC, BM, CA, CI, CR, EC, EM, IE, KT, NC, OC, OP, PN, SO, TT, UT, WC, WS; No in CS, LS, NE, ON, SN | V | `CALL CLMORTS` count per compiled MORTS; AK compiles `base/exclim.f`. |
| 4 | 9915 | Table: MORTMULT application and equation numbers | V | Facts `mort-eq-*`; numeric checks. |
| 5 | 9917 | SEAMRT is compiled in AK but not called | V | `bin/FVSak_sourceList.txt` lists `ak/seamrt.f`; no `CALL SEAMRT` anywhere. |
| 6 | 9954 | OC uses CA's VARMRT; PN uses WC's MORTS; CS, LS, NE share one MORTS and have own VARMRT; ON VARMRT has a fourth argument; CLMORTS stub in EXCLIM | V | `bin/FVSoc_sourceList.txt` (`../ca/varmrt.f`); `cs`, `ls`, `ne/varmrt.f`; `base/exclim.f`. |

##### 4.3.1.2 Steps common to the models

Rmd lines 9957–9990. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9959 | DBCHK; MORTMULT via OPFIND/OPGET/OPDONE into XMMULT, XMDIA1, XMDIA2; PMSDIL/PMSDIU above 1.0 divided by 100 | V | `ie/morts.f:155-184`. |
| 2 | 9961 | SDICAL gives SDIMAX as the BA-weighted mean of the species SDIDEF and sets BAMAX = 0.5454154·SDIMAX·PMSDIU when none entered; otherwise SDIMAX = BAMAX/(0.5454154·PMSDIU) {4.3.1.1} | V | `vbase/sdical.f:196-202`. |
| 3 | 9972–9988 | MORTMULT multiplier X for D1 ≤ D < D2; protection of the best trees (AK, BC, CI, EM, IE, KT, OP, PN, TT, WC) with XCHECK {4.3.1.2} | V | `ie/morts.f:244-247`, `298-310`; IESTAT appears in the MORTS of exactly those ten variants (and HI). |

##### 4.3.1.3 Prognosis-type mortality model

Rmd lines 9991–9994. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9993 | Prognosis-type model used in CI, IE, KT, BC, EM (non-SDI species), TT (PP) | V | Table of 4.3.1.1. |

###### 4.3.1.3.1 The approach to the maximum basal area

Rmd lines 9995–10021. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 9997–10021 | DQ10, ΔBA, BA10, TB, TTB ≤ 0.9999, Rb = 1 − (1 − TTB)^0.1 {4.3.1.3}; sums over all records | V | `ie/morts.f:199-217`; numeric check (IE, CI, KT). |

###### 4.3.1.3.2 The individual rate

Rmd lines 10022–10093. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches for IE, CI and KT; facts `mort-eq-*`. |

###### 4.3.1.3.3 The combination and the trees that die

Rmd lines 10094–10156. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches for IE, CI and KT; facts `mort-eq-*`. |

###### 4.3.1.3.4 The rate of BC outside the V2 zones

Rmd lines 10157–10205. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | BC rate outside the V2 zones | V | Facts `mort-eq-*` (BC MORTS was read, not run). |

##### 4.3.1.4 SDI-based mortality model

Rmd lines 10206–10209. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10208 | SDI-based model: stand trees that die from the density trajectory, distributed to records, iterated to convergence | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches (SDI-based MORTS of 12 variants). |

###### 4.3.1.4.1 The stand before and after the cycle

Rmd lines 10210–10230. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10212–10230 | DIA0 and D10 (Zeide when LZEIDE); YR_m 5 in NC, OC and SN; D_lim DBHSDI or DBHZEIDE/DBHSTAGE; T < 1 no mortality; T ≤ 35000 | V | `ca/morts.f:203-206`, `nc/morts.f:199`; Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches. |

###### 4.3.1.4.2 The trajectory of the stand and the trees remaining

Rmd lines 10231–10296. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.3 The rate of each tree record

Rmd lines 10297–10328. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.4 Distribution of the trees that die and the iteration on D10

Rmd lines 10329–10354. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Equations and statements of the subsection | V | Numeric check (`OpenQuestions.md:414`): real MORTS and distribution files run against ports, 0 mismatches; facts `mort-eq-*`. |

###### 4.3.1.4.5 The maximum SDI line of ON

Rmd lines 10355–10374. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | ON maximum SDI line | V | ON VARMRT run (1,562 values); ON MORTS read with facts. `OpenQuestions.md` records TPHMAX = 35000·HAtoACR (about 70 percent unintended). |

###### 4.3.1.4.6 The distribution subroutines

Rmd lines 10375–10469. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Distribution subroutines (BMTMRT, VARMRT, NWCMRT, SCOMRT, TTMRT, UTMRT) | V | 13 distribution files run alone, 19,429 values, 0 mismatches. |

##### 4.3.1.5 Individual tree survival models

Rmd lines 10470–10473. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10472 | Individual tree survival models: AK, WC, PN, OP | V | Table of 4.3.1.1. |

###### 4.3.1.5.1 The model of AK

Rmd lines 10474–10511. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | AK model | V | Survival MORTS of AK run, 2,493 values, 0 mismatches. |

###### 4.3.1.5.2 The models of WC, PN and OP

Rmd lines 10512–10657. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10514 | Six forms by MORTMAP, coefficients BM0–BM5; WC and PN compile `vwc/morts.f`; OP the same forms with a different DF treatment | V | Source lists; survival MORTS of WC, PN and OP run, 2,600 values each, 0 mismatches. |
| 2 | 10518–10657 | Equations of the forms, SI of DF Curtis to King in WC, CRADJ | V | Facts `mort-eq-*`; `vwc/morts.f:328-364`. |

##### 4.3.1.6 Steps after the mortality of the tree records

Rmd lines 10658–10661. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10660 | SDI-based variants: mature stand boundary, size cap, BA check, climate and user mortality; others: size cap and SDIMAX < 5 in the loop; FIXMORT in all | V | Facts; numeric checks (size cap and SDIMAX < 5 in the Prognosis and SDI runs). |

###### 4.3.1.6.1 The mature stand boundary (SDI-based variants)

Rmd lines 10662–10741. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10664–10741 | MORTMSB fields, defaults and limits; MSBMRT | V | MSBMRT run alone (4,401 values); the keyword table from `vbase/initre.f` (facts `gmm-mortmsb-*`, 14). MORTMSB inside MORTS not run. |

###### 4.3.1.6.2 The size cap

Rmd lines 10742–10757. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10744–10757 | Size cap: G = (DG/BARK)(FINT/YR_m); WKI ≥ P·SIZCAP2·FINT/YR_m when D + G ≥ SIZCAP1 and SIZCAP3 ≠ 1; WKI ≤ P | V | `ie/morts.f:324-333`; numeric checks. |
| 2 | 10755 | In AK, WC, PN and OP the bark ratio uses IS, the species left by the first loop | V | `ak/morts.f:345`, `vwc/morts.f:432`, `op/morts.f:481` (`BRATIO(IS,…)`); `ie/morts.f:324` (`BRATIO(ISPC,…)`). |
| 3 | 10756 | WKI = P when SDIMAX < 5 in the loop models | V | `ie/morts.f:338-340`. |

###### 4.3.1.6.3 The check of the basal area (SDI-based variants)

Rmd lines 10758–10771. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10760–10771 | BA check: BANEW − BAMAX > 1, proportional increase, up to 100 times; not in Prognosis, survival, or OC with ORGANON | V | `ca/morts.f:694-761`; numeric check (SDI-based runs include the BA check). |

###### 4.3.1.6.4 Climate and user mortality

Rmd lines 10772–10808. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10774–10808 | CLMORTS; FIXMORT types, proportion limits, diameter defaults 0 and 999, concentration codes 1, 10, 11, 20, 21 | V | `vbase/initre.f:3061-3067`, `ie/morts.f:384-394`, `440-647`; facts only (FIXMORT not run). |

###### 4.3.1.6.5 ORGANON variants

Rmd lines 10809–10824. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10811–10824 | OC and OP: ΣMORTEXP > 0 and LORGANON gives WK2 = MORTEXP·FINT/5; MORTMULT not applied; UPDATE limits to PROB; otherwise SDI-based (OC) or survival (OP) | V | `oc/morts.f:463-467`; `base/update.f:72-76`; facts. |

#### 4.3.2 Mortality auxiliary subroutines

Rmd lines 10825–10836. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10827 | DBCHK | V | `ie/morts.f`. |
| 2 | 10829–10829 | MULTS is used by MORTS to retrieve MORTMULT multipliers | X | MORTS does not call MULTS; it reads MORTMULT with OPFIND, OPGET and OPDONE (`ie/morts.f:155-172`), as 4.3.1.2 says. No compiled `morts.f` contains `CALL MULTS`; MULTS has a MORTMULT kind (4, activity 94; `base/mults.f:24`, `36`) that MORTS does not use (MORTS's own MYACTS is 94, 97; `ie/morts.f:88`). |
| 3 | 10831–10835 | OPFIND, OPGET, OPDONE for growth or mortality activities | V | `ie/morts.f:155-160`. |

### 4.4 Record tripling and final adjustments

Rmd lines 10837–10840. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10839 | After growth and mortality: tripling and fertilizer | V | `base/grincr.f:535-564`. |

#### 4.4.1 Record tripling

Rmd lines 10841–10981. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10843–10847 | LTRIP = ICYC ≤ ICL4 and ITRN ≤ MAXTRE/3 and not NOTRIP {4.4.1.1}, every cycle | V | `base/grincr.f:74`. |
| 2 | 10851 | ICL4 default 2, 0 in OC and OP; NUMTRIP sets it | V | `ICL4 =` in the `grinit.f` of each variant (0 only in `oc/grinit.f`, `op/grinit.f`); `vbase/initre.f:2739-2745`. |
| 3 | 10852 | MAXTRE "3000 in the variants whose limits were checked", so the limit on ITRN is 1000 | P | MAXTRE is 3000 in 22 variants, but 4000 in BC (`canada/bc/PRGPRM.F77:9`, limit 1333) and 6000 in ON (`canada/on/PRGPRM.F77:10`, limit 2000) (and 6000 in HI). |
| 4 | 10853 | NOTRIP after NOTRIPLE or after COMCUP compresses (only when ITARG < ITRN); the COMPRESS statement is commented out | V | `base/comcup.f:97`, `126`; `vbase/initre.f:3814`, `2452-2457`. |
| 5 | 10855 | RDTRP with IRRTRE 1500, limit 500 | V | `rd/RDPARM.F77:14` (1500; `rd/RDPARMCA.F77` has 500 but no source list compiles it); `rd/rdtrp.f:42`. |
| 6 | 10857 | Sequence: growth, FIXDG/FIXHTG, MORTS, TRIPLE, ITRN × 3, REASS, IREC1 × 3, FFERT last | V | `base/grincr.f:437-564`. |
| 7 | 10859 | NOTRIPLE and NUMTRIP actions; bare ground ITRN 0 in cycle 1 | V | `vbase/initre.f:2452-2457`, `2739-2745`; `base/grincr.f:540`. |
| 8 | 10861–10881 | Growth of the three records; FU 1.271, FM −0.14228, FL −1.549; 60/25/15 percent | V | `ie/dgdriv.f:687-689`; `base/triple.f:42`, `121`, `130`. |
| 9 | 10889–10911 | TRIPLE indexes ITFN = ITRN + 2I − 1 and + 2 {4.4.1.2}; PROB split {4.4.1.3} | V | `base/triple.f`. |

##### 4.4.1.1 ORGANON tripling (OC and OP)

Rmd lines 10982–11023. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 10984 | ORGANON tripling flag INDS(5); default 0 in OC and OP; no other assignment | V | `common/ORGANON.F77:134`; `organon/execute2.f:104-106`; `oc/grinit.f:360`, `op/grinit.f:358` are the only `INDS(5) =` statements. |
| 2 | 10986–11023 | GROW tripling modes, one-third split, DG and HG residual equations {4.4.1.4}, {4.4.1.5} | V | Facts `orgx-*`/`orgw-*` (ORGANON chapter checks); not run here. |

#### 4.4.2 Fertilizer effects

Rmd lines 11024–11137. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11026 | GRINCR calls FFERT; stub in BC and ON | V | `base/grincr.f:564`; BC and ON compile only `base/exfert.f` (ENTRY FFERT at `38`). |
| 2 | 11028 | Effect starts at the start of the cycle where found, lasts 10 years; IFSTRT, IFFIN, IFLEN {4.4.1.6} | V | `base/ffert.f:75`, `97-102`. |
| 3 | 11041–11086 | RDDS = min(2.6, exp(0.1108 ln DBH + 0.003004 BAL/ln(DBH + 1))); DDSIT and DG {4.4.1.8}; RHT 1.1626 for HTG | V | `base/ffert.f:154-165`. |
| 4 | 11128 | FFERT is called after MORTS | V | `base/grincr.f:535`, `564`. |

#### 4.4.3 Record tripling and fertilizer auxiliary subroutines

Rmd lines 11138–11155. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11140–11146 | DBCHK, OPFIND, OPGET, OPDONE | V | `base/ffert.f:50`, `63`, `73`. |
| 2 | 11148 | OPDEL1 deletes the fertilizer activities of a cycle other than the last | V | `base/ffert.f:87`. |
| 3 | 11150 | RCDSET with code 1 after each warning | V | `base/ffert.f:107`, `121`, `133`. |
| 4 | 11152–11154 | SVTRIP, ORGTRIP, MISGET, MISPUT, RDTRIP, BRTRIP, BMTRIP, FMTRIP, and the entry point RDTRP | V | Calls in `base/triple.f`; RDTRP is called from GRINCR (`base/grincr.f:223`); it is a subroutine in `rd/rdtrp.f` and an entry of `base/exrd.f:76` when the root disease model is absent. |

### 4.5 Disturbance effects and dynamics

Rmd lines 11156–11159. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11158 | Disturbance agents; base keywords; stop/restart and the shared library | V | Descriptive; the keyword and API parts are checked in 4.5.1 and chapter 15. |

#### 4.5.1 Disturbance effects subroutines

Rmd lines 11160–11243. Status: *done*. Checked in `base/gradd.f` and `base/htgstp.f`; facts `gmm-*` (56) also cover HTGSTP.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11162 | GRADD calls MPBCUP, DFBWIN/DFBDRV, MISTOE, TMCOUP, BWECUP, FMMAIN, FMKILL (again after BRTREG and RDTREG), BRTREG, RDTREG | V | `base/gradd.f:66-135`. |
| 2 | 11164 | HTGSTP processes activities 110 and 111; FIXHTG (99) processed in GRINCR | V | `base/htgstp.f:29`; `base/grincr.f:55`, `492-519`; GRADD calls HTGSTP at `base/gradd.f:158`. |
| 3 | 11166 | Fields; candidate HT1 < H ≤ HT2; PRB test; PKIL ≤ 0 not affected; AVEPRB blank 1.0 for HTGSTOP | V | `base/htgstp.f:95`, `100`, `110-111`. |
| 4 | 11168–11178 | HTGSTOP: HTG × min(1, PKIL); ABIRTH = 0 | V | `base/htgstp.f:115-122`. |
| 5 | 11180–11198 | TOPKILL: PKIL ≤ 0.8, TOPK, TOPH, ITRC2 {4.5.1.2}; three cases; 25 ft, 6 in, DTK 4.0 in; IMC = 3 | V | `base/htgstp.f:124`, `150`, `163`, `173`. |
| 6 | 11200–11216 | Form factor {4.5.1.3}: AF0 = CFV/(0.00545415 D² H); AF coefficients 0.44244, 0.99167, 1.43237, 1.68581, 0.13611; DTK | V | `base/htgstp.f:158-163`. |
| 7 | 11218–11227 | Crown ratio {4.5.1.4}: −max(5, nint(100((ICR/100)H − H + TOPH)/TOPH)); skipped when ICR < 0; IMC 1 → 2 | V | `base/htgstp.f:182-195`. |

#### 4.5.2 Disturbance effects auxiliary subroutines

Rmd lines 11244–11255. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11246–11250 | OPFIND, OPGET, OPDONE called by HTGSTP | V | `base/htgstp.f`. |
| 2 | 11252 | OPSTUS called by GRADD to check the SIMFIRE activity without changing its status | V | `base/gradd.f:151` (`OPSTUS (2506,…)`). |
| 3 | 11254 | fvsGetRestartCode etc. in CMDLINE | V | `base/cmdline.f:255`, `386`, `400`, `480`. |

### 4.6 Updating the tree descriptions

Rmd lines 11256–11259. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11258 | Next tasks: update tree descriptions, resort, density, cover | V | `base/gradd.f:180-200`. |

#### 4.6.1 Tree description update subroutines

Rmd lines 11260–11284. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11262 | GRADD calls SVMORT, which treats dead trees as standing snags and calls SVRMOV; stop point 5 right after | V | `base/gradd.f:164`, `170`; `base/svmort.f:29`, `127`, `134`. |
| 2 | 11264–11270 | UPDATE order: HT + HTG and NORMHT + 100·HTG; WKI = min(WK2, PROB), PROB reduced, WK6 = WKI·CFV/FINT into SPCMO; VOLS at D = DBH + DG/BARK; DBH updated last | V | `base/update.f:65-77`, `108`, `115`; `ie/vols.f:150-151`. |
| 3 | 11274 | UPDATE calls PCTILE, DIST and COMP for mortality volume | V | `base/update.f:93`, `98`, `102`. |
| 4 | 11278 | GRADD calls RDPSRT, DENSE | V | `base/gradd.f:186`, `192`. |
| 5 | 11280 | CVGO, CVBROW, subroutines or entries of EXCOV | V | `base/gradd.f:197`, `200`. |
| 6 | 11282 | GRADD updates ABIRTH; stop point 6 before establishment | V | `base/gradd.f:202-205`. |

#### 4.6.2 Tree description update auxiliary subroutines

Rmd lines 11285–11302. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11287 | DBCHK; ECVOL for the economics post-processor | V | — |
| 2 | 11291 | VOLS calls VOLKEY first; METHC/METHB default 6, ON 8; SITSET changes 999 to 6 | V | `ie/vols.f:105`; `canada/on/grinit.f:148-149`; `ie/sitset.f:108-111`. |
| 3 | 11292–11294 | Methods 6, 10 (5 in CS, LS, NE) call NATCRS; 8 calls OCFVOL/OBFVOL; others CFVOL/BFVOL | V | `ie/vols.f:177-188`, `366-381`. |
| 4 | 11296 | Board feet from the same NATCRS call when METHB 5, 6 or 9 and METHC 6 or 10; CFTOPK not called for NSVB or FIAVBC | V | `ie/vols.f:366-371`, `190-193`. |
| 5 | 11296 | "Entry point GETEQN of FVSVOL is used by subroutine NATCRZ to return the volume equation numbers … for the National Cruise Program post-processor" | P | `vbase/natcrz.f` is the only caller of GETEQN (`vvolume/fvsvol.f:631`), but `vbase/natcrz.f` is in no source list and the compiled NATCRZ (`canada/bc/natcrz.f` in BC and ON) is never called (see 3.1.1 row 14, 3.7.1 row 7). |
| 6 | 11298 | VOLKEY processes MCDEFECT, BFDEFECT, VOLUME, BFVOLUME; MCDEFECT and VOLUME no effect after FIAVBC | V | Facts `vol-*` (55). |
| 7 | 11300 | Stop-point routines in CMDLINE | V | `base/cmdline.f`. |

### 4.7 National Scale Volume and Biomass (NSVB) estimation

Rmd lines 11303–11307. Status: *done*. NVEL routines were checked in the submodule clone at the pinned commit 38548071 (`.gitmodules`; `git submodule status` shows it uninitialized in the repository).

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11305 | NSVB equations in NVEL (git submodule `volume/NVEL`, FMSC-Measurements/VolumeLibrary); NVBC in `nsvb.f`; used only after FIAVBC | V | `.gitmodules`; NVEL `nsvb.f`; `ie/vols.f:190` (LFIANVB). |
| 2 | 11305 | Westfall and others (2023) | N | External reference. Changed to 2024 and added to Literature Cited on 2026-12-17 from Dixon (2002, section 5.3.1.3, p. 104, and its Literature Cited); the year 2024 and the DOI were confirmed on 2026-12-17 from the Crossref record of the DOI (OpenQuestions.md section 4); the page count is left out. |

#### 4.7.1 The FIAVBC keyword record

Rmd lines 11308–11323. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11310–11323 | First FIAVBC: LFIANVB true, METHC 10, CFLA0/CFLA1/CFDEFT none, merchantability 0; field 1 0/1 (CFCTYPE I/F), other values error; field 2 disabled (error) | V | `vbase/initre.f` option FIAVBC (label 14700 onward). |
| 2 | 11323 | Cubic records MCFDLN, MCDEFECT, VOLUME, VOLEQNUM, DEFECT cubic part have no effect after FIAVBC | V | `vbase/initre.f:1453`, `1483`, `1512`, `1790` (messages); facts `vol-*`. |

#### 4.7.2 Selection of the equation

Rmd lines 11324–11329. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11326 | SITSET of each variant calls NVB_REGION_CHECK and NVBEQDEF | P | Every compiled SITSET calls them except BC and ON (`canada/bc`, `canada/on` SITSET: no call). Text corrected on 2026-12-17 to every variant except BC and ON. |
| 2 | 11326 | 19 divisions; last digit set to 0; others `0000` with a warning | V | `fiavbc/nvb_region_check.f:13-30` (the routine is in the repository's `fiavbc/`, not NVEL). |
| 3 | 11328 | VEQNNC = NVB + division + species; `P` in position 11 for 111 and 131 in `0000` or `0230`; 16 woodland species with regional equations, warning when ISTATE 0 | V | `fiavbc/nvbeqdef.f:17-67`; the `P` also requires ISTDORG = 1 (managed plantation), as the text says. |

#### 4.7.3 Call sequence

Rmd lines 11330–11337. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11332 | VOLS calls NATCRS for methods 6 or 10; FVSVOL calls VOLINITNVB, which calls NVBC for `NVB` names; ITRUNC for broken tops | V | `ie/vols.f:177-180`; NVEL clone. |
| 2 | 11336 | No NVBC for a tree without height (Jenkins); woodland species separate | V | NVEL clone (read). |

#### 4.7.4 Calculation in subroutine NVBC

Rmd lines 11338–11407. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11340–11394 | NVBC steps 1–9; cords VOL(4)/90 (79 in regions 3, 8, 9) | V | NVEL `nsvb.f:606-608`; other steps read in the clone. |
| 2 | 11396 | Live tree decay 0; dead with no decay code uses 3 | V | NVEL `nsvb.f:166`, `238`. |
| 3 | 11398–11406 | Decay table: bark and branch remaining, density and carbon by softwood/hardwood | V | NVEL `nsvb.f:239-256` and SUBROUTINE DecayDenProp (all 30 values match). |

#### 4.7.5 Use of the results in FVS

Rmd lines 11408–11421. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11410–11415 | ABVGRD_BIO element 1, ABVGRD_CARB 15, FOLI_CARB 13 × 0.5, MERCH_BIO 6 + 8 at or above DBHMIN, CUBSAW_BIO 6 | V | `ie/vols.f:211-254`. |
| 2 | 11417 | GRADD percentile arrays; CUTS; FIAVBC tables | V | Facts `vol-*`; not reread. |
| 3 | 11419 | MINHARV field 5 accepted in all variants with FIAVBC, otherwise only CS, LS, NE, SN; FVS53 | V | `vbase/cuts.f:409-417`. |

### 4.8 Regeneration establishment

Rmd lines 11422–11425. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11424 | Establishment extension in all variants; climate; EFVS section 5.4; chapter 10 | V | Every source list compiles an establishment version (chapter 10, facts `reg-*`); EFVS reference N. |

### 4.9 Computing crown ratio change and crown width

Rmd lines 11426–11429. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11428 | Crown ratio and crown width are the last attributes of the cycle | V | `base/gradd.f:250` (CROWN), `254` (CWIDTH), after UPDATE at `180`. |
| 2 | 11428 | Change limited to 1 percent of the crown ratio per year, AK increase 3 percent per year; CRMAX limit in most variants | V | `ie/crown.f:532-536`; `ak/crown.f:321-323`. |

#### 4.9.1 Crown ratio change

Rmd lines 11430–11737. Status: *done*. Checked in `ie/crown.f`, `ak/crown.f`, `ut/crown.f`, `ws/crown.f`, `bm/crown.f`; the crown models were not run numerically; the open items of the earlier review are in `OpenQuestions.md` ("Crown ratio change and crown width").

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11432 | CROWN called after UPDATE; DBH and HT end-of-cycle, DG and HTG still the increments | V | `base/gradd.f:180`, `250`. |
| 2 | 11451 | Step 1: negative ICR (set by HTGSTP, FFE, budworm, tussock moth) has its sign changed and nothing else | V | `ie/crown.f:382`. |
| 3 | 11454 | Step 3: CHG limited by PDIFPY ±0.01 {4.9.1.1}; AK +0.03 | V | `ie/crown.f:532-536`; `ak/crown.f:321-323`. |
| 4 | 11455 | Step 4: "If DLOW is not more than DBH(i) and DBH(i) is not more than DHI", ICR + CHG·CRNMLT | P | Most CROWN files test `DBH .LE. DHI` (AK, BM, CA, CI, CR, CS, EC, …), but IE and EM test `DBH .LT. DHI` (`ie/crown.f:540`, `em/crown.f:458`, `467`), so in those two the upper limit is exclusive. |
| 5 | 11456–11457 | Steps 5–6: CRMAX {4.9.1.2}; ICRI < 10 with CRNMLT 1 set to CRMAX; ≤ 95; ≥ 10 when CRNMLT 1; ≥ 1 | V | `ie/crown.f:556-568`, `615-617`; `ak/crown.f:358`, `392-394`. |
| 6 | 11476 | HT in {4.9.1.2} is the height after the update (HTG added twice) | V | `ie/crown.f:556-560` after UPDATE. |
| 7 | 11480–11521 | Weibull {4.9.1.3}; SCALE forms {4.9.1.4}: 1 − 0.00167(RELDEN − 100), 1.5 − RELSDI, 1 − 0.00333(RELDEN − 50) | V | `bm/crown.f:255`; `ws/crown.f:366`; facts. |
| 8 | 11523–11551 | SN mean crown ratio forms {4.9.1.5}; CR-type and PI/JU-type crown length {4.9.1.6}: 5.17281 + 0.32552·HF − 0.01675·BA, −0.59373 + 0.67703·HF | V | `ut/crown.f:229-231`; facts. |
| 9 | 11551–11737 | Remaining model forms and the variant table | V | Facts; earlier rewrite checks (not reread). |

#### 4.9.2 Crown width

Rmd lines 11738–11765. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11740 | CWIDTH called by GRADD after CROWN and by FVS once after CRATET; regeneration via CWCALC | V | `base/gradd.f:254`; `base/fvs.f:197`, `207`. |
| 2 | 11742–11745 | User CWEQN equation {4.9.1.10}; else CWCALC with IWHO 0; FIXCW multiplier, limit 99.9, not cumulative | V | `base/cwidth.f:152`, `177`. |
| 3 | 11762 | BC and ON use `metric/base/cwidth.f` | V | Facts `cvch-*`/source lists. |

##### 4.9.2.1 Crown width equations (subroutine CWCALC)

Rmd lines 11766–11993. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11768 | "CWCALC is compiled from four files" | P | The table lists three (`vie/cwcalc.f` 19 variants, `ls/cwcalc.f` CS/LS/NE/SN, `canada/on/cwcalc.f` ON), which match the source lists; the fourth file is `hi/cwcalc.f` (HI), whose row was removed. |
| 2 | 11770–11780 | Bounds 0.5 to 99.9 ft; MIND 5.0, OMIND 1.0 (western) and 3.0 (eastern) | V | `vie/cwcalc.f:83`, `2391-2392`; `ls/cwcalc.f:76`, `2456-2460`. |
| 3 | 11782 | Hopkins index ((100·ELEV − 5449)/100) + (LAT − 42.16)·4 + (−116.39 − LONG)·1.25 | V | `vie/cwcalc.f:865-866`. |
| 4 | 11784–11993 | Equation forms and species mappings | V | Facts; not reread. |

#### 4.9.3 Crown ratio change and crown width auxiliary subroutines

Rmd lines 11994–12005. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 11996–12004 | DBCHK, OPFIND/OPGET/OPDONE for CRNMULT and FIXCW; RANN in CROWN (Weibull at DBH 0; BACHLO dubbing in KT, EM, IE, BC) | V | `ie/crown.f:518` (BACHLO); facts. |

### 4.10 Computing stand density and relative density

Rmd lines 12006–12017. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12008–12016 | CCF, SDI (Stage, Zeide), relative density (Curtis, SILVAH NE only); references Dixon (2002), Krajicek, Reineke, Stage, Zeide, Shaw, Curtis, Marquis and Ernst | N | External references; the code side is checked in 4.10.1–4.10.6. |
| 2 | 12016 | DENSE source calls CCF by species "relative density by species" | V | `base/dense.f` comments (facts). |

#### 4.10.1 Density variables and subroutines

Rmd lines 12018–12107. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12020–12050 | Variable table and the table of where the measures are computed | V | Facts; DENSE calls MBACAL, CCFCAL, PCTILE, PTBAL (`base/dense.f:162`, `195`, `244`, `273`, `280`). |
| 2 | 12052 | GRINCR order: SILFTY, SDICAL and SDICLS (before), saving OLDTPA… ODR016, CUTS, DENSE if a thinning, saving AT values, SDICAL and SDICLS (after) | P | `base/grincr.f:232`, `240-241`, `281-286`, `292`, `311`, `316-321`, `322-323` match, but GRINCR also calls SILFTY a second time after the after-thinning SDICLS (`base/grincr.f:328`), which the list omits (SSTAGE at `248` and `345` is not a density routine). |

#### 4.10.2 Subroutine DENSE

Rmd lines 12108–12322. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12110–12130 | Stand sums {4.10.1.1}–{4.10.1.4}; DR016 over D ≥ DBHSDI; RELDEN from CCFCAL MODE 1 | V | `base/dense.f:185`, `190`, `195`, `251`. |
| 2 | 12132–12150 | Point sums {4.10.1.6}–{4.10.1.10}; PRDA with XMAXPT | V | `base/dense.f:217`. |
| 3 | 12152 | AVH from the 40 largest trees per acre | V | `base/dense.f:291-294`. |
| 4 | 12154–12170 | Backdating {4.10.1.11}–{4.10.1.12}: RAT = FINTH/FINT; RELDEN = first pass (C1), RELDM1 interpolated; BA likewise | V | `base/dense.f:255-264`. |
| 5 | 12172–12185 | PCTILE {4.10.1.13} | V | `base/dense.f:244`, `273`. |
| 6 | 12187–12200 | PTBAL: 0 in CS, LS, NE, ON; walk from largest diameter otherwise | V | `vbase/ptbal.f` (`CASE ('CS','LS','NE','ON')`); every variant compiles `vbase/ptbal.f`. |

#### 4.10.3 Crown competition factor (subroutine CCFCAL)

Rmd lines 12323–12439. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12325 | CCFCAL forms {4.10.1.16}–{4.10.1.20}; file by variant (CS, LS, NE, ON, SN use LS; OC uses CA; OP uses PN); R5CRWD, R6CRWD or CWCALC in some | V | Thirteen `ccfcal.f` files call a crown width routine; facts. |

#### 4.10.4 Stand density index (SDI)

Rmd lines 12440–12584. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12442–12451 | SDICAL {4.10.1.21}–{4.10.1.23}; CLMAXDEN; Dixon divides by 0.54542 only, the code also by TEM | V | `vbase/sdical.f:196-216`. |
| 2 | 12453–12466 | SDICLS {4.10.1.24}, {4.10.1.25}; LEAVESP excluded when JSPEC ≠ 0 | V | Facts; `vbase/cuts.f:1477`, `1488`. |
| 3 | 12468–12491 | LZEIDE defaults; SDICALC fields | V | Facts. |
| 4 | 12493–12511 | SDICHK {4.10.1.26}: CONST = SDIMAX/0.02483133; UPMAX = min(1, PMSDIU + 0.05) | V | `base/sdichk.f:68-82`; CRATET calls SDICHK (e.g. `ak/cratet.f:664`). |
| 5 | 12513–12584 | SDIDEF and BAMAX by variant; ECOCLS limits | V | Facts; not reread. |

#### 4.10.5 Relative density

Rmd lines 12585–12673. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12587–12611 | RDCLS {4.10.1.27} (Curtis/Lu), RDCLS2 and RDSLTR (SILVAH, NE) {4.10.1.28}; CCCL {4.10.1.29} with limit 86 | V | `vbase/sdical.f:465-500`; facts. |
| 2 | 12613–12617 | CCADJ: CCCOEF 1.0 by GRINIT; activity 444; UPDATECCCOEF called by SSTAGE | V | `base/sstage.f:96`; facts. |
| 3 | 12619–12631 | BRDEN, ARDEN = (BA/GROSPC)/√RMSQD, 0 when RMSQD 0; BRDEN2, ARDEN2 via RDCLS2 | V | `vbase/evtstv.f:270`, `281`, `288-292`. |
| 4 | 12633–12673 | RDSDI of FVS_Summary2 {4.10.1.32} | V | Facts (`vbase/disply.f:325-338`). |

#### 4.10.6 Diameter limit of the SDI based mortality sums

Rmd lines 12674–12693. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12676–12693 | DBHZEIDE/DBHSTAGE in AK, BM, CR, EC, EM, NC, OP, PN, SN, SO, TT, UT, WC, WS; DBHSDI in CA, OC, ON, CS, LS, NE | V | `ca/morts.f:203`, `567`; `oc/morts.f:208`, `597`; `canada/on/morts.f:255`; DBHZEIDE appears in `ak`, `vwc`, `op`, `em/morts.f`. |

#### 4.10.7 Stand density auxiliary subroutines

Rmd lines 12694–12709. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12696–12708 | DBCHK; CCFCAL (with R5CRWD, R6CRWD, CWCALC); MBACAL; PCTILE; PTBAL; CLMAXDEN by SDICAL; SDICHK | V | `base/dense.f:162-280`; `vbase/sdical.f:216`. |

### 4.11 End-Of-Cycle Updating of stand and output information

Rmd lines 12710–12713. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12712 | End-of-cycle tasks: output tables, post-processor files, stand age reset | V | `base/fvs.f:384-417`. |

#### 4.11.1 End-of-cycle updating subroutines

Rmd lines 12714–12731. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12716 | FVS calls EXTREE; INS(1..6) in CONTRL, loaded in DIST | V | `base/fvs.f:384`; `common/CONTRL.F77:26`; `base/dist.f:59`, `69`. |
| 2 | 12718 | DISPLY; after the inventory calls DBSSUMRY2 and DBSCARBBIOSUMRY; ICL6 < 0 complete | V | `base/fvs.f:390`; `vbase/disply.f:64`, `184`, `427-428`. |
| 3 | 12720–12722 | RESAGE after DISPLY; RESETAGE option 443 with one parameter, PARMS allowed | V | `base/fvs.f:396`; `vbase/initre.f:3289-3314` (OPNEWC/OPNEW with 443). |
| 4 | 12724–12728 | MISPRT, RDPR, BRPR (subroutines or EX entries); PRTRLS, DBS_FIAVBC_TRLS, FVSSTD | V | `base/fvs.f:400-417`. |
| 5 | 12730 | Not last cycle: restart code cleared, ICYC incremented, back to TREGRO; last cycle: stop point −1, ICYC + 1, ICL6 = −99 | V | `base/fvs.f:363-367`, `426-432`. |

#### 4.11.2 End-of-cycle updating auxiliary subroutines

Rmd lines 12732–12743. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12734 | FORTYP computes the FIA forest type | V | Called by DISPLY (`vbase/disply.f:219`). |
| 2 | 12736–12740 | OPFIND/OPGET/OPDONE for RESETAGE, FVSSTAND, TREELIST | V | — |
| 3 | 12742 | "Subroutine SDICAL is called to compute the end-of-cycle SDI maximum" | P | No routine of the end-of-cycle step (EXTREE, DISPLY, RESAGE, PRTRLS, FVSSTD …) calls SDICAL; it is called by GRINCR before and after thinning (`base/grincr.f:240`, `322`), by SDICHK, and by the MORTS, DGF and CROWN of several variants (CROWN runs at the end of GRADD). About 75 percent that the sentence is a leftover. |

## 5 Projection Summarization Phase

Rmd lines 12744–12747. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12746 | After the last cycle: final reports, another stand, or stop | V | `base/fvs.f:426-462`; `base/fvs.f:90-92` (next stand). |

### Summarization arrays

Rmd lines 12748–12749. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12749 | Heading | D | — |

#### Output Generation Arrays

Rmd lines 12750–12816. Status: *done*. Checked with `ver/chkarr.py` (block, type) and the code.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12752–12816 | ICL6, JOSTND, INS(6), LSTART, LFLAG, ICYC (CONTRL), IOPCYC (OPCOM, INTEGER(MAXACT)): blocks and types | V | `common/CONTRL.F77`, `common/OPCOM.F77:131`. |
| 2 | 12752–12816 | ICL6 −99 complete, > 0 in progress; JOSTND unit 16 | V | `base/fvs.f:432`; `ie/blkdat.f:58`. |
| 3 | 12752–12816 | JOSCRT "local", unit 93, GENRPT scratch file | P | Unit 93 is right (`base/genrpt.f:26`), but JOSCRT is in the named COMMON /GENRCM/ of GENRPT (`base/genrpt.f:15`), not a local variable. |
| 4 | 12752–12816 | LSTART and LFLAG ".TRUE. to restart next stand initialization" | V | `base/fvs.f:90-91` set both at the start of each stand; LFLAG is also set before ESOUT (`base/fvs.f:454`). |

#### Multi-Stand Processing Arrays

Rmd lines 12817–12873. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12817–12873 | LSTART, LFLAG, ICYC, NCYC, ITRN, IREC2 … blocks, types and descriptions | V | `ver/chkarr.py`: all rows ok. |

### 5.1 Producing final FVS reports

Rmd lines 12874–12876. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12876 | Heading | D | — |

#### 5.1.1 Final report subroutines

Rmd lines 12877–12898. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12878 | Stop point −1, ICYC + 1, ICL6 = −99, SDICLS for the end SDI, DISPLY | V | `base/fvs.f:426-444`. |
| 2 | 12880 | DISPLY: ENDFILE of the example-tree scratch file, PRTEXM to JOSTND | V | `vbase/disply.f:374-375`. |
| 3 | 12882 | ECEND when LECON; entry of ECVOLS; −999 on JOSUME | V | `vbase/disply.f:400`; `base/ecvols.f:138-152`. |
| 4 | 12884–12886 | GROHED, LBSPLW, SUMOUT (calls DBSSUMRY), OPLIST (calls DBSCMPU), DBSSUMRY2 and DBSCARBBIOSUMRY | V | `vbase/disply.f:408-412`, `427-428`; `vbase/sumout.f:209`; `base/oplist.f:156`. |
| 5 | 12888–12890 | SSTAGE three times (`base/grincr.f:248`, `345`, `base/fvs.f:449`); LCALC only after STRCLASS; EVUST4 in the first cycle | V | `base/ksstag.f:32`; `base/sstage.f:106-119`. |
| 6 | 12892–12896 | SVOUT; ESOUT, CVOUT, MPBOUT, DFBOUT, TMOUT, BWEOUT, BRROUT; GENPRT | V | `base/fvs.f:450-462`. |

#### 5.1.2 Final report auxiliary subroutines

Rmd lines 12899–12928. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12900–12902 | DBSCMPU by OPLIST; DBSSUMRY by SUMOUT; DBSSUMRY2, DBSCARBBIOSUMRY by DISPLY; EXDBS entries | V | See 5.1.1. |
| 2 | 12904 | ECLBL when LECON, entry of ECVOLS | V | `vbase/disply.f:416`. |
| 3 | 12906–12908 | FORTYP; GRDTIM retrieves the date and time | V | `vbase/disply.f:219`; GRDTIM is called by `base/filopn.f`, `getsed.f`, `ecvols.f`, `vbase/fvsstd.f`. |
| 4 | 12910–12916 | OPBISR, OPCYCL, OPDONE/OPFIND/OPGET, OPSORT | V | — |
| 5 | 12918 | REVISE returns the date of the last git commit at build time | V | `vbase/revise.f` (FVSVER_DATE); `bin/makefile:88`, `105` (`git log -1 --format=%cd`). |
| 6 | 12920 | "Subroutine SDICAL is called to compute the end-of-cycle SDI maximum" | P | Same sentence as 4.11.2; at the end of the projection FVS calls SDICLS (`base/fvs.f:440`), not SDICAL. |
| 7 | 12922 | Extension keyword routines ESKEY, TMKEY, … "DFB key" | D | "DFB key" is written with a space (the routine is DFBKEY). |

### 5.2 Running more than one stand

Rmd lines 12929–12936. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12926 | FVS returns, is called again, sets LSTART, LFLAG TRUE and ICYC 0, calls INITRE; STOP ends the run | V | `base/fvs.f:90-92`. |
| 2 | 12928–12930 | Serial and parallel runs | V | Descriptive; parallel covered in chapter 8. |

## 6 Option Processing Logic

Rmd lines 12937–12950. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12939 | Immediate options (STDINFO elevation) versus scheduled options (thinning) | V | Descriptive. |
| 2 | 12947 | Figure 6-1 | D | Interactive figure; links checked by the earlier figure audit. |

### 6.1 General logic and table structure

Rmd lines 12951–12964. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12950 | OPNEW stores the activity code, the date (IDATE) and the parameters; IACT(i,j) is a 2-D array in OPCOM | V | `common/OPCOM.F77:36` (`IACT(MAXACT,5)`, `IDATE(MAXACT)`). |
| 2 | 12952 | IF-THEN activities: the date is years after the event | V | Chapter 7 (EVTACT). |
| 3 | 12956 | ALG___ for expressions; ALGSLP linear interpolation used in FFE and the climate extension; EV___ and OP___ prefixes | V | `base/algslp.f:1`; ALGSLP is used in `fire/*/fmcfmd.f`, `fire/ne/fmsfall.f`, `clim/base/clgmult.f`, `clim/base/clauestb.f`. |
| 4 | 12958 | LB___ routines for AGPLABEL and SPLABEL | V | `base/lb*.f`. |
| 5 | 12960 | OPCACT stores a string; OPGETC is an entry of OPFIND; OPGET and OPGET2 for numbers | V | `base/opcact.f:1`; `base/opfind.f:110`; `base/opget2.f:1`. |

### 6.2 Understanding option codes and activity numbers

Rmd lines 12965–12972. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12963 | THINABA is keyword 27 of TABLE with activity 226; ITRSL1 and ITRSL2 in OPLIST | V | `base/keywds.f` (TABLE(27) = THINABA); `base/oplist.f:39-59` (NTRSLT 148; 226 ↔ 27). |
| 2 | 12965 | Extension activities have their own coding | V | Descriptive. |

### 6.3 Adding new keyword records

Rmd lines 12973–12980. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12970–12974 | Seven steps; steps 3 and 5 only with a year/cycle field; CRNMULT example | V | Descriptive; the CRNMULT facts are checked in 6.3.1–6.3.4. |

#### 6.3.1 Adding the keyword record name

Rmd lines 12981–12994. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12977–12981 | TABLE in KEYCOM sized by ISIZE (PARAMETER); KEYWDS DATA; CRNMULT location 96 | V | `common/KEYCOM.F77:8-11` (ISIZE 150); `base/keywds.f` (TABLE(96) = CRNMULT). |

#### 6.3.2 Add the activity code (if necessary)

Rmd lines 12995–13004. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12984–12987 | ITRSL1 ascending, NTRSLT; CRNMULT 96 in ITRSL2 at the position of its activity code | V | `base/oplist.f:39-59`; 81 ↔ 96. |

#### 6.3.3 Adding code to read and process the keyword record

Rmd lines 13005–13032. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 12990–12995 | INITRE computed GO TO after 90 CONTINUE; label 9800 in position 96 for CRNMULT | V | `vbase/initre.f` (`90 CONTINUE`; 147 labels; 9800 is the 96th), `3424` (`9800 CONTINUE`). |
| 2 | 12997–13000 | CRNMULT activity 81 processed in CROWN of every variant (MYACTS) | V | `ie/crown.f:94` (`DATA MYACTS/81/`). |
| 3 | 13001 | CWIDTH and FFERT accomplish one activity; CUTS deals with 23 activities in 3 groups | V | `vbase/cuts.f:80` (`MYACTS(23)`); OPFIND for MYACTS(1), MYACTS(2…22) and MYACTS(23) (`403`, `429`, `1873`), with a pre-check of 15 at `397`. |
| 4 | 13003 | Step 6 | V | Descriptive. |

#### 6.3.4 Assign parameter default values and add variables to subroutines GETSTD and PUTSTD

Rmd lines 13033–13045. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13006–13010 | GRINIT defaults; GETSTD and PUTSTD for stop/restart | V | `pg/getstd.f`, `pg/putstd.f`. |

## 7 Event monitor logic

Rmd lines 13046–13069. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13048 | Events are logical expressions; activities scheduled when true | V | `base/evif.f`, `base/evmon.f`. |
| 2 | 13051–13068 | Figures 7-1 and 7-2 | D | Interactive figures. |

### Event monitor arrays

Rmd lines 13070–13071. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13071 | Heading | D | — |

#### Event Monitor Control Arrays

Rmd lines 13072–13143. Status: *done*. Checked with `ver/chkarr.py` and `common/OPCOM.F77`.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13074–13143 | IEVACT, IEVNTS, IEVCOD, PARMS, IPHASE, LOPEVN (OPCOM), LTRIP, ICYC, IY (CONTRL): blocks | V | All rows "ok" for the block; IEVACT(MAXEVA,6), IEVNTS(MAXEVT,3) and IEVCOD(MAXCOD) are given with symbolic dimensions (i,j) and (k). |
| 2 | 13074–13143 | IPHASE 1 before thinning, 2 after; LOPEVN true when the activities follow an IF-THEN | V | `common/OPCOM.F77:137-141`. |
| 3 | 13074–13143 | IY: IY(1) inventory year; cycle c covers IY(c) to IY(c+1) − 1 | V | FVSie run of the cycle check (see 7.1). |

#### Expression Evaluation Arrays

Rmd lines 13144–13205. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13146–13205 | XREG, LREG, TSTV1–TSTV5 (OPCOM) with MXXREG, MXLREG, MXTST1–5 | V | `ver/chkarr.py`: all ok. |
| 2 | 13146–13205 | TSTV1 from phase 1 cycle 1; TSTV2 phase 2 each cycle; TSTV3 phase 1 from cycle 2; TSTV4 when LTSTV4; TSTV5 COMPUTE | V | `common/OPCOM.F77:186-190`. |

#### Event Variables Groups

Rmd lines 13206–13227. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13208–13227 | Groups 1–5 | V | `common/OPCOM.F77:186-190`. |

### 7.1 Event monitor logic and structure

Rmd lines 13228–13390. Status: *done*. Tables 7-1 and 7-2 were checked by running FVSie (`DEBUG` keyword) on `IF BTOPHT GT 80` and `IF MIN(10,BBA,ABA,1) GT 5` (scratchpad `cyc/rpn/rpn.out`); the cycle text and Table 7-3 by the FVSie stop-point runs of this session.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13230 | IF read by EVIF; EVCOMP calls ALGCMP; code in OPCOM | V | `base/evcomp.f:91`. |
| 2 | 13232 | IEVACT activity groups; IEVNTS rows point into IEVCOD | V | `common/OPCOM.F77`. |
| 3 | 13234 | RPN; ALGCMP converts to postfix | V | Run: `IOPCOD = 109 8999 6 0`. |
| 4 | 13235–13267 | Table 7-1: codes 109 (BTOPHT), 1001 ("constant number 1 … stored in the first location of array PARMS"), 6 (GT), 0 | X | The run gives 109, 8999, 6, 0: EVCOMP (and EVUSRV, EVTACT) pass ITOPRM as the top pointer, which OPINIT sets to MAXPRM = 7999 (`base/opinit.f:26`, `common/OPCOM.F77:11`), so ALGCMP stores the constants of event-monitor expressions from the top of PARMS down (`base/algcmp.f:316-325`, `355-357`); 80 is PARMS(7999), code 1000 + 7999 = 8999. Codes 109 and 6 are right. |
| 5 | 13268 | ALGKEY comments list the codes; repeated in ALGEVL | V | `base/algkey.f:60-310`. |
| 6 | 13270 | MIN is 109NN (NN = number of arguments) | V | `base/algkey.f:297` (10900); run: 10904. |
| 7 | 13271–13309 | Table 7-2: 1002 (10, "second location of PARMS"), 107 (BBA), 205 (ABA), 1001 (1, first location), 10904, 0 | X | The run gives 8998, 107, 205, 8997, 10904 (then the GT 5 of the test): 10 is PARMS(7998) and 1 is PARMS(7997), top-down as for Table 7-1 (the first IF had used PARMS(7999)). The order and the codes of BBA, ABA and MIN are right. |
| 8 | 13310 | EVMON calls EVTSTV; evaluated twice per cycle, phase 1 before CUTS and phase 2 after | V | `base/grincr.f:260` (`EVMON (1,1)`), CUTS at `292`, `357` (`EVMON (2,1)`). |
| 9 | 13312 | EVTSTV loads state variables, COMPUTE, extension interface (PNV) | V | `vbase/evtstv.f`. |
| 10 | 13314 | Undefined variable makes the expression undefined; ABA undefined in phase 1 | V | `common/OPCOM.F77:186-188` (TSTV2 known from phase 2). |
| 11 | 13316 | Timing of events (Crookston 1990) | N | External reference; behavior follows the two phases. |
| 12 | 13318–13382 | When the cycle number and year change; EVTSTV stores YEAR, CYCLE, CENDYEAR only in phase 1; EVPHASE; Table 7-3 | V | `base/fvs.f:363-376`; `base/grincr.f:65-66`; `vbase/evtstv.f:261`, `284`, `311-312`, `493-573`; FVSie stop-point runs (two stands, every stop point). |
| 13 | 13383 | Stop year Y taken in the cycle with IY(c) ≤ Y < IY(c+1); YEAR = IY(c) | V | `base/cmdline.f:431-433`, `467-469`; run: stop at 2003 returned 2000. |
| 14 | 13385 | New functions added to ALGKEY and evaluated in ALGEVL | V | — |
| 15 | 13387 | Group 1 codes in the hundreds; BGMD 159, LOCCODE 160 (group 1), AGMD 238 (group 2) | V | `base/algkey.f:157`, `159`, `204`. |
| 16 | 13389 | THEN/ALSOTRY multiplier for the former PPE; IEVACT column 6 set in EVTACT, tested in OPSAME | V | `base/evtact.f:130`, `136`, `195`, `228`; `base/opsame.f:51`. |

### 7.2 Adding new pre-defined variables and functions

Rmd lines 13391–13394. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13393 | Steps follow | D | — |

#### 7.2.1 Steps in adding a new event monitor variable to FVS

Rmd lines 13395–13420. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13397–13420 | Five TSTV arrays in OPCOM sized by MXTST1–MXTST5; LTSTV4, LTSTV5; ALGKEY N1–N8, CTAB and IOPT arrays; EVTSTV computes the value | V | `common/OPCOM.F77`; `base/algkey.f:333-375` (CTAB2, CTAB3, CTAB5, IOPT6 …). |

#### 7.2.2 Steps in adding a new event monitor function to FVS

Rmd lines 13421–13448. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13423–13448 | ALGKEY; ALGEVL GO TO just before 301 CONTINUE; EVLDX | V | `base/algevl.f:393-397`; `base/evldx.f`. |

## 8 Stop/restart and the FVS API

Rmd lines 13449–13476. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13451–13453 | Stop/restart and FVS API wiki pages | N | External pages. |
| 2 | 13455 | fvsGetVersion and fvsGetBuildInfo in `base/version.f90`; version (org); six labeled lines; --version and --build-info | V | `base/version.f90:79-93`, `119-124`; `base/main.f90:17`, `21`. |
| 3 | 13457–13475 | Figures 8-1 and 8-2 | D | Interactive figures. |

### Stop and restart arrays

Rmd lines 13477–13478. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13478 | Heading | D | — |

#### Stop/Restart Control Arrays

Rmd lines 13479–13550. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13481–13550 | fvsRtnCode, restartcode, stopstatcd, major/minor stop codes and years (GLBLCNTL INTEGER); stopptfile, restartfile (GLBLCNTLC CHARACTER*250) | V | `ver/chkarr.py` (blocks ok); `common/GLBLCNTL.F77:6`, `13`. |
| 2 | 13481–13550 | fvsRtnCode −1/0/1/2; majorstopptyear 0 disables the stop | V | `common/GLBLCNTL.F77:24-28`; `base/cmdline.f:426`. |
| 3 | 13481–13550 | minorstopptyear "above 0 limits the stop to the cycle that contains the year, 0 or below applies no limit" | V | `base/cmdline.f:467-469` (the code stops when the year is 0). The comment of `common/GLBLCNTL.F77:57` says "0 = Never stop", which the code does not do. |

#### Stop Point Codes

Rmd lines 13551–13598. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13551–13598 | Stop points 1–4 in GRINCR, 5–6 in GRADD, 7 and −1/100 in FVS; locations and uses | V | `base/grincr.f:252`, `264`, `349`, `361`; `base/gradd.f:170`, `210`; `base/fvs.f:185`, `426`. |
| 2 | 13551–13598 | Stop point 7 "Cycle 0, after the input data are read and prepared, before calibration (CRATET)" | P | The location is right (`base/fvs.f:185`, before CRATET at `197`), but ICYC is 1 at the call (`base/fvs.f:176`, set for OPCSET), so the year test of the stop uses IY(1) to IY(2); the FVSie run returned CYCLE 1 values not yet stored at stop 7 (see 7.1). |

#### Stop Point 5 and the Diameter Increment

Rmd lines 13599–13618. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13601–13618 | At stop 5: DBH not updated; DG inside bark on the cycle basis; HTG, HT; WK2, PROB not reduced | V | `base/gradd.f:77-91`, `170`, `180`. |
| 2 | 13601–13618 | API dg, htg, mort, dbh read/write DG, HTG, WK2, DBH directly | V | `base/apisubs.f:153-167`. |
| 3 | 13601–13618 | Restart with code 5: TREGRO skips GRINCR; GRADD branches to UPDATE (label 57) | V | `base/tregro.f:34`; `base/gradd.f:56`, `177-180`. |
| 4 | 13601–13618 | UPDATE steps; BRATIO with the updated height; DGDRIV copies DG to WK1 next cycle | V | `base/update.f:65-115`; `ie/dgdriv.f:142`. |

#### Data Persistence Arrays

Rmd lines 13619–13646. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13621–13646 | jstash 71 (write), jdstash 72 (read), −1 if none; readFilePos; seekReadPos; PUTSTD/GETSTD | V | `base/cmdline.f:81-82`, `154`, `186`; `ver/chkarr.py`. |

### 8.1 Stop and restart logic and structure

Rmd lines 13647–13658. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13649 | No FORTRAN STOP except in MAIN; return codes | V | Earlier check (OpenQuestions chapter 8: "STOP only in MAIN"). |
| 2 | 13651–13655 | Stop points; COMMON memory in the shared library; stop point file in program mode | V | `base/cmdline.f`; `pg/putstd.f`. |
| 3 | 13657 | Wiki | N | External. |

### 8.2 Stop and restart subroutines

Rmd lines 13659–13680. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13661–13665 | CMDLINE holds the routines; GLBLCNTL; fvsRestart with --restart= | V | `base/cmdline.f:276`. |
| 2 | 13667 | fvsStopPoint compares the location code with the stored request | V | `base/cmdline.f:400-475`. |
| 3 | 13671 | fvsGetRestartCode at the start of GRINCR, TREGRO and GRADD | V | `base/tregro.f:31`; `base/gradd.f:52`. |
| 4 | 13673 | getAmStopping after a call | V | `base/tregro.f:36`. |
| 5 | 13675–13679 | PUTSTD and GETSTD; origin in the PPE (Crookston and Stage 1991); two binary streams | V | `pg/putstd.f`, `pg/getstd.f`. |

#### 8.2.1 Subroutines called within FVS

Rmd lines 13681–13716. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13683 | API wiki | N | External. |
| 2 | 13685–13691 | PUTSTD, GETSTD; IFWRIT, LFWRIT, BFWRIT, CHWRIT and the READ counterparts in PUTGETSUBS; CHWRIT called by CHPUT | V | `pg/putgetsubs.f:1-242`; `pg/chput.f:57-64`. |
| 3 | 13693–13705 | VARPUT/VARGET; CVPUT/CVGET; MISACT, MSPPPT, MSPPGT; ECNPUT/ECNGET; FMPPPUT/FMPPGET; DBSPPPUT/DBSPPGET; CLPUT/CLGET; subroutines or EX entries | V | `pg/putstd.f:828-883`; `base/excov.f:93`, `105`; `base/execon.f:143`, `155`; `base/exfire.f:483`; `base/exclim.f:52`, `65`. |
| 4 | 13707 | Other routines for root disease, west-wide pine beetle, budworm | V | RDPPPT/RDPPGT, BMPPPT/BMPPGT, BWEPPPT (OpenQuestions chapter 8 note). |
| 5 | 13709–13715 | fvsRestart, fvsGetRestartCode, getAmStopping, fvsGetRtnCode (0/1/2), fvsSetRtnCode | V | `base/cmdline.f:255`, `276`, `369`, `386`, `480`. |

### 8.3 The rFVS R Package Interface

Rmd lines 13717–13720. Status: *done*. Checked against the rFVS source cloned from USDAForestService/ForestVegetationSimulator-Interface (`rFVS/`, DESCRIPTION version 2024.07.01, commit of Dec 4 2026). R is not installed, so no example was run.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13719 | rFVS gives an R interface to FVS run as a shared library | V | `rFVS/DESCRIPTION`. |

#### 8.3.1 Overview and Purpose

Rmd lines 13721–13741. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13723–13741 | Purpose; version 2024.07.01; 24 exported functions | V | `rFVS/DESCRIPTION`; `rFVS/NAMESPACE` (24 `export` lines). |

#### 8.3.2 Architecture and Design

Rmd lines 13742–13755. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13744–13755 | R calls the shared library through `.C()`/`.Fortran()`; state stays in COMMON | V | `rFVS/R/*.R` (all compiled calls are `.C` or `.Fortran`). |

#### 8.3.3 Core Functions and Workflow

Rmd lines 13756–13759. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13758 | Heading | D | — |

##### 8.3.3.1 Library Loading and Configuration

Rmd lines 13760–13799. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13762–13799 | fvsLoad(fvsProgram, bin), fvsSetCmdLine(cl), fvsMakeKeyFile(keyFileName, runTitle, standIDs, inDataBase, outDataBase, ncycles, moreKeywords), fvsSetupSummary(asum) | V | Formals of `rFVS/R/fvsLoad.R:13`, `fvsSetCmdLine.R:11`, `fvsMakeyFile.R:24`, `fvsSetupSummary.R:13`. |

##### 8.3.3.2 Simulation Execution

Rmd lines 13800–13834. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13802–13834 | fvsRun(stopPointCode, stopPointYear); fvsInteractRun with trace, BeforeEM1, AfterEM1, BeforeEM2, AfterEM2, BeforeAdd, BeforeEstab, SimEnd | V | `rFVS/R/fvsRun.R:32`; `fvsInteractRun.R:35-55` (the names are read from `...`). |

##### 8.3.3.3 Data Retrieval Functions

Rmd lines 13835–13891. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13837–13891 | fvsGetDims (ntrees, ncycles, nplots, maxtrees, maxspecies, maxplots, maxcycles), fvsGetTreeAttrs(vars), fvsGetSummary, fvsGetStandIDs, fvsGetSpeciesCodes, fvsGetSpeciesAttrs(vars), fvsGetEventMonitorVariables(vars), fvsGetRestartcode, fvsGetSVSDims, fvsGetSVSObjectSet, fvsUnitConversion(name) | V | Formals match; `rFVS/R/fvsGetDims.R:15-16`. |

##### 8.3.3.4 Data Modification Functions

Rmd lines 13892–13943. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13894–13943 | fvsAddTrees(newtrees), fvsCutNow(propcut), fvsSetTreeAttrs(vars), fvsSetSpeciesAttrs(vars), fvsAddActivity(year, activity, parms), fvsSetEventMonitorVariables(vars) | V | Formals match. |

##### 8.3.3.5 Utility Functions

Rmd lines 13944–13952. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13946–13952 | fvsCompositeSum(allsum); fvsSetupSummary adds TPrdTpa, TPrdTCuFt, TPrdMCuFt, TPrdBdFt | V | `rFVS/R/fvsCompositeSum.R:9`; `fvsSetupSummary.R:18`, `38`. |

#### 8.3.4 Typical Workflow

Rmd lines 13953–13984. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13955–13984 | Workflow sketch (not run) | N | The section itself says it has not been run. |

#### 8.3.5 Integration with FVS API and Stop/Restart

Rmd lines 13985–14038. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 13987–14008 | fvsRun uses the stop point codes; state in memory; restart via fvsGetRestartCode | V | `rFVS/R/fvsRun.R`. |
| 2 | 14010–14036 | Mapping of each rFVS function to the compiled routines; fvsLoad checks 17 routines with is.loaded; routines not called by rFVS; fvsCutTrees not implemented | V | `.C`/`.Fortran` names extracted from every `rFVS/R/*.R` file match the list; `rFVS/R/fvsLoad.R:38-44`; `base/apisubs.f:1008-1027` (`print *,"Not yet implemented"`). |

#### 8.3.6 Advanced Use Cases

Rmd lines 14039–14094. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14041–14094 | Advanced use cases (sensitivity analysis, …) | N | Illustrative examples, not run. |

#### 8.3.7 Installation and Configuration

Rmd lines 14095–14147. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14097–14147 | Prerequisites, building the shared library, install_github, load_all | N | Not tested (OpenQuestions chapter 8: unsourced and untested). |

#### 8.3.8 Comparison with Other FVS Interfaces

Rmd lines 14148–14161. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14150–14161 | Comparison with FVSOnline and other interfaces | N | Descriptive. |

#### 8.3.9 Limitations and Considerations

Rmd lines 14162–14192. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14164–14192 | Limitations (performance, memory, error propagation) | N | Not checked against the rFVS code (OpenQuestions chapter 8). |

#### 8.3.10 Future Developments

Rmd lines 14193–14205. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14195–14205 | Future developments (e.g. fvsOptimizeThinning) | N | Unsourced; fvsOptimizeThinning does not exist in rFVS or FVS. |

#### 8.3.11 References and Resources

Rmd lines 14206–14214. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14208–14214 | Repository and resource links | V | The rFVS repository URL resolves (cloned in this pass). |

## 9 ORGANON-FVS variants

Rmd lines 14215–14218. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14217 | CR uses GENGYM, NE/CS/LS TWIGS, OC/OP ORGANON | V | `cr/gemdg.f`; facts. |

### 9.1 Traditional embedding of equations from another model

Rmd lines 14219–14240. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14221–14225 | Traditional embedding; CR DGDRIV → DGF → GEMDG | V | `cr/dgf.f`, `cr/gemdg.f`. |
| 2 | 14229 | GEMDG uses CASE in parts; IDDS selects the future-diameter conversion | V | `cr/gemdg.f:25`, `54`, `123`. |
| 3 | 14230 | Point 5: the stagnation multiplier is applied "for all species" | P | `cr/gemdg.f:364` applies DSTAG only when ISTAGF(IS) ≠ 0; ISTAGF is 0 by default (`cr/grinit.f:340`) and set by field 7 of SDIMAX (`vbase/initre.f:3184-3199`). |
| 4 | 14231 | Point 6: Black Hills model type (IMODTY 3) 20 percent reduction | V | `cr/gemdg.f:368` (species 13 PP and 36 CI, which uses the PP equation). |

### 9.2 ORGANON-FVS model structural differences

Rmd lines 14241–14248. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14243–14247 | FVS routines call the ORGANON source routines and use the results | V | `oc/dgdriv.f` EXECUTE call (facts `orgx-call-*`). |

#### 9.2.1 Code limits on the number of tree records

Rmd lines 14249–14252. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14251 | ORGANON limited to 2000 records, hard coded; FVS MAXTRE 3000 in OC and OP | V | `organon/execute2.f:34-37`; `oc/common/PRGPRM.F77`, `op/common/PRGPRM.F77` (3000). |

#### 9.2.2 Species codes and tree size limits

Rmd lines 14253–14258. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14255–14257 | Valid and non-valid ORGANON records | D | Definition. |

##### 9.2.2.1 Species codes

Rmd lines 14259–14264. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14261 | NWO and SMC 11 species; "PN recognizes 38"; SWO 19; "CA recognizes 49" | P | MAXSP is 39 in PN and OP and 50 in CA and OC (`pn/common/PRGPRM.F77:12`, `ca/common/PRGPRM.F77:12`); open item in `OpenQuestions.md:690` (about 60 percent stale). |
| 2 | 14263 | Big 6 species; at least one must be present | V | Facts `orgk-*`; `oc/morts.f`. |

##### 9.2.2.2 Tree size limits

Rmd lines 14265–14272. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14267 | ORGANON minimum: HT > 4.5 ft and DBH ≥ 0.1 in; temporary 0.1 in and 4.6 ft | V | `oc/cratet.f:161-181`, `232-234`. |
| 2 | 14269 | Non-valid records use FVS equations with a 3.0-inch breakpoint | P | Open item (`OpenQuestions.md:695`): REGENT blends over 2.0 to 4.0 inches; not confirmed. |

#### 9.2.3 Dubbing of missing input data and calibration of ORGANON equations

Rmd lines 14273–14284. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14275–14283 | CRATET calls PREPARE (skipped with an .INP file or without valid records); ORGSPC surrogate codes; reload | V | Facts `orgx-*`, `orgk-*`; section 3.6.2.3.4 of this file. |

#### 9.2.4 The ORGANON .INP file

Rmd lines 14285–14359. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14287–14359 | INPFILE in the ORGANON block; unit 80, record length 101; line formats; RVARS to SITEAR/SDIDEF; calibration lines; tree record format; species matching | V | Batch B8 and the .INP audit (`OpenQuestions.md:783`); cites resolve. |
| 2 | 14289–14351 | Formats of the stand line (A20, 2I4, 2F5.1, 2A1, 2I3, 3I4, 3I1, 19X, 3F5.0, F6.0), calibration lines (19F5.2), line 5 (5A1, 5I1, 5F4.1, 5F6.1), tree records (I3, 2I2, 2F5.1, F4.2, F8.4, F5.2, I3, T1, A3); record length 101 | V | Checked in this pass: `vorganon/org_intree.f:107-110`, `139-150`, `152-158`, `194-198`; `vorganon/orin.f:300` (RECL=101). |

#### 9.2.5 ORGANON growth and mortality estimates

Rmd lines 14360–14363. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.1 Large tree diameter growth

Rmd lines 14364–14369. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.2 Large tree height growth

Rmd lines 14370–14375. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.3 Small tree diameter and height growth

Rmd lines 14376–14379. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.4 Mortality

Rmd lines 14380–14383. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

##### 9.2.5.5 Crown ratio change

Rmd lines 14384–14387. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Statements of the subsection | V | Batch B1 (FVS-side hooks; FVSoc run with DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD); facts `orgx-*`. |

#### 9.2.6 Data exchange between FVS and ORGANON in each cycle (OC and OP)

Rmd lines 14388–14541. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14390–14541 | Data exchange each cycle (OC and OP) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B1, FVSoc run with DEBUG. |

#### 9.2.7 Checks of the projection cycle and the growth effective age (OC and OP)

Rmd lines 14542–14681. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14544–14681 | Edit checks and growth effective age (HS_HG, B_HG, F_HG) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B2, 60 random cases. |

#### 9.2.8 Height growth (OC and OP)

Rmd lines 14682–14934. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14684–14934 | Height growth (HTGRO1, HTGRO2, LIMIT, HTFORTY, RAGEA, RAH40, RASITE, CON_RASI) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B3, 4,700 comparisons. |

#### 9.2.9 Crown growth and crown closure (OC and OP)

Rmd lines 14935–15086. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 14937–15086 | Crown growth and closure (CROWGRO, OLDGRO, …) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B4, 30,336 comparisons (cases A and B of CROWGRO not reachable in OC/OP). |

#### 9.2.10 Mortality (OC and OP)

Rmd lines 15087–15325. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15089–15325 | Mortality (MORTAL_RUN, PM_*, RAMORT, QUAD1, SUBMAX) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B5, 36,000 comparisons. |

#### 9.2.11 Red alder plantation model type (RAP) in the OC and OP source

Rmd lines 15326–15498. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15328–15498 | RAP model type routines | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B6 (driver over the RAP routines). |

#### 9.2.12 OSU volume equations (OC and OP)

Rmd lines 15499–15731. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15501–15731 | OSU volume (VOLCAL and the SWO/NWO/SMC/RAP equations) | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B7, 5,000 comparisons. On 2026-12-18 the Scribner tables SVTBL, SVTBL16 and SVTBL32 and the coefficient values of the equations were removed from the Rmd and replaced with citations of `organon/voleqns.f`. |

#### 9.2.13 ORGANON keywords, output table and stored state (OC and OP)

Rmd lines 15732–15882. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15734–15882 | ORGANON keywords, ORGTAB output, stored state | V | ORGANON audit batches B1–B10 of the earlier review (`OpenQuestions.md:791-906`) with numeric checks: batch B8 (read in the earlier review; stored-state sizes recorded; not reread in this pass). |

#### 9.2.14 Wood quality and pruning code that does not run (OC and OP)

Rmd lines 15883–15919. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15885–15919 | Wood quality and pruning code that does not run | V | Batch B9 (read in the earlier review; not reread in this pass). |

#### 9.2.15 First cycle and restart of ORGANON

Rmd lines 15920–15972. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15922–15972 | First cycle and restart | V | `OpenQuestions.md:776` (open points recorded; read in the earlier review, not reread in this pass). |

## 10 Regeneration establishment in FVS variants

Rmd lines 15973–15986. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15975–15985 | Chapter scope; full model from NI (11 species, IE 23 in 2003); LAUTAL, LINGRW, STOADJ defaults in ESINIT; NOAUTALY, NOINGROW and STOCKADJ 0 make the full model run like the partial one | V | Batch R1/R2 of the regeneration rewrite (`OpenQuestions.md:962-981`); facts `reg-r*`. NI history (11 species, 2003) N. |
| 2 | 15973–18086 | Citations of the chapter | V | `ver/cites.py`: 388 citations; 351 use a short file name with several candidates (estab.f, essubh.f …, whose copy the text names), 1 range error (10.14.2), no unresolved file. |

### 10.1 Variants and source files

Rmd lines 15987–16020. Status: *done*. Checked against all 25 source lists in this pass.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 15989 | Compiled in all 25 variants; five full (AK, CI, EM, IE, KT), 20 partial; `estb` 30 files, `strp` 21 | V | `ls estb/*.f` 30, `strp/*.f` 21. |
| 2 | 15993–16006 | Table: KT estb 30; IE, EM 23; CI 22; AK 15; BM … WS 20 strp; LS, CS, NE 19; BC, ON 18; essprt from `vestb` (full) or `vstrp` (partial) | V | Counts of `../estb/` and `../strp/` lines per source list match every row (HI, not in the table, has 20 strp files and `hi/essprt.f`). |
| 3 | 16008 | `estb` copies of the seven routines are KT's; IE, EM, CI have own copies | V | Source lists. |

### 10.2 Routines of the extension

Rmd lines 16021–16064. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16021–16064 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |
| 2 | 16028 | ESINIT sets the defaults and opens the report file "once for each run" | P | Checked in this pass: INITRE calls ESINIT in the block that runs when the first keyword of a stand is read (`vbase/initre.f:172-176`), and LFIRST is set true at every entry of INITRE (`vbase/initre.f:124`), so ESINIT runs once for each stand; the full-model ESINIT reopens the report file each time without testing the unit (`estb/esinit.f:70-83`). The economics table states the same block correctly (ECINIT "once for each stand"). |

### 10.3 Calls in the projection

Rmd lines 16065–16066. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16065–16066 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.1 Calls from the base

Rmd lines 16067–16097. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16065–16066 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |
| 2 | 16074–16084 | Call sites of ESINIT, ESIN, ESNOAU, ESEZCR, ESPLT2, ESPLT1, ESFLTR, ESTUMP, ESNUTR, ESKEY, ESOUT | V | Checked in this pass with `ver/cites.py -s`: all 16 cited lines hold the stated CALL. |

#### 10.3.2 Sequence in a cycle

Rmd lines 16098–16105. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16098–16105 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.3 The routine ESTAB

Rmd lines 16106–16111. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16106–16111 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

##### 10.3.3.1 Initialization steps

Rmd lines 16112–16121. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16098–16105 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

##### 10.3.3.2 Creating the tree records

Rmd lines 16122–16141. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16106–16111 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

#### 10.3.4 Interfaces with other extensions

Rmd lines 16142–16145. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16142–16145 | Statements of the subsection (written from the code in regeneration batch R1) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971` (routines and calls read; no numeric check). Not reread in this pass. |

### 10.4 Initialization and keywords

Rmd lines 16146–16149. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16146–16149 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:972-982` (read; "Numeric checks. None"). Not reread in this pass. |

#### 10.4.1 Defaults of ESINIT and ESBLKD

Rmd lines 16150–16186. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16150–16186 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:972-982` (read; "Numeric checks. None"). Not reread in this pass. |
| 2 | 16152–16182 | Defaults table (STOADJ 1.0/0.0, LAUTAL and LINGRW true/false, LSPRUT, THRES1 0.10, THRES2 0.30, MINREP 50, CONFID 5.0, IPRINT 1, INADV 0, IBLK 0, LOAD, IPINFO, NTALLY, IDSDAT and IYRLRM −9999, KDTOLD −99, XTES, NPTIDS, ITRNRM, NBWHST, HTADJ 0.0, XESMLT 1.0) | V | Checked in this pass: `estb/esinit.f:43-69` and `strp/esinit.f:40-66` match every value of both columns; ESEZCR sets INADV = 1 (`estb/esinit.f:87-88`). |
| 3 | 16183 | CI has its own ESINIT with the partial-model defaults (STOADJ 0.0, LAUTAL and LINGRW false) | V | `ci/esinit.f:73-76`. |

#### 10.4.2 Keywords of the extension, ESIN

Rmd lines 16187–16231. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16187–16231 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:972-982` (read; "Numeric checks. None"). Not reread in this pass. |

#### 10.4.3 Parameters of the variants

Rmd lines 16232–16263. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16142–16145 | Statements of the subsection (written from the code in regeneration batch R2) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:972-982` (read; "Numeric checks. None"). Not reread in this pass. |

### 10.5 Tallies

Rmd lines 16264–16267. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16146–16149 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.1 Tally keywords and the regeneration period

Rmd lines 16268–16276. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16150–16186 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.2 Automatic tallies

Rmd lines 16277–16315. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16187–16231 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.3 Ingrowth and calls without a tally

Rmd lines 16316–16342. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16316–16342 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.4 Choice of the call in a cycle

Rmd lines 16343–16376. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16343–16376 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.5 ESNUTR in the partial model and in AK

Rmd lines 16377–16385. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16377–16385 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

#### 10.5.6 Stop and restart

Rmd lines 16386–16389. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16386–16389 | Statements of the subsection (written from the code in regeneration batch R3) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:983-992` (read; no numeric check: ESNUTR needs the option processor). Not reread in this pass. |

### 10.6 Stump and root sprouts

Rmd lines 16390–16393. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16390–16393 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.1 Stump records, ESTUMP

Rmd lines 16394–16430. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16394–16430 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.2 Creation of the sprout records, ESUCKR

Rmd lines 16431–16481. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16431–16481 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.3 Rules of the variants, ESSPRT

Rmd lines 16482–16574. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16482–16574 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.4 Compression of the tree list, ESCPRS

Rmd lines 16575–16578. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16316–16342 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

#### 10.6.5 Report of the sprouts

Rmd lines 16579–16582. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16343–16376 | Statements of the subsection (written from the code in regeneration batch R4) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:993-1003` (ESSPRT entries of `vestb/essprt.f` run, 3,000 cases, 0 mismatches; `vstrp/essprt.f` swept over 31,752 cases). Not reread in this pass. |

### 10.7 Site preparation and the time since a disturbance

Rmd lines 16583–16586. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16377–16385 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.1 Plot data of the inventory

Rmd lines 16587–16642. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16386–16389 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.2 Site preparation keywords

Rmd lines 16643–16652. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16390–16393 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.3 Default percentages of the preparations

Rmd lines 16653–16691. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16394–16430 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |
| 2 | 16657–16674 | ESPREP logistic predictors {10.7.3.1} (none, mechanical, burn) with all 21 coefficients | V | Checked in this pass: `estb/esprep.f:27-38` (every coefficient matches). |

#### 10.7.4 Assignment of site preparation to the plot copies

Rmd lines 16692–16738. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16431–16481 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.5 Years since the disturbance

Rmd lines 16739–16789. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16482–16574 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.6 Budworm variables of the time

Rmd lines 16790–16859. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16790–16859 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

#### 10.7.7 Delay between the disturbance and the germination

Rmd lines 16860–16952. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16860–16952 | Statements of the subsection (written from the code in regeneration batch R5) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1004-1019` (ESPREP, ESBLKD and the time routines run against ports, 0 mismatches; one layout defect of the site preparations recorded at `1216`). Not reread in this pass. |

### 10.8 Probability of stocking, trees and species of a plot

Rmd lines 16953–16956. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16953–16956 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.1 Calibration to the inventory

Rmd lines 16957–16992. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16957–16992 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.2 Probability of stocking by series, ESTOCK

Rmd lines 16993–17088. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16993–17088 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.3 Adjustment of the probability and the keyword STOCKADJ

Rmd lines 17089–17111. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17089–17111 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.4 Trees per stocked plot, ESTPP

Rmd lines 17112–17136. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17112–17136 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.5 Number of species on a stocked plot, ESNSPE

Rmd lines 17137–17181. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17137–17181 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

#### 10.8.6 Choice of the species of the best trees

Rmd lines 17182–17213. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17182–17213 | Statements of the subsection (written from the code in regeneration batch R6) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1020-1030` (ESTOCK 4,000 cases, ESTPP 4,000, ESNSPE; 0 mismatches). Not reread in this pass. |

### 10.9 Species and heights of the natural regeneration

Rmd lines 17214–17217. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17214–17217 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.1 Probabilities of the species

Rmd lines 17218–17279. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17218–17279 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.2 Advance and subsequent status of the best trees

Rmd lines 17280–17295. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17280–17295 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.3 Heights of the best trees, ESADVH and ESSUBH

Rmd lines 17296–17392. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17296–17392 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.4 Heights of the excess trees, ESXCSH

Rmd lines 17393–17415. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17393–17415 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.5 Growth of the new records to the end of the cycle, ESGENT

Rmd lines 17416–17455. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17416–17455 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.6 Best trees of the inventory, ESFLTR

Rmd lines 17456–17479. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17456–17479 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

#### 10.9.7 Differences between the copies of the full model

Rmd lines 17480–17503. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16790–16859 | Statements of the subsection (written from the code in regeneration batch R7) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1031-1043` (ESPADV, ESPSUB, ESPXCS term tables tested against the compiled routines; heights). Not reread in this pass. |

### 10.10 Planting and NATURAL

Rmd lines 17504–17507. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16860–16952 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.1 Requests of the cycle

Rmd lines 17508–17513. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16953–16956 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.2 Age, delay and height of the trees of a request

Rmd lines 17514–17560. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16957–16992 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.10.3 ADDTREES, requests from an external program

Rmd lines 17561–17573. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 16993–17088 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

### 10.11 Allocation of regeneration to tree records

Rmd lines 17574–17577. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17089–17111 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.1 Plot replication

Rmd lines 17578–17592. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17112–17136 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.2 Planted trees

Rmd lines 17593–17615. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17137–17181 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.3 Natural regeneration

Rmd lines 17616–17649. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17182–17213 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.4 Best trees

Rmd lines 17650–17653. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17214–17217 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

#### 10.11.5 Passing the records to the tree list

Rmd lines 17654–17750. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17218–17279 | Statements of the subsection (written from the code in regeneration batch R1/R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:962-971`, `1253-1265` (read; ESTAB slices run). Not reread in this pass. |

### 10.12 Reports

Rmd lines 17751–17754. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17280–17295 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.1 The report file

Rmd lines 17755–17758. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17296–17392 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.2 Contents of the report of a tally

Rmd lines 17759–17789. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17393–17415 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.3 Report of ingrowth

Rmd lines 17790–17793. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17416–17455 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

#### 10.12.4 Database tables

Rmd lines 17794–17816. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17456–17479 | Statements of the subsection (written from the code in regeneration batch R8) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1044-1056` (ESTAB slices for GENTIM, HTIMLT, AGEPL and request heights run; reports read). Not reread in this pass. |

### 10.13 The AK version

Rmd lines 17817–17820. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17817–17820 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.1 Forest type and plot size

Rmd lines 17821–17854. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17821–17854 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.2 Probability of stocking, trees and species

Rmd lines 17855–17925. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17855–17925 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.3 Probabilities of the species

Rmd lines 17926–17951. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17926–17951 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.13.4 Delay, time, heights and records

Rmd lines 17952–17961. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17952–17961 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

### 10.14 The partial model

Rmd lines 17962–17965. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17962–17965 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.14.1 What ESTAB does in the partial model

Rmd lines 17966–17989. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17966–17989 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

#### 10.14.2 Heights of ESSUBH of the variants

Rmd lines 17990–18021. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 17990–18021 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |
| 2 | 18008 | BC and ON: 1.0 foot for every species (`strp/essubh.f:45-120`) | P | The value is right (`HHT = 1.0` near the end of `strp/essubh.f`), but the citation range runs past the end of the file (113 lines); 120 is the statement label of the last CONTINUE, not a line number. |

#### 10.14.3 Report and metric versions

Rmd lines 18022–18027. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18022–18027 | Statements of the subsection (written from the code in regeneration batch R9) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1057-1074` (AK ESTOCK, ESTPP, ESNSPE 4,000 cases, 0 mismatches above 2e-4; forest type slice 600 cases). Not reread in this pass. |

### 10.15 Correspondence with the description of Ferguson and Carlson

Rmd lines 18028–18086. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18028–18086 | Statements of the subsection (written from the code in regeneration batch R10) | V | Facts `reg-r*` (1,306, all hold); `OpenQuestions.md:1075-1089, 1175-1176` (reconciliation; read). Not reread in this pass. |

## 11 Database Input and Output Extension

Rmd lines 18087–18090. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18089 | dbsqlite reads stand and tree data from SQLite and writes results to tables | V | `dbsqlite/`, `vdbsqlite/`. |

### 11.1 Overview and Architecture

Rmd lines 18091–18092. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18092 | Heading | D | — |

#### 11.1.1 Purpose and Benefits

Rmd lines 18093–18109. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18095–18109 | Input and output functions; benefits list | N | Descriptive (benefits are claims of use, not of code). |

#### 11.1.2 Technology Stack

Rmd lines 18110–18128. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18112–18117 | SQLite 3; `fvsqlite3.c` bridge; Fortran calls the C functions; .dll/.so | V | `dbsqlite/fvsqlite3.c`, `sqlite3.c`. |
| 2 | 18119–18127 | Figure 11-1 | D | Interactive figure. |

#### 11.1.3 Database Structure

Rmd lines 18129–18139. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18131–18138 | Case-based organization; FVS_Cases columns CaseID, Stand_CN, StandID, MgmtID, RunTitle, KeywordFile, SamplingWt, Variant, Version, RV, Groups, RunDateTime | V | `dbsqlite/dbscase.f` (CREATE TABLE FVS_Cases: the 12 columns in this order). |

### 11.2 Implementation and Source Files

Rmd lines 18140–18141. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18141 | Heading | D | — |

#### 11.2.1 Directory Structure

Rmd lines 18142–18187. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18144 | `dbsqlite/` 47 Fortran files; `vdbsqlite/` six files (dbsstandin, dbssumry, dbsreference, dbscarbbiosumry, dbsfmpf, dbsfmpfc) | V | `ls dbsqlite/*.f` 47; `ls vdbsqlite/`. |
| 2 | 18146–18187 | Core, I/O and output files; DBSIN has 43 keywords | V | `dbsqlite/dbsin.f` (43 entries in TABLE); files exist. |

#### 11.2.2 Complete Table List

Rmd lines 18188–18256. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18190–18256 | Complete list of 45 output tables | V | 36 tables are created by literal CREATE TABLE statements and 9 through a table-name variable (FVS_TreeList, FVS_CutList, FVS_ATRTList, FVS_Summary2, FVS_InvReference and the four FVS_FIAVBC tables); together they match the 45 rows. The metric variants (BC, ON) create `_Metric` versions (`metric/dbsqlite`, `metric/vdbsqlite`), not listed. |

#### 11.2.3 C Interface Functions

Rmd lines 18257–18282. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18259–18282 | C interface functions fsql3_open, close, errmsg, exec, prepare, step, finalize, colcnt, colname, coltype, colint, coldouble, colreal, coltext, colisnull … | V | All 21 names occur in `dbsqlite/fvsqlite3.c`. |

### 11.3 Database Input Processing

Rmd lines 18283–18284. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18284 | Heading | D | — |

#### 11.3.1 Input Workflow

Rmd lines 18285–18296. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18287–18296 | Input workflow; substitution of %StandID% and other tokens | P | Earlier review (`OpenQuestions.md:1152-1153`): %FVSCase% is listed among the substitutions, but DBSPRSSQL inserts a leading blank and does not set KODE when it is the last token (statement fails), confirmed with a scratch build. |

#### 11.3.2 Input Keywords

Rmd lines 18297–18331. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18299–18331 | DSNIN, STANDSQL, TREESQL, SQLIN; %StandID% replaced by the stand identifier; one stand per query | V | Keywords in `dbsqlite/dbsin.f`; `dbsqlite/dbsprssql.f`. |

#### 11.3.3 Column Name Mapping

Rmd lines 18332–18370. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18334–18370 | Column name mapping table | V | Earlier audit (`OpenQuestions.md:1111`): names checked; three parallel names in one cell noted. |

#### 11.3.4 Column Matching, Data Types, and Keyword Order

Rmd lines 18371–18406. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18373–18406 | Column matching, data types and keyword order | V | Earlier mechanism audit (`OpenQuestions.md:1145-1153`); the Rmd follows the code where the guide differs. |

### 11.4 Database Output Processing

Rmd lines 18407–18408. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18408 | Heading | D | — |

#### 11.4.1 Output Workflow

Rmd lines 18409–18421. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18411–18421 | Output workflow | V | Descriptive; DBSOPEN, DBSCASE. |

#### 11.4.2 Key Output Keywords

Rmd lines 18422–18492. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18424–18492 | Output keywords (37 named: SUMMARY, TREELIDB, CUTLIDB, ATRTLIDB, COMPUTDB, CALBSTDB, FUELREDB, POTFIRDB, … VBCSUMDB) | V | All 37 occur in the DBSIN keyword table. |
| 2 | 18469 | MISRPTS example lists FVS_DM_TreeList | P | The imperial `dbsqlite/dbsmis.f` creates only FVS_DM_Spp_Sum, FVS_DM_Stnd_Sum and FVS_DM_Sz_Sum; a DM tree list exists only in the metric variants, as FVS_DM_TreeList_Metric (`metric/dbsqlite/dbsmis.f:779-781`). |

#### 11.4.3 FVS_Summary Table Structure

Rmd lines 18493–18519. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18495–18519 | FVS_Summary has 31 columns (CaseID … StkCls) with the stated types; FVS_Summary2 adds RmvCode | V | CREATE TABLE of `vdbsqlite/dbssumry.f`: 31 columns in the same order. |

#### 11.4.4 FVS_TreeList Table Structure

Rmd lines 18520–18549. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18522–18549 | FVS_TreeList 35 columns | V | Appendix C audit (`OpenQuestions.md:1116`): names and types from the CREATE TABLE statements. |

### 11.5 Case Management and Run-Time Behavior

Rmd lines 18550–18561. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18552–18561 | Case management and run-time behavior | V | Earlier mechanism audit (`OpenQuestions.md:1145-1165`). |

#### 11.5.1 Cases and the FVS_Cases Table

Rmd lines 18562–18601. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18564–18601 | Cases and FVS_Cases | V | `dbsqlite/dbscase.f`; earlier audit (the .KEY stripping concern is a code defect, recorded). |

#### 11.5.2 Event Monitor Interaction

Rmd lines 18602–18635. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18604–18635 | Event monitor interaction (DBSEXECSQL creates variables for unmatched columns; undefined tokens become NULL) | V | Earlier mechanism audit, scratch build of DBSPRSSQL. |

#### 11.5.3 Stop and Restart

Rmd lines 18636–18643. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18638–18643 | Stop and restart: DBSPPPUT/DBSPPGET | V | `pg/putstd.f:878`. |

#### 11.5.4 Releasing the Databases from an Interactive Session

Rmd lines 18644–18668. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18646–18668 | Releasing the databases from an interactive session | V | Earlier audit (`OpenQuestions.md:1145`). |

#### 11.5.5 Upgrading Existing Databases

Rmd lines 18669–18676. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18671–18676 | Upgrading existing databases (SCuFt, Compute variables, LocationCode) | V | Earlier audit: upgrades exist only for these columns. |

#### 11.5.6 The FVS_Error Table

Rmd lines 18677–18680. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18679 | FVS_Error table | V | `dbsqlite/dbserror.f`. |

#### 11.5.7 Relationships among Tables

Rmd lines 18681–18704. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18683–18704 | Relationships among tables (CaseID) | V | All tables carry CaseID (Appendix C audit). |

### 11.6 Practical Applications

Rmd lines 18705–18706. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18706 | Heading | D | — |

#### 11.6.1 Landscape-Scale Analysis

Rmd lines 18707–18751. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.2 Treatment Optimization

Rmd lines 18752–18797. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.3 GIS Integration Example

Rmd lines 18798–18824. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

#### 11.6.4 Climate Change Scenario Analysis

Rmd lines 18825–18858. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | — | Example SQL and workflows | N | Illustrative examples, not run. |

### 11.7 Technical Details and Troubleshooting

Rmd lines 18859–18860. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18860 | Heading | D | — |

#### 11.7.1 Transaction Management

Rmd lines 18861–18872. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18863–18872 | Transactions with Begin; and Commit; | V | `dbsqlite/dbs_fiavbc_trls.f` and other output files. |

#### 11.7.2 UUID Generation

Rmd lines 18873–18881. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18875–18881 | CaseID from uuidgen.f, 36 characters; "guarantees uniqueness" | P | `dbsqlite/uuidgen.f` makes a version 4 UUID from pseudo-random numbers, so a repeat is improbable, not impossible (`OpenQuestions.md:1160`). |

#### 11.7.3 Metric Units Support

Rmd lines 18882–18885. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18884 | In metric variants the table names end in _Metric and column names change | V | BC and ON compile `metric/dbsqlite` and `metric/vdbsqlite`, which create FVS_Summary_Metric, FVS_TreeList_Metric, FVS_CutList_Metric, FVS_Stats_Species_Metric, FVS_Regen_*_Metric, FVS_DM_*_Metric, … The note of `OpenQuestions.md:1112` that the code has no `_Metric` names is wrong (it searched only the imperial directories). |

#### 11.7.4 Platform-Specific Considerations

Rmd lines 18886–18911. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18888–18911 | Platform-specific considerations | N | Not tested. |

#### 11.7.5 Common SQL Errors

Rmd lines 18912–18933. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18914–18933 | Common SQL errors | N | Descriptive. |

#### 11.7.6 Performance Optimization

Rmd lines 18934–18961. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18936–18961 | Performance optimization | N | Descriptive. |

### 11.8 References and Integration

Rmd lines 18962–18976. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18964–18976 | References | N | External. |

## 12 Fire and Fuels Extension

Rmd lines 18977–18980. Status: *done*. The FFE chapter was written from the code in batches F1–F10 of the earlier review (`OpenQuestions.md:1175-1284`); 566 `ffe-*` facts and the other FFE facts hold.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18979 | Pointer paragraph | D | — |
| 2 | 18977–21267 | Citations of the chapter | P | `ver/cites.py`: 677 citations; 120 use a short name with several candidates (fmcons.f, fmdout.f, fmfout.f …); one wrong path, `fire/base/gradd.f:122` (12.10.3). |

### 12.1 Overview

Rmd lines 18981–19039. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 18983 | Compiled in all 25 variants (`fire/base/fmmain.f` in every source list) | V | 25 source lists. |
| 2 | 18984–18987 | `fire/base/` 42 files; `fire/vbase/` 14; FOFEM 51 files in every variant; CFIM 12 files only in BC and ON; ak takes `fire/ie/fmcons.f`, `fmmois.f`, `fire/pn/fmsfall.f` | V | `ls` counts; `bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt` (CFIM); `bin/FVSak_sourceList.txt`. |
| 3 | 18989 | Canadian metric and `canada/fire/` files | V | Batch F1 (source lists). |
| 4 | 18991 | LFMON false in FMINIT, true in FMIN; FMMAIN, FMSDIT, FMKILL return when false; FMATV | V | `fire/base/fminit.f:125`, `fire/base/fmin.f:137`, `fire/base/fmmain.f:52`. |
| 5 | 18993–19039 | Routine table | V | Batch F1/F10 (all routines named; facts). |

### 12.2 Calls in the projection

Rmd lines 19040–19081. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19042–19081 | Calls of the base model into the extension; CUTS uses FMATV for YARDLOSS | V | Batch F1; `vbase/cuts.f:367`. |

### 12.3 Sequence of the extension in a cycle

Rmd lines 19082–19101. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19084 | Order: FMSDIT (GRINCR), CUTS with FMSALV, FMSCUT, FMTREM, FMPRUN, growth and mortality, FMMAIN, FMKILL(1), pests, FMKILL(2) | V | `base/grincr.f:227`; `base/gradd.f:118-135`. |
| 2 | 19086–19101 | FMSDIT and FMMAIN steps; FMKILL(1) | V | Batch F1 (`fire/base/fmmain.f`, `fmsdit.f`, `fmkill.f`); not reread in this pass. |

### 12.4 Initialization and inputs

Rmd lines 19102–19105. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19102–19105 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1197-1208` (read; facts). Not reread in this pass. |

#### 12.4.1 Defaults of FMINIT

Rmd lines 19106–19125. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19106–19125 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1197-1208` (read; facts). Not reread in this pass. |

#### 12.4.2 Defaults of the variant, FMVINIT

Rmd lines 19126–19190. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19126–19190 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1197-1208` (read; facts). Not reread in this pass. |

#### 12.4.3 Keywords of the extension, FMIN

Rmd lines 19191–19289. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19191–19289 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1197-1208` (read; facts). Not reread in this pass. |

#### 12.4.4 Stored variables

Rmd lines 19290–19390. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19290–19390 | Statements of the subsection (written from the code in FFE batch F2) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1197-1208` (read; facts). Not reread in this pass. |

### 12.5 Live fuels

Rmd lines 19391–19394. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19391–19394 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.1 Crown component weights

Rmd lines 19395–19400. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19395–19400 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

##### 12.5.1.1 Western equations, FMCROWW

Rmd lines 19401–19463. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19401–19463 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

##### 12.5.1.2 Eastern equations, FMCROWE

Rmd lines 19464–19538. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19464–19538 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.2 Canopy fuel profile, canopy base height and canopy bulk density

Rmd lines 19539–19597. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19539–19597 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

#### 12.5.3 Crown lifting, litterfall and branch breakage

Rmd lines 19598–19655. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19598–19655 | Statements of the subsection (written from the code in FFE batch F3) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1209-1216` (FMCROWW 600 trees, FMCROWE 1,500, FMPOCR 300 stands run against ports). Not reread in this pass. |

### 12.6 Dead fuels

Rmd lines 19656–19659. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19656–19659 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1217-1223` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.1 Initial live and dead fuels, FMCBA

Rmd lines 19660–19721. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19660–19721 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1217-1223` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.2 Decay, duff and the change from hard to soft, FMCWD

Rmd lines 19722–19782. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19722–19782 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1217-1223` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

#### 12.6.3 Moving fuel between classes, FUELMOVE and the activity fuels

Rmd lines 19783–19818. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19783–19818 | Statements of the subsection (written from the code in FFE batch F4) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1217-1223` (FMCWD 60 cases, FMCADD 40 run against ports). Not reread in this pass. |

### 12.7 Snags

Rmd lines 19819–19822. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19819–19822 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1224-1231` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.1 The snag list and new snags, FMSSEE and FMSADD

Rmd lines 19823–19868. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19823–19868 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1224-1231` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.2 Annual change of the snags, FMSNAG

Rmd lines 19869–19979. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19869–19979 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1224-1231` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.3 Debris from falling and breaking snags, CWD1 and CWD2

Rmd lines 19980–20012. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 19980–20012 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1224-1231` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

#### 12.7.4 Crowns of snags, FMSCRO

Rmd lines 20013–20036. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20013–20036 | Statements of the subsection (written from the code in FFE batch F5) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1224-1231` (FMSFALL 400, FMSNGHT 300, FMSNGDK 100, CWD1 300, FMSCRO 200 run against ports). Not reread in this pass. |

### 12.8 Treatments and the harvest interface

Rmd lines 20037–20040. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20037–20040 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1232-1239` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.1 Salvage of snags, FMSALV

Rmd lines 20041–20080. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20041–20080 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1232-1239` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.2 Cut trees, removed crowns and pruning, FMSCUT, FMTREM and FMPRUN

Rmd lines 20081–20125. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20081–20125 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1232-1239` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.3 Pile and jackpot burns and the treatment of the fuels, FMTRET and FMUSRFM

Rmd lines 20126–20153. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20126–20153 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1232-1239` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

#### 12.8.4 Tree records of the extension, FMTRIP, FMCMPR and FMTDEL

Rmd lines 20154–20161. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20154–20161 | Statements of the subsection (written from the code in FFE batch F6) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1232-1239` (read; FMSALV, FMSCUT, FMTRET, FMUSRFM need the option processor, not run). Not reread in this pass. |

### 12.9 Fire behavior

Rmd lines 20162–20165. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20162–20165 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.1 Sequence of the calculation

Rmd lines 20166–20182. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20166–20182 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.2 Keywords of the fire

Rmd lines 20183–20213. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20183–20213 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.3 Wind and moisture

Rmd lines 20214–20260. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20214–20260 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |
| 2 | 20230–20260 | Six FMMOIS versions and their variants (ie 12, ws 4, ut 3, ls 2, sn 2, ne 1); the four presets of `fire/ie/fmmois.f` (4/4/5/10/15/70/70; 8/8/10/15/50/110/110; 12/12/14/25/125/150/150; 16/16/18/50/200/150/150 percent) | V | Checked in this pass: source-list counts (`fire/ie/fmmois.f` also in HI); `fire/ie/fmmois.f:55-93`. |

#### 12.9.4 Selection of the fuel model

Rmd lines 20261–20447. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20261–20447 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.5 Surface fire, FMFINT

Rmd lines 20448–20629. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20448–20629 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.6 Crown fire, FMCFIR

Rmd lines 20630–20724. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20630–20724 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.7 Flame length and scorch height

Rmd lines 20725–20762. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20725–20762 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |
| 2 | 20729–20762 | Scorch height {12.9.7.1} (63/(140 − T)·I^(7/6)/(I + FWIND³)^(1/2), I = BYRAM/60); crown-fire intensity and flame {12.9.7.2} (7744.8, 0.45·I^0.46, 0.2·I^0.667) | V | Checked in this pass: `fire/vbase/fmburn.f:470-472`, `540-542`. (The bounds MAXINT and MININT at `554-555` use 0.21 where FLT uses 0.2; not described in the text.) |

#### 12.9.8 Potential fire, FMPOFL

Rmd lines 20763–20788. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20763–20788 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

#### 12.9.9 Crown fire model of the Canadian variants

Rmd lines 20789–20823. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20789–20823 | Statements of the subsection (written from the code in FFE batch F7) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1240-1253` (FMFINT with FMGFMV and the other fire behavior routines run against ports). Not reread in this pass. |

### 12.10 Fire effects

Rmd lines 20824–20827. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20824–20827 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.1 Mortality of the trees and burning of the crowns, FMEFF

Rmd lines 20828–20954. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20828–20954 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.2 Bark thickness, FMBRKT

Rmd lines 20955–20971. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20955–20971 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |
| 2 | 20957–20963 | FMBRKT: own file per variant, 24 named in the source lists; BT = DBH·B1(ISP) in 19 variants and B1(EQNUM(ISP)) in cs, ls, ne, on and sn | V | Checked in this pass: 24 distinct `fmbrkt.f` files plus `hi/fmbrkt.f` (HI, excluded by decision); EQNUM appears only in the cs, ls, ne, sn and `canada/fire/on` files; `fire/ie/fmbrkt.f:45`, `fire/sn/fmbrkt.f:118`. |

#### 12.10.3 Reconciliation with the base model, FMKILL

Rmd lines 20972–20982. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20972–20982 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |
| 2 | 20974 | FMKILL called twice by GRADD (`fire/base/gradd.f:122`, `135`); ICALL 1: FIRKIL ≤ PROB, ESTUMP, WK2 ≥ FIRKIL, ICR = −FMICR when FMICR < abs(ICR) | P | Checked in this pass: `fire/base/fmkill.f:75`, `79-80`, `86`, `92-94` match, and the calls are at lines 122 and 135, but of `base/gradd.f`; there is no `fire/base/gradd.f` (citation path error). |

#### 12.10.4 Fuel consumption, smoke and mineral soil, FMCONS

Rmd lines 20983–21071. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 20983–21071 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

#### 12.10.5 Soil heating, FMSOILHEAT and FOFEM

Rmd lines 21072–21086. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21072–21086 | Statements of the subsection (written from the code in FFE batch F8) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1254-1263` (FMEFF with FMBRKT for several variants and FMCONS run against ports). Not reread in this pass. |

### 12.11 Carbon

Rmd lines 21087–21090. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21087–21090 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.11.1 Biomass of the trees, FMCBIO

Rmd lines 21091–21110. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21091–21110 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |
| 2 | 21093–21110 | FMCBIO {12.11.1.1}: ABIO from b0 + b1 ln Dcm (group IGRP); RBIO and MBIO ratios (group JGRP); MBIO only at DBH ≥ DBHMIN; 2.5 cm rule; kg to tons; callers FMCRBOUT, FMSCUT, FMSADD | V | Checked in this pass: `fire/base/fmcbio.f:72-101`; callers by grep. |

#### 12.11.2 Pools and the stand carbon report, FMDOUT and FMCRBOUT

Rmd lines 21111–21150. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21111–21150 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.11.3 Carbon of the harvested products, FMCHRVOUT

Rmd lines 21151–21170. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21151–21170 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

### 12.12 Reports and Event Monitor variables

Rmd lines 21171–21172. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21171–21172 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.12.1 Reports

Rmd lines 21173–21211. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21173–21211 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

#### 12.12.2 Event Monitor variables and functions

Rmd lines 21212–21267. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21212–21267 | Statements of the subsection (written from the code in FFE batch F9) | V | Facts `ffe-*` (all hold); `OpenQuestions.md:1264-1271` (FMCBIO with FMCRBOUT and FMCHRVOUT, 300 cases, run against ports). Not reread in this pass. |

## 13 Economics Extension

Rmd lines 21268–21271. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21270 | Pointer paragraph | D | — |
| 2 | 21268–21767 | Citations of the chapter | V | `ver/cites.py`: 168 citations, all resolve. |

### 13.1 Overview

Rmd lines 21272–21303. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21274 | Files in the source lists of 23 variants (22 named); BC and ON link `base/execon.f` | V | `econ/eccalc.f` is in 23 source lists (the 22 named and HI, whose name was removed by decision; the count keeps it); `bin/FVSbc_sourceList.txt:173`, `bin/FVSon_sourceList.txt:191`. |
| 2 | 21276–21291 | File table; ECNCOM and ECNCOMSAVES; option routines | V | Files exist (`econ/*.f`, `pg/ecnput.f`, `pg/ecnget.f`, `base/execon.f`). |
| 3 | 21293 | CHEAPO sets LECON; ECVOLS, ECREMS, ECOUT, ECEND, ECLBL in `base/ecvols.f` | V | `vbase/disply.f:400`, `416`; see 5.1.1. |

### 13.2 Calls in the projection

Rmd lines 21304–21336. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21306–21334 | Call sites: ECINIT `vbase/initre.f:195`; ECIN `4161`; ECSETP `base/fvs.f:148`; ECSTATUS `base/grincr.f:273`, `370`; getIsPretendActive `vbase/cuts.f:381`; ECHARV `vbase/cuts.f:1673`; ECCALC `base/gradd.f:239`; ECNPUT/ECNGET `pg/putstd.f:873`, `pg/getstd.f` | V | Each line holds the stated call (checked in this pass). |
| 2 | 21336 | Order in a cycle; ECVOL tests isEconToBe | V | Call order above; `econ/ecvol.f:40` (not reread). |

### 13.3 Keywords and stored inputs

Rmd lines 21337–21368. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21337–21368 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.3.1 Units of measure and rate changes

Rmd lines 21369–21397. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21369–21397 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21374–21381 | Units of measure: codes 1–7 (TPA, BF_1000, FT3_100, BF_1000_LOG, FT3_100_LOG, PER_ACRE, TPA_1000) and their echo labels | V | Checked in this pass: `common/ECNCOM.F77:12-20`. |

### 13.4 Start of the analysis and the pretend mode

Rmd lines 21398–21421. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21398–21421 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.5 Harvest accumulation

Rmd lines 21422–21481. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21422–21481 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.6 Costs and revenues

Rmd lines 21482–21483. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21482–21483 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.6.1 Appreciation of an amount

Rmd lines 21484–21503. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21484–21503 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.6.2 Thinning costs and harvest revenue

Rmd lines 21504–21552. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21504–21552 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.6.3 Annual, special and establishment items

Rmd lines 21553–21560. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21553–21560 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.7 Economic measures

Rmd lines 21561–21562. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21561–21562 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.1 Present value and net present value

Rmd lines 21563–21593. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21563–21593 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.2 Forest value, benefit cost ratio and realizable rate of return

Rmd lines 21594–21647. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21594–21647 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.3 Internal rate of return

Rmd lines 21648–21661. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21648–21661 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.7.4 Soil expectation value

Rmd lines 21662–21714. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21662–21714 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.8 Event Monitor variables and output

Rmd lines 21715–21716. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21715–21716 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

#### 13.8.1 Event Monitor variables

Rmd lines 21717–21750. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21717–21750 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |
| 2 | 21719–21750 | Event Monitor variables and their indices (DISCCOST 30 … SEV 39, DISCRATE 46 … ECBDFT 50) | V | Checked in this pass: `econ/eccalc.f:42-49` (all 15 indices match; RPRODVAL's parameter is named EC_RPRODVAL). |

#### 13.8.2 Tables

Rmd lines 21751–21756. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21751–21756 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

### 13.9 Interaction with the rest of FVS

Rmd lines 21757–21767. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21757–21767 | Statements of the subsection | V | Economics chapter review (`OpenQuestions.md:1367-1378`): statements read from `econ/`; computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR compiled and compared with the chapter's equations on 400 random inputs each (within 0.05 percent); the extension was not run. Not reread in this pass. |

## 14 Cover Extension

Rmd lines 21768–21771. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21770 | Pointer paragraph | D | — |
| 2 | 21768–22869 | Citations of the chapter | V | `ver/cites.py`: 156 citations, all resolve. |

### 14.1 Overview

Rmd lines 21772–21805. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21774 | Compiled in 19 variants (18 named); cs, ls, ne, sn and the metric variants use the stub | V | `covr/cvcnop.f` is in 19 source lists (the 18 named and HI, kept in the count by decision). |
| 2 | 21776–21803 | File table | V | Files exist in `covr/`, `vcovr/`, `pg/`. |

### 14.2 Calls in the projection

Rmd lines 21806–21815. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21808 | CVGO true with LCOV or the activity 900 | V | `covr/cvgo.f` (not reread). |
| 2 | 21810 | Initial inventory: FVS calls CVBROW then CVCNOP; CVCNOP returns when LCOV false | V | `base/fvs.f:295`, `301`; `covr/cvcnop.f:32`. |
| 3 | 21811 | After a thinning: CVBROW and CVCNOP with LTHIN true | V | `base/grincr.f:336`, `339`. |
| 4 | 21812 | End of cycle: CVBROW after UPDATE and DENSE, CVCNOP after CROWN and CWIDTH | V | `base/gradd.f:180`, `192`, `200`, `250`, `254`, `261`. |
| 5 | 21814 | CVCNOP calls CVCW, CVSHAP, CVCBMS, CVSUM, CVCLAS | V | `covr/cvcnop.f:40-67` (not reread). |

### 14.3 Crown width and crown area

Rmd lines 21816–21817. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21816–21817 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.3.1 Crown width

Rmd lines 21818–21821. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21818–21821 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.3.2 Crown area of the stand

Rmd lines 21822–21839. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21822–21839 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.4 Foliage biomass

Rmd lines 21840–21845. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21840–21845 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.4.1 Variables of the equations

Rmd lines 21846–21872. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21846–21872 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.4.2 Trees of 3.5 inches and larger

Rmd lines 21873–21889. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21873–21889 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21875–21889 | Foliage biomass of trees ≥ 3.5 in, COVOPT 2 {14.4.2.1}: 1.468547, 0.308847, −1.077047, 0.690825, −0.142096, 0.399244; no bias correction | V | Checked in this pass: `vcovr/cvcbms.f:342-346`. |

#### 14.4.3 Trees smaller than 3.5 inches

Rmd lines 21890–21906. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21890–21906 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21892–21906 | Trees < 3.5 in, COVOPT 2 {14.4.3.1}: 1.13178·exp(b1 + b2 ln CL − 0.12975 ln TPA + 0.40350 ln H) | V | Checked in this pass: `vcovr/cvcbms.f:348-350`. |

#### 14.4.4 Equations with the tree age (COVOPT of 1)

Rmd lines 21907–21928. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21907–21928 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |
| 2 | 21909–21928 | COVOPT 1 {14.4.4.1}: 1.06877·exp(… 2.086241 ln D … −0.308847 ln AGE − 0.142069 ln TPA …) and 1.12609·exp(b3 + 0.22823 ln AGE + b4 ln CL − 0.13550 ln TPA); AGE = ITRE + IY(ICYC+1) − IY(1) | V | Checked in this pass: `vcovr/cvcbms.f:320-340`. The TPA coefficient is −0.142069 here and −0.142096 in COVOPT 2, as in the source. |

### 14.5 Crown shape

Rmd lines 21929–21951. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21929–21951 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.6 Crown profile, volume and foliage by height class

Rmd lines 21952–21955. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21952–21955 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.1 Crown dimensions and slabs

Rmd lines 21956–21988. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21956–21988 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.2 The five solids

Rmd lines 21989–22062. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 21989–22062 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.3 Values by height class

Rmd lines 22063–22085. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22063–22085 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.6.4 Canopy closure

Rmd lines 22086–22105. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22086–22105 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.7 Canopy cover statistics display

Rmd lines 22106–22109. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22106–22109 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.8 Shrub models

Rmd lines 22110–22162. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22110–22162 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.1 Site codes

Rmd lines 22163–22216. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22163–22216 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.2 Time since disturbance

Rmd lines 22217–22252. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22217–22252 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.3 Total shrub cover

Rmd lines 22253–22284. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22253–22284 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.4 Probability of occurrence of the species

Rmd lines 22285–22313. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22285–22313 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.5 Height of the species

Rmd lines 22314–22381. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22314–22381 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.6 Cover of the species

Rmd lines 22382–22479. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22382–22479 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.7 Totals

Rmd lines 22480–22517. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22480–22517 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.8 Dormant biomass and twigs

Rmd lines 22518–22547. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22518–22547 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.8.9 Constants of the site

Rmd lines 22548–22672. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22548–22672 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.9 Calibration of the shrub predictions

Rmd lines 22673–22676. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22673–22676 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.1 Calibration by layer

Rmd lines 22677–22736. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22677–22736 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.2 Calibration by species

Rmd lines 22737–22774. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22737–22774 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.9.3 Application of the factors

Rmd lines 22775–22792. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22775–22792 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.10 Successional stage

Rmd lines 22793–22794. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22793–22794 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.10.1 Shrub-dominated stages

Rmd lines 22795–22821. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22795–22821 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

#### 14.10.2 Tree-dominated stages

Rmd lines 22822–22860. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22822–22860 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

### 14.11 Shrub displays

Rmd lines 22861–22869. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22861–22869 | Statements of the subsection | V | Cover chapter review (`OpenQuestions.md:1381-1406`): statements read from `covr/`, `vcovr/` and Moeur (1985); bullets marked tested there used a driver calling the real subroutines (IE arrays). Not reread in this pass. |

## 15 Literature Cited

Rmd lines 22870–22909. Status: *done*. Cross-check of author names cited in the text (lines 1–24128) against the 18 entries of the list.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22872–22909 | Literature Cited covers the works cited in the text | P | Present: Crookston (1990), Crookston and Stage (1991), Crookston and others (2003), Curtis (1982), Dixon (2002), Ferguson and Crookston (1984, 1991), Marquis and Ernst (1992), Moeur (1981, 1985), Reineke (1933), Wykoff and others (1982), Zeide (1983). Cited in the text but not in the list: Westfall and others (2023) (NSVB, 4.7; added to the list as 2024 on 2026-12-17), Lu et al. (2017) and Shaw (2000) and Stage (1968) and Krajicek et al. (1961) (4.10), Schreuder and Hafley (4.2.1.1.2.7, no year), Hann and Scrivani (1987) and Hann and Hanus (2002) (chapter 9, cited from source comments), Monserud (1981, given inline in 4.5.1). |

## Appendix A: Organization of the FVS Source Code

Rmd lines 22910–22927. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22912–22919 | METRIC and FIRE/CFIM omitted because they "are not used in any production variants" | P | BC and ON, built by `make Canada` (`bin/makefile` CANprgs), compile 59 files of `metric/` (BC) and link the 12 files of `fire/cfim/` (`bin/FVSbc_sourceList.txt`, `bin/FVSon_sourceList.txt`); the statement holds only if BC and ON are not counted as production variants. |
| 2 | 22921–22925 | COMMON at two levels; BIN contents; the makefile passes git version, organization, branch, hash and date (-DFVS_GIT_VERSION …); FVSvar_buildDir | V | `bin/makefile:69-105`. |

### Directories containing files that are used in all executables

Rmd lines 22928–22966. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22928–22966 | Directories used in all executables | V | All listed directories exist (case-insensitive match). |

### Directories containing variant-specific files

Rmd lines 22967–23105. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 22967–23105 | Variant directories | V | All listed directories exist. `hi/` is not listed (removed by decision) and `githooks/`, `working/` and `FvsProcessingDocumentation/` are top-level directories that the appendix does not list. |

### Directories for extensions

Rmd lines 23106–23232. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23106–23232 | Extension directories | V | All listed directories exist (124 `FVS/…` entries in the three tables, none missing). |

## Appendix B: Stand Visualization (SV)

Rmd lines 23233–23236. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23235 | SV component writes files for SVS (McGaughey 2002) | V | `base/svout.f`; reference N. |

### FVS and SV representations of a stand

Rmd lines 23237–23246. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23239–23246 | SVNTR: object trees = integer part of PROB plus one when a uniform draw (SVRANN) is below the fraction | V | `base/svntr.f` (for PROB ≤ 1 the integer part is 0 and the draw uses PROB itself). |

### SV Object Types

Rmd lines 23247–23258. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23249–23258 | Object trees, snags, SVSNAGE with FMSFALL, CWD objects from the FFE pools, FMSVOUT from FMEFF | V | `base/svsnage.f`, `base/svcwd.f`; earlier Appendix B review (`OpenQuestions.md:1536-1544`). |

### Programming and Data

Rmd lines 23259–23330. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23261 | Common blocks SVDEAD, SVDATA, SVRCOM | V | `common/SVDEAD.F77`, `SVDATA.F77`, `SVRCOM.F77`. |
| 2 | 23263 | 32 SV source files in base and vbase | V | `ls base/sv*.f vbase/sv*.f` = 32. |
| 3 | 23265–23330 | Table B-1: SVINIT, SVKEY (INITRE); SVSTART, SVOUT (FVS); SVOUT (GRINCR); SVCUTS (CUTS); SVTDEL (TREDEL); SVCMP1–3 (COMPRS); SVTRIP (TRIPLE); SVMORT, SVESTB (GRADD) | V | `CALL` statements in those files; SVCMP1–3 are also called by TREDEL and SVOUT also by CUTS, SVCUTS and SVSTART (not in the table). |

## Appendix C: Database Output Table Reference

Rmd lines 23331–24398. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 23331–24398 | Column names and types of the 45 tables are those of the CREATE TABLE statements | V | Script comparison of the 45 tribbles with the CREATE TABLE statements of \`dbsqlite/\` and \`vdbsqlite/\` (9 tables through a table-name variable): 872 columns, 0 differences in name, order or type. Descriptions come from the Crookston guide (not checkable against code). |

### Base FVS System Tables

Rmd lines 24399–24399. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24399–24399 | Heading | D | — |

#### FVS_Cases

Rmd lines 24400–24406. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24400–24406 | Columns, types, source file, keyword and control variable of FVS_Cases | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Summary

Rmd lines 24407–24413. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24407–24413 | Columns, types, source file, keyword and control variable of FVS_Summary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Summary2

Rmd lines 24414–24420. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24414–24420 | Columns, types, source file, keyword and control variable of FVS_Summary2 | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Compute

Rmd lines 24421–24427. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24421–24427 | Columns, types, source file, keyword and control variable of FVS_Compute | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_TreeList

Rmd lines 24428–24434. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24428–24434 | Columns, types, source file, keyword and control variable of FVS_TreeList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_CutList

Rmd lines 24435–24441. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24435–24441 | Columns, types, source file, keyword and control variable of FVS_CutList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_ATRTList

Rmd lines 24442–24448. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24442–24448 | Columns, types, source file, keyword and control variable of FVS_ATRTList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_CalibStats

Rmd lines 24449–24455. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24449–24455 | Columns, types, source file, keyword and control variable of FVS_CalibStats | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_StrClass

Rmd lines 24456–24462. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24456–24462 | Columns, types, source file, keyword and control variable of FVS_StrClass | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Stats_Species

Rmd lines 24463–24469. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24463–24469 | Columns, types, source file, keyword and control variable of FVS_Stats_Species | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Stats_Stand

Rmd lines 24470–24476. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24470–24476 | Columns, types, source file, keyword and control variable of FVS_Stats_Stand | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_InvReference

Rmd lines 24477–24483. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24477–24483 | Columns, types, source file, keyword and control variable of FVS_InvReference | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Error

Rmd lines 24484–24491. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24484–24491 | Columns, types, source file, keyword and control variable of FVS_Error | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Climate Extension Table

Rmd lines 24492–24492. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24492–24492 | Heading | D | — |

#### FVS_Climate

Rmd lines 24493–24500. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24493–24500 | Columns, types, source file, keyword and control variable of FVS_Climate | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Fire and Fuels Extension Tables

Rmd lines 24501–24501. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24501–24501 | Heading | D | — |

#### FVS_Fuels

Rmd lines 24502–24508. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24502–24508 | Columns, types, source file, keyword and control variable of FVS_Fuels | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_PotFire

Rmd lines 24509–24515. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24509–24515 | Columns, types, source file, keyword and control variable of FVS_PotFire | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_PotFire_East

Rmd lines 24516–24522. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24516–24522 | Columns, types, source file, keyword and control variable of FVS_PotFire_East | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_PotFire_Cond

Rmd lines 24523–24529. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24523–24529 | Columns, types, source file, keyword and control variable of FVS_PotFire_Cond | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Consumption

Rmd lines 24530–24536. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24530–24536 | Columns, types, source file, keyword and control variable of FVS_Consumption | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_BurnReport

Rmd lines 24537–24543. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24537–24543 | Columns, types, source file, keyword and control variable of FVS_BurnReport | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Mortality

Rmd lines 24544–24550. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24544–24550 | Columns, types, source file, keyword and control variable of FVS_Mortality | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_SnagSum

Rmd lines 24551–24557. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24551–24557 | Columns, types, source file, keyword and control variable of FVS_SnagSum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_SnagDet

Rmd lines 24558–24564. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24558–24564 | Columns, types, source file, keyword and control variable of FVS_SnagDet | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Carbon

Rmd lines 24565–24571. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24565–24571 | Columns, types, source file, keyword and control variable of FVS_Carbon | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Hrv_Carbon

Rmd lines 24572–24578. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24572–24578 | Columns, types, source file, keyword and control variable of FVS_Hrv_Carbon | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Down_Wood_Vol

Rmd lines 24579–24585. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24579–24585 | Columns, types, source file, keyword and control variable of FVS_Down_Wood_Vol | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Down_Wood_Cov

Rmd lines 24586–24592. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24586–24592 | Columns, types, source file, keyword and control variable of FVS_Down_Wood_Cov | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_CanProfile

Rmd lines 24593–24600. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24593–24600 | Columns, types, source file, keyword and control variable of FVS_CanProfile | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Economics Extension Tables

Rmd lines 24601–24601. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24601–24601 | Heading | D | — |

#### FVS_EconSummary

Rmd lines 24602–24608. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24602–24608 | Columns, types, source file, keyword and control variable of FVS_EconSummary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_EconHarvestValue

Rmd lines 24609–24616. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24609–24616 | Columns, types, source file, keyword and control variable of FVS_EconHarvestValue | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Dwarf Mistletoe Tables

Rmd lines 24617–24617. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24617–24617 | Heading | D | — |

#### FVS_DM_Spp_Sum

Rmd lines 24618–24624. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24618–24624 | Columns, types, source file, keyword and control variable of FVS_DM_Spp_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_DM_Stnd_Sum

Rmd lines 24625–24631. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24625–24631 | Columns, types, source file, keyword and control variable of FVS_DM_Stnd_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_DM_Sz_Sum

Rmd lines 24632–24639. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24632–24639 | Columns, types, source file, keyword and control variable of FVS_DM_Sz_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Root Disease Tables

Rmd lines 24640–24640. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24640–24640 | Heading | D | — |

#### FVS_RD_Sum

Rmd lines 24641–24647. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24641–24647 | Columns, types, source file, keyword and control variable of FVS_RD_Sum | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_RD_Det

Rmd lines 24648–24654. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24648–24654 | Columns, types, source file, keyword and control variable of FVS_RD_Det | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_RD_Beetle

Rmd lines 24655–24662. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24655–24662 | Columns, types, source file, keyword and control variable of FVS_RD_Beetle | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### Regeneration Establishment Tables

Rmd lines 24663–24663. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24663–24663 | Heading | D | — |

#### FVS_Regen_Sprouts

Rmd lines 24664–24670. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24664–24670 | Columns, types, source file, keyword and control variable of FVS_Regen_Sprouts | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Regen_SitePrep

Rmd lines 24671–24677. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24671–24677 | Columns, types, source file, keyword and control variable of FVS_Regen_SitePrep | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Regen_HabType

Rmd lines 24678–24684. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24678–24684 | Columns, types, source file, keyword and control variable of FVS_Regen_HabType | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Regen_Tally

Rmd lines 24685–24691. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24685–24691 | Columns, types, source file, keyword and control variable of FVS_Regen_Tally | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_Regen_Ingrow

Rmd lines 24692–24699. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24692–24699 | Columns, types, source file, keyword and control variable of FVS_Regen_Ingrow | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

### FIA Volume and Biomass Tables

Rmd lines 24700–24700. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24700–24700 | Heading | D | — |

#### FVS_FIAVBC_Summary

Rmd lines 24701–24707. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24701–24707 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_Summary | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_FIAVBC_TreeList

Rmd lines 24708–24714. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24708–24714 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_TreeList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_FIAVBC_CutList

Rmd lines 24715–24721. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24715–24721 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_CutList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

#### FVS_FIAVBC_ATRTList

Rmd lines 24722–24729. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24722–24729 | Columns, types, source file, keyword and control variable of FVS_FIAVBC_ATRTList | V | Columns and types match the CREATE TABLE statement (script, 0 differences); source file and keyword from the earlier Appendix C audit (\`OpenQuestions.md:1116\`). |

## Appendix D: Keywords

Rmd lines 24730–24775. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24730–24775 | Keyword record layout and the six groups of the guide; keywords outside the groups | N | From the keyword reference guide (external). |
| 2 | 24730–24775 | Every keyword of the appendix exists in a keyword table of the source | V | Script over the 358 keyword names of the appendix: all occur as keyword strings in the source except ORGVOL and POINTGRP (both flagged in their rows as guide names not in the source; PTGROUP is TABLE(142) of \`base/keywds.f\`) and XSALVAGE (the disabled \`xSALVAGE\` of TABLE(30)). |
| 3 | 24730–24775 | IF: expression length and default wait from the source (MXEXPR 2000; IWAIT 1) | V | \`common/OPCOM.F77:11\`; \`base/evif.f:57-58\`. |

### Program Control

Rmd lines 24776–24803. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24776–24803 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Stand and Tree Information

Rmd lines 24804–24831. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24804–24831 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Growth and Mortality Modifiers

Rmd lines 24832–24875. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24832–24875 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Thinning Keywords

Rmd lines 24876–24913. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24876–24913 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Volume Controls

Rmd lines 24914–24936. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24914–24936 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Input/Output Control Keywords

Rmd lines 24937–25026. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 24937–25026 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Event monitor keywords

Rmd lines 25027–25047. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25027–25047 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Forest health

Rmd lines 25048–25053. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25048–25053 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Forest health keywords of the guide

Rmd lines 25054–25073. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25054–25073 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Dwarf Mistletoe Extension keywords

Rmd lines 25074–25095. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25074–25095 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Western Root Disease Extension keywords

Rmd lines 25096–25149. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25096–25149 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Forest health entries of the source keyword table

Rmd lines 25150–25164. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25150–25164 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Extension keyword tables in no source list

Rmd lines 25165–25192. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25165–25192 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Economics

Rmd lines 25193–25222. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25193–25222 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Cover

Rmd lines 25223–25254. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25223–25254 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Regeneration Establishment

Rmd lines 25255–25294. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25255–25294 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Fire and Fuels Extension

Rmd lines 25295–25365. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25295–25365 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Climate Extension

Rmd lines 25366–25385. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25366–25385 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### ORGANON

Rmd lines 25386–25404. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25386–25404 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

### Other

Rmd lines 25405–25410. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25405–25410 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

#### Keywords of the source table and of the guide that do not match

Rmd lines 25411–25433. Status: *done*.

| # | Rmd line | Statement | Result | Evidence / note |
|---|---|---|---|---|
| 1 | 25411–25433 | Keywords of the group: names exist in the source tables; descriptions from the guide | V | Name check by script (see the Appendix D heading); descriptions are the guide's text (not checkable against code); rows that cite a file were read in the earlier Appendix D audit (\`OpenQuestions.md:1423-1484, 1493-1516\`). |

