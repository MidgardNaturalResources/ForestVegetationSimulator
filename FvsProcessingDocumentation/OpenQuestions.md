# Open Questions

Open items for `ModelStructure_FVS.Rmd` and related documentation. Confidence: [H] verified in code, [M] partly verified, [L] suspected.

The items are grouped by model component, in the order of the chapters of `ModelStructure_FVS.Rmd`. Sections and items were moved without changes to their wording; the earlier section headings are kept, one level lower, and the table "Earlier location of each section" at the end gives where each one was. Lines that begin with "verification.md" were added from `verification.md` (commit a905a3a).

## 1. General and process items

### Process notes
- `FvsProcessingDocumentation/stop-hook-git-check.sh` is a copy of the session stop hook placed there for review. It is untracked; decide whether to commit it, delete it, or exclude it.
- Standing instruction: ask for approval before any file change, commit, or push.
- Coefficient values (the user's decision of 2026-12-17): fitted regression coefficients are removed from the equations, tables and text of the Rmd and replaced with symbols and the file and lines where the values are. Kept: limits and thresholds, default values, base ages, breast height, unit conversions, centering constants, constants of the structure of an equation (for example the Reineke exponent 1.605), scale factors and published reference tables. The Scribner tables of the OSU volume equations were replaced with a citation of `organon/voleqns.f:963-977`. The constants of the published fire behavior models (Rothermel, Albini, Van Wagner, the crown fire initiation and spread model and the Canadian fire behavior prediction system) were removed by the user's decision of 2026-12-18: the equations of sections 12.9.3 to 12.9.9 and 12.10.4.5 use the symbols κ with the file and lines of each constant; unit conversions, limits, flags of the code and defaults stay. The HI variant is not referenced in the Rmd (the user's statement of 2026-12-18); the counts of variants and source lists in the Rmd exclude it.

### Other open items
- [M] `ICL6` comment conflict: `CONTRL.F77` says ADDFILE reference; `fvs.f` sets -99 at completion. The table keeps "-99 = complete".
- [H] `common/ARRAYS.F77` comment for `IND` is inverted ("IF IND(I)=1, TREE I IS THE LARGEST TREE"); `rdpsrt.f` shows IND(1) is the largest. Code comment, not edited.
- Section 12 `db-all-tables` (database output table list) has not been audited. Higher priority given SQLite use.
- Interface repo `rfvsOverview.Rmd` stop-point fixes and replacement stop-points PNG are with another session.

### Upstream sync of October 2026 (merge f05b028): code concerns and open items
Documentation updated for this sync: MAXTRE for OC and OP (3000), FVS_Summary2 columns, event monitor variables BGMD, AGMD and LOCCODE, REVISE, MAIN and the `--version` / `--build-info` options, `fvsGetVersion` and `fvsGetBuildInfo`, the `bin/` description, and the INTREE decay code rule.
> verification.md records two statements of the Rmd that still give other MAXTRE values: section "3.7.1 Final initialization subroutines", row 9 (X, "2000 in the ORGANON-FVS variants"), and the array table "Regeneration Establishment", row 2 (X, "3000 in all variants"). MAXTRE is 4000 in BC and 6000 in ON and HI (`canada/bc/PRGPRM.F77:9`, `canada/on/PRGPRM.F77:10`, `hi/common/PRGPRM.F77:9`).
  - Resolved for section 3.7.1: the text now gives MAXTRE as 3000 in most variants, 4000 in BC and 6000 in ON, and MAXTP1 as MAXTRE+1 (`ie/common/PRGPRM.F77:9`, `canada/bc/PRGPRM.F77:9`, `canada/on/PRGPRM.F77:10`, `base/fvs.f:342`). The array table "Regeneration Establishment" (Chapter 4) is still open.
Correction to the sync report: the five new columns (`ZeideSDI`, `ReinekeSDI`, `SDIMax`, `RDSDI`, `GMD`) were added to FVS_Summary2 (DBSSUMRY2), not FVS_Summary.

Code concerns (for the code maintainers; not changed here):
- `MAXTRE` is now 3000 in OC and OP, but the ORGANON arrays are still dimensioned 2000 (`organon/execute2.f`, `organon/crngrow.f`, `ITEM(2000)` in `oc/cratet.f` and `op/cratet.f`, and `DO I = 1, 2000` loops in `oc/dgdriv.f`). A stand with more than 2000 tree records could overrun them (about 70 percent likely to be a real risk; no guard was found).
- `base/apisubs.f` maps `agmd` to 237, the same code as `rfolcrb`; ALGKEY and EVTSTV use 238 for AGMD (about 90 percent a bug).
- `vdbsqlite/dbssumry.f` (DBSSUMRY2): in the after-treatment row, `RDSDI` is `REAL(IOSDI)/BTSDIX`, the before-thinning maximum SDI, while `SDIMax` in that row uses `ATSDIX` (about 65 percent unintended). The Rmd text describes RDSDI only as SDI divided by the maximum SDI.
- `vbase/revise.f` says it returns the build date but returns the date of the last git commit (`FVSVER_DATE`, from `git log -1`).

Documentation items not yet done:
- `FVS_InvReference` gained `LocationCode` and `SDIType` columns; the table is not described in the Rmd.
- FIA merchantability defaults moved into INITRE (`MRCHLMTS`, `SETCUBICDFLTS`, with the FIAVBC keyword no longer setting them); not described in the Rmd.
- `MAXTRE_IMPACT_ANALYSIS.md`: only the current-status lines were updated; the analysis and recommendations still assume OC/OP at 2000 and HI at 5000.
- The repository `CLAUDE.md` mentions `tests/test.py`, which was deleted (a new `tests/check_test_results_US.sh` exists).
- Appendix A: the "FVS/FIRE/COMMON" row should be `fire/base/common`.
- `tools/check_doc_names.py`: planned improvements (record PARAMETER values, parse free-form `.f90` routines, record SQLite CREATE TABLE columns); `baseline.json` still describes the pre-sync tree and should be regenerated with `--update-baseline` after these edits are committed.

## 2. Program structure, initialization and calibration (Chapters 1 to 3)

### Pre-cycle accuracy pass (Chapters 1-3)

#### Batch C: variant dependence
- [M] CRATET call order is variant specific. In IE, FINDAG is called only for species 18, 20, 21, before DGDRIV. The text places FINDAG after DGDRIV for all trees.
  - Resolved: the text already placed FINDAG by variant (before DGDRIV in BC, CI, CR, EM, IE, TT and UT; after it in KT, where FINDAG is a dummy; not called in AK). The FINDAG paragraph now says that FINDAG estimates an age only for records with no age, and only for species 18, 20 and 21 in IE and 11, 12, 13 and 15 in BC (`ie/cratet.f:544-565`, `canada/bc/cratet.f:569`, `cr/cratet.f:541`, `kt/findag.f`).
- [M] Check RCON entry points (DGCONS, HTCONS, REGCON, MORCON, CRCONS), the MBACAL skip for bare ground, and the SDICHK call in another variant (e.g. sn, ec, oc).
  - Resolved: DGCONS, HTCONS, REGCON, MORCON and CRCONS are entries of `dgf.f`, `htgf.f`, `regent.f`, `morts.f` and `crown.f` in every variant (text unchanged). Corrected: in a bare ground run CRATET does not call MBACAL, but DENSE, which CRATET calls, does (`sn/cratet.f:97-106`, `base/dense.f:63`); CRATET calls SDICHK in every variant when the stand has tree records (`sn/cratet.f:606-624`).

#### Batch D: needs verification
- [L] GENRPT: "over 200 reports converts the scratch file to a permanent file" (no `200` found in `base/genrpt.f`).
  - Resolved: the sentence now says that entry GENPRT copies the reports to the main output file and closes the file with status 'delete' (`base/genrpt.f:67-98`). JONEWF (unit 92), which is not in the code, was removed from the file table of section 2 and from Table 3-1.
  - verification.md, section "3.1.1 Input and output file subroutines", row 3: X (contradicted). GENRPT closes the scratch file with `status='delete'` whatever the number of reports (`base/genrpt.f:96`; verification.md cites line 94).
- [M] Table 3-1 unit numbers vs BLKDAT and extension DATA statements (scripted comparison). Spot checks agree. BGC rows may be obsolete.
  - Partly resolved: JOMPDK (unit 9) and JONEWF (unit 92), which are not in the code, were removed, and the common block of JOSCRT was corrected to GENRCM (declared in `base/genrpt.f`). Still open: whether to keep the rows of the retired BGC extension (`vbase/initre.f:4050-4057`), the CRUZFILE row (keyword removed, `vbase/initre.f:4513`) and the rows of extensions that no `bin/FVS*_sourceList.txt` compiles (budworm, blister rust, western pine beetle, mountain pine beetle, tussock moth, Douglas-fir beetle).
  - Resolved: the BGC and other leftover rows were removed, and the units of the 29 rows that remain were compared with the assignments in the compiled sources (DATA statements of BLKDAT and the extensions, `rd/rdinit.f:182` for IRGEN, `vbase/initre.f:2963-2964` for JOCALB). All agree except IBBOUT: its unit 27 is commented out (`rd/rdin.f:2600`) and RDBOUT gets the unit JOSCRT (93) from GETLUN (`rd/rdbout.f:109`, `base/genrpt.f:52-60`); the row now says so.
- [M] Table 3-2 default suffixes vs FILOPN.
  - Resolved, no change: the suffixes agree with `base/filopn.f:188`, `204`, `217`, `230` and `base/intree.f:174`.
- [M] Section 3.4 event monitor flow (EVIF, EVCOMP, EVTHEN/EVEND in EVTACT): names exist, flow not read line by line.
  - Resolved, no change: the flow agrees with `base/evif.f` (EVEND when an IF is still open; message FVS10 and EVCOMP when IEVT exceeds MAXEVT, 150 in `common/OPCOM.F77:10`) and `base/evtact.f` (EVTHEN at line 78, EVEND at lines 246-266).
- [M] Section 3.5 flow: DBSIN, DBSSTANDIN/DBSTREESIN, INTREE; PROCESS keyword behavior (INTREE "at least once" logic, `initre.f` ~l.269).
  - Resolved: the INTREE "at least once" logic agrees with `vbase/initre.f:263-276` (text unchanged). The SQL failure sentence was corrected: RCDSET raises ICCODE to 2 and FVS goes on processing the stand; the code becomes exit status 20 (`dbsqlite/dbsin.f:327`, `base/rcdset.f`, `base/main.f90:39-47`).
- [M] BGCIN appears only as a stub (`base/exbgc.f`). Decide whether to remove it from the keyword-routine list (~65% it should go).
  - Resolved: BGCIN was removed from the list of extension keyword processors (`vbase/initre.f:4050-4057`).
  - verification.md, section "3.3.1.2 Keyword records that transfer control to another part of FVS for processing", row 2: P. INITRE calls the other 13 keyword processors; BGCIN is retired (`vbase/initre.f:4055-4056`, "BGC EXTENSION HAS BEEN RETIRED").
- [M] Section 3.7 says FVS calls NATCRZ for cycle 0 output. No such call in `fvs.f` or base routines (only `canada/on/cuts.f`). About 85% likely wrong.
  - Resolved: the NATCRZ clause was removed; the text now says that FVS does not call NATCRZ and that the CRUZFILE keyword was removed (`vbase/initre.f:4513`).
  - verification.md, section "3.7.1 Final initialization subroutines", row 7: X (contradicted). There is no CALL NATCRZ in `base/fvs.f`; the only call is `canada/on/cuts.f:1369`, and ON compiles `vbase/cuts.f` (`bin/FVSon_sourceList.txt:107`).
- [M] DFBINV: the code comment says "dead DFB/acre". The wording "Douglas-fir beetle: dead trees per acre" is about 70% likely correct.
  - Resolved: the text now says trees per acre of Douglas-fir recorded as killed by the beetle in the damage codes of the inventory (`dfb/dfbinv.f:6`, `28-37`).
- [M] `DBSCASE(2)` (updates sampling weight and groups in the cases table) is not described yet.
  - Resolved, no change: Chapter 11 already describes DBSCASE(2), and the description agrees with `dbsqlite/dbscase.f:108-131` and `vbase/initre.f:342`.

#### SQLite-first rewrite
Done: Sections 3.1, 3.2, 3.5, the Main FVS Routine list entry, and the Chapter 11 input workflow and examples now describe DSNIN/STANDSQL/TREESQL/%StandID% and the FVS_StandInit/FVS_TreeInit convention.
- [M] `STDIDENT` usage in the revised landscape example was not checked against a test keyword file.
  - Resolved, no change: the STDIDENT records of the landscape example agree with `tests/FVSie/iet01.key:4-5` and `vbase/initre.f:975-1007`.

### Height-diameter calibration and height dubbing (CRATET)

Text revised: "Calibrate height-diameter equation and dub missing heights". The calibration sample, K1 test, intercept formula, IABFLG rule, LHTDRG defaults and the NOHTDREG keyword were read directly in the code (`facts.json`, ids beginning `htdbh-`).

Existing text corrected:
- "Only equations of the form {3.6.2.3.1} can be calibrated" is not true for KT (square-root regression), BC (metric form) and ON (the intercept is calculated, but dubbing uses HTONT).
  - Resolved: verified in the code; the Rmd text gives these exceptions.
- "At least 3 measured heights" applies to trees meeting the height, top and minimum diameter conditions; the minimum diameter is 5.0 inches in AK, HI, OP, WC and PN and for some species in other variants.
  - Resolved: verified in the code; the minimum diameter table of the Rmd agrees for the variants it covers (HI is not documented in the Rmd since commit 84117e67).

Not verified (the text states only what was read, or says "some species"):
- The code observations of this list (WS, CI, SO, CR, CA and OC, ON) were moved to section 15, Potential code bugs.
- The small-tree equations for trees below 5.0 inches in BM, EC, HI, OP, PN, SO, WC and WS were not written out; the species-to-HTT1 mapping for HI and OP was not checked.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives the lines of the tests of D below 5.0 inches in CRATET of BM, EC, OP, SO, WC (with PN) and WS (`bm/cratet.f:316`, `wc/cratet.f:443`, and the others). HI is not documented in the Rmd since commit 84117e67.
  - BM (2026-12-18, the code as the reference): the Rmd now describes the forms of the small-tree heights of BM, the exponential form of PY and YC and the linear form of CW and OH below 5.0 inches, and the form of PP and OS below 3.0 inches with the crown ratio class (`bm/cratet.f:383-404`, `489-508`), without coefficient values.
- OC and OP: the internal behavior of ORGANON subroutine PREPARE on heights was not read.
  - Resolved: the height handling of PREPARE is described in the section on OC and OP heights (`organon/start2.f:225-226`, `organon/prepare.f:119-141`).
- The Curtis-Arney coefficients (P2, P3, P4) and the join diameters by species were not tabulated.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives the DATA statements of each HTDBH file (for example `bm/htdbh.f:65-124`, `pn/htdbh.f:77-201`) and of the AK arrays HTT11 to HTT13 (`ak/blkdat.f:275-296`).

### Crown ratio dubbing (CROWN, DUBSCR, CRATET)

Text revised: "Dub missing crown ratios", the DUBSCR paragraph in the REGENT auxiliary subroutines, and the AK bound in "Computing crown ratio change and crown width". Facts in `facts.json` have ids beginning `crown-`.

Existing text corrected:
- "CROWN calls DUBSCR for some small sized trees and dead trees" is not true for CR, CS, LS, NE and ON (DUBSCR is never called; CR compiles an unused `cr/dubscr.f`) or for the live trees of SN (DUBSCR is called for dead trees only).
  - Resolved: verified in the code (no CALL DUBSCR in the `crown.f` of CR, CS, LS, NE and ON); the Rmd text gives these exceptions.
- DUBSCR is called by REGENT only in IE, KT, EM and BC, not "in some variants" in general.
  - Resolved: verified in the code; the Rmd text says so.
- The 1 percent per year bound on the crown ratio increase does not hold for AK (3 percent per year, `ak/crown.f`).
  - Resolved: verified (`ak/crown.f:322`); the Rmd text says so.

Code observations: moved to section 15, Potential code bugs.

Not documented (the text states only what was read):
- The coefficient values of CROWN (BCR, Weibull, C0 and C1 arrays) and DUBSCR (BCR, CRSD arrays) are not transcribed.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The crown model table gives the lines of the CROWN arrays by variant, and the DUBSCR paragraph now gives the DATA statements of each DUBSCR file (for example `ie/dubscr.f:46-85`).
- The species equations in GEMCR (CR), the SN mean crown ratio function types 2 to 5, the NI-type constants by habitat type, the BC V3 subroutine CRNMD, and the ORGANON crown model (PRDCR) are not written out.
  - Closed by the user's decision of 2026-12-17 (these were in the coefficient group of the questions): the equations are not written out further. The Rmd names `cr/gemcr.f`, gives the SN forms with MCREQN, describes CRNMD (`canada/bc/crown.f:730-779`) and names PRDCR (`organon/prepare.f`).
- Whether a CRNMULT keyword for cycle 1 is applied at the dubbing was not traced through OPFIND (`ICYC` is 1 during CRATET).
  - Resolved by the trace: yes, when a crown ratio is missing; the record is then marked done and is not applied again in cycle 1 (`base/fvs.f:176`, `181`, `197`; `ie/cratet.f:533`; `ie/crown.f:216-221`; `base/opmerg.f:62`). The sentence was added to the CRNMULT paragraph.
- The density variables (BA, RELDEN, PCT) at the time of dubbing depend on the DENSE call and the back-dating setting; they were not traced for each variant.
  - Resolved by the trace: in every variant CRATET calls DENSE with LBKDEN = (IDG < 2), then CROWN when a crown ratio is missing, with no DENSE call between them; the dubbing therefore uses the backdated density when IDG is 0 or 1 and the current density when IDG is 2 or 3 (for example `ie/cratet.f:217-219`, `533`; the same order in the 23 other CRATET files). Found on the way: BC and ON compile `metric/base/dense.f`, which does not calculate PTPAA and PRDA and adds to the Zeide sum only when LZEIDE is true; a bullet was added to the DENSE section.
- The IE and EM crown models by species use the flags set in `ie/crown.f` and `em/crown.f`; the Weibull species of EM and IE were not tabulated.
  - Resolved, no change: the table of crown models by variant lists them, and it agrees with the flags. IE uses the Weibull model for the species that are not NI, CR or PI/JU species (UTTVAR: LM, PY, AS, MM, PB; `ie/crown.f:301-309`); EM uses it for the EMVAR and UTTVAR species (WB, WL, DF, LM, LP, ES, AF, PP, AS, PB, OS; `em/crown.f:239-250`, `341-366`).

### Growth calibration (DGDRIV, REGENT), randomization and multipliers

Text revised: "Calibrate growth equations". Facts in `facts.json` have ids beginning `calib-`.

Existing text and manual statements that differ from the code:
- The Rmd and Dixon (2002) section 7.2 describe the scale factor as a weighted average between the median ratio of observed to predicted values and 1.0. The code uses no median. The diameter factor is a PROB-weighted regression and ratio estimator of the mean ln residual blended by DIST, shrunk with an empirical Bayes weight; the small-tree height factor is a ratio of PROB-weighted means with no weight.
  - Resolved: the Rmd text no longer mentions a median.
- Dixon (2002) section 6.4.1 gives the attenuation goal as half the difference between the factor and one. The code attenuates the ln term toward half its initial value, so the factor goal is its square root (2.0 gives 1.41, not 1.5).
  - Resolved: the Rmd text gives the square root goal (2.0 gives 1.41).
- Dixon (2002) section 4.2.1 gives a diameter threshold of 3.0 inches for all variants. The code uses 5.0 in CS and LS, species values in CR and UT, and 1.0 for some species in CI, EM and IE.
  - Resolved: the Rmd text gives the thresholds by variant.
- Dixon (2002) section 6.4.2 describes a Marsaglia-Bray generator with three seeds. `base/rann.f` is a one-seed multiplicative congruential generator.
  - Resolved: the Rmd text describes the one-seed generator of `base/rann.f`.
- Dixon (2002) section 6.5.2.2 lists READCORH as applied before calibration; in the code it changes only the large-tree height constant, which is not calibrated.
  - Resolved: the Rmd text says that READCORH adds to the constant of the large-tree height growth model.
- The old Rmd text on the order of FINDAG and AVHT40 in CRATET held only for some variants.
  - Resolved: the Rmd text gives the order by variant (see Batch C above).

Code observations: moved to section 15, Potential code bugs.

Not documented (the text states only what was read):
- The DGSCOR error computation and its taper at large predicted DDS were not described in the text.
  - Resolved: step 3 of the DGDRIV tree loop (section "Calibration terms, multipliers and the steps of DGDRIV") describes the draw, the redraw beyond DGSD standard deviations and the taper between ln(DDS) of 4.0 and 5.0 (`base/dgscor.f`).
- The Climate-FVS multiplier WK4 and the mistletoe factor on diameter growth; FIXDG and FIXHTG were taken from the manual.
  - Resolved: the DGDRIV tree loop describes CLGMULT and WK4 (17 variants and PN; the count was corrected from 18) and the factor MISDGF (`ie/dgdriv.f:153`, `239`), and the FIXDG and FIXHTG paragraphs of GRINCR are written from the code (`base/grincr.f:492-519`).
- How ORGANON calibrates diameter growth in OC and OP.
  - Resolved: the section "ORGANON diameter growth calibration (OC and OP)" describes it, and the two statements of the CRATET section that said it was not described now point to it.
- The PSIGSQ and SIGMAR arrays and the equations of the small-tree height models by variant.
  - Resolved in part: the small-tree height equations of every variant are in section 4.2.1.2.4 (`#sec-small-ht`); the arrays PSIGSQ and SIGMAR are given by name only.
- How a RANNSEED seed carries across several stands in one run.
  - Resolved: a RANNSEED seed replaces the stored seed SS and nothing resets it, so the stands that follow restart from the last seed given (`base/rann.f:56-60`, `vbase/initre.f:181`); the sentence was added to the RANNSEED paragraph.
- The meaning of the IDG and IHTG codes beyond the conversion in CRATET.
  - Resolved: the codes are defined in the table of the GROWTH keyword fields of Chapter 3 (`common/CONTRL.F77:134-141`, `common/HTCAL.F77:26`).

## 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4)

### Cycle phase (Chapter 4) vs code
Done (Batches 1-2): NATCRZ, BGCFVS and SYSTEM keyword statements removed; stop points 1-6, ECSTATUS, ECCALC, second FMKILL, RDMN2/RDTRP/FMSDIT added; FIA-VBC and DBS summary calls added; VARMRT variant list (ACD, WS added); end-of-cycle flow; tree list compression thresholds (40%, 70%/30%, MXRR/2); CWCALC locations (VIE, HI, LS). Verified as written: MORTS 55%/85% SDI thresholds, 0.1" QMD tolerance, 10 passes, 1 ft2 BA tolerance; 1/300-acre plots; minimum 50 plots (MINREP default; ESTAB keyword minimum 20); NC 5-year small-tree basis; BREAK in GGCOM.
Open:
- [M] SYSTEM keyword: not found in the base keyword table (`base/keywds.f`); only `metric/ppbase/ppin.f` lists it. Statements removed (about 85% confident).
  - Resolved, no change: SYSTEM is not in the keyword table of `base/keywds.f`; it is only in the table of `metric/ppbase/ppin.f:56`, and the Rmd has no SYSTEM keyword statement.
- [M] VARMRT callers per grep: ca, cr, ec, oc, sn, vls (CS/LS/NE), ws. OC calls VARMRT; the text lists variants without OC.
  - Resolved, no change: the Rmd lists OC and ON among the VARMRT variants (mortality section, table of the models by variant), as `oc/morts.f` and `canada/on/morts.f` call it.
- [H] ESNUTR/ESTAB internals (ESETPR, ESPREP, ESTOCK, ESPADV/ESPSUB/ESPXCS, ESSUBH, ESGENT) were read line by line in batches R1 to R9 of the regeneration audit and are documented in Chapter 10.
  - Resolved: record of work done; Chapter 10 describes these routines.
- [L] DISPLY database summary calls and FIA-VBC "when requested" conditions are only confirmed for the FIA-VBC early-return checks.
  - Resolved: the conditions are now in the Rmd: FVS_Summary when SUMMARY has no 2 in field 1, FVS_Summary2 when it has, FVS_Compute with COMPUTDB, and the FIA-VBC tables with VBCSUMDB or VBCTRLDB and FIAVBC (`vdbsqlite/dbssumry.f:40`, `261`, `dbsqlite/dbscmpu.f:89`, `vdbsqlite/dbscarbbiosumry.f:24-28`, `dbsqlite/dbs_fiavbc_trls.f:54-57`).
- [M] ECCALC is described as running when the economics extension is active; the condition in GRADD was not confirmed.
  - Resolved: GRADD calls ECCALC in every cycle (`base/gradd.f:239`); ECCALC returns unless an analysis has started before the next cycle, and without an ECON record the start year stays 9999 (`econ/eccalc.f:69-70`, `econ/ecsetp.f:26-29`). The Chapter 10 sentence now says so.

### Diameter increment sequence (Growth, Update and Stop point 5 sections)
Existing statements corrected (they disagreed with the code):
- The Growth chapter said DG is scaled back to the cycle length in `UPDATE`; the scaling is in `GRADD` (`gradd.f`, before stop point 5). `UPDATE` does not change DG. The cross-reference to Regeneration establishment in that sentence was also wrong.
  - verification.md, section "4.2.1.2.2 Growth estimation and calibration", row 5: X. One statement still says that diameter growth is scaled to a 10-year basis "for rescaling in subroutine UPDATE" (Rmd line 8371).
  - Resolved: the last such statement was corrected; the Rmd now says that diameter growth is converted to the YR basis and that GRADD scales it to the cycle length when FINT differs from YR (`base/gradd.f:77-92`).
- Several places said DG after `DGDRIV` is on a "10-year basis". It is on the `YR` basis: 10 years in every variant except NC, OC, OP and SN (5 years).
  - Resolved: no statement of a 10-year basis remains in the diameter increment text.
- The `UPDATE` arrays table said FINT scales DG. In `UPDATE`, FINT divides the mortality volume (`WK6 = WKI*CFV/FINT`).
  - Resolved: the UPDATE arrays table no longer says that FINT scales DG.
- The Figure 2-1 update box said `UPDATE` rescales growth to the cycle length; the box for dwarf mistletoe now carries the `GRADD` scaling.
  - Resolved: the dwarf mistletoe box of `figures/fvs_sequence_data.js` carries the GRADD scaling.
- The Figure 2-1 pest box said DG must be on a "per-year basis"; the `GRADD` comment says "YR-period basis" for `MPBMOD`.
  - Resolved: the pest box of `figures/fvs_sequence_data.js` says that DG is still on the YR basis.

Not verified (the text states only what was read):
- Each variant's `DGF` must return `WK2` on the `YR` basis for the `GRADD` scaling to be consistent. Confirmed for NC (5-year) and AK (`YR` times the annual rate) only (about 90 percent that all follow it).
  - Checked in every compiled DGF: the conversions are in the table "Conversions of the length of the period" of the Rmd (OC and OP halve DDS for all species, `oc/dgf.f:402-403`, `op/dgf.f:482-483`; NC halves it for RW and for SP, IC and RF, `nc/dgf.f:396-397`, `415-416`; CA and OC double it for TO, `ca/dgf.f:392-395`; WS doubles it for the oaks, `ws/dgf.f:747-750`). AK multiplies the annual increment by YR (`ak/dgf.f:521`), and NE and ON sum 10 annual steps (`ne/dgf.f:125-127`, `canada/on/dgf.f:347`), with YR 10. Open for the user: the other species of NC (CASE DEFAULT, `nc/dgf.f:418-430`) and all species of SN (`sn/dgf.f:370`) have YR 5 and no conversion. The code does not say whether those equations were fit to 5-year data; the NC coefficients differ from the WC ones (`nc/dgf.f:88-90`, `wc/dgf.f:110-113`), which points to equations fit for NC (about 70 percent that they are 5-year equations).
  - Resolved by the user's decision (2026-12-17): the default case of NC and all species of SN are 5-year equations. The Rmd states it after the table "Conversions of the length of the period".
- The 22 `DGDRIV` files (all except `acd/`) were compared by their DG statements, not line by line. Beyond the `WK4` climate multiplier (17 variants) and the 1.33 limit (CI, CR, EM, IE, UT, with the species lists given in the text), other differences may exist.
  - Checked: every compiled DGDRIV was compared statement by statement with `wc/dgdriv.f` (comments, output formats and declarations left out). The differences beyond the `WK4` multiplier and the 1.33 limit are the minimum diameter of the calibration sample (already in the table of the Rmd), the PSIGSQ values, the SO calibration statements, the NOCALIB variance of BC, NC and ON, the BC cap of COR and the BC multiplier SEIMORT (`canada/bc/dgdriv.f:235-238`), the missing DBSCALIB call of ON, the DGBND statement of WC, PN and HI, and the ORGANON sequence of OC and OP. The section "Variant differences in the diameter growth calibration" now gives the lines, row 1 of the table of DG through the cycle now gives SEIMORT, and the two definitions of PVAR now say PSIGSQ of DGDRIV (they said DGF).
- `MISTOE`, `BWECUP`, `FMMAIN`, `FMKILL`, `BRTREG` and `RDTREG` were not traced for changes to DG. Only `TMCOUP` (subtracts `DGLOSS`) was confirmed. `RDGROW` also rewrites DG, but whether it is reached in this window was not traced.
  - Resolved: MISTOE, FMMAIN and FMKILL do not assign DG; RDTREG calls RDGROW (`rd/rdtreg.f:217`), which recomputes DG (`rd/rdgrow.f:94-104`); TMCOUP, BWECUP and BRTREG are stubs in every variant (`base/exdftm.f`, `base/exbudl.f`, `base/exbrus.f`). Row 7 of the table of DG through the cycle now says so.
- `FFERT` was read only for its DG and HTG statements, not for the conditions under which it acts.
  - Resolved: the conditions (OPFIND of the activity, the 10-year effect, IFLEN) are in the fertilizer section (`base/ffert.f:63-102`).
- `MORTS` use of DG and `WK1` is variant-specific (IE uses `DG(I)/BARK`); only the copy to `WK1` in `DGDRIV` is documented.
  - Checked in every compiled MORTS: BC, CI, EM, IE, KT and TT use WK1/OLDFNT, and DG/(10 BARK) in the first cycle (equation 4.3.1.4, `ie/morts.f:259-277`); the SDI-based files use DG/BARK times FINT/10, or FINT/5 in NC, OC and SN (equation 4.3.1.11, `ca/morts.f:205`, `nc/morts.f:199`); AK uses DG/BARK for its 10-year quadratic mean diameter (`ak/morts.f:229`); WC, PN and OP calculate G from WK1/OLDFNT but their survival equations do not use it (`vwc/morts.f:306-311`, `op/morts.f:343-348`). Rmd error fixed: DBHEND of keyword MORTMSB gave FINT/5 for NC only; OC and SN also use it (`oc/morts.f:665`, `sn/morts.f:645`).
- When a stop point file is in use, `fvsRestart` calls `GETSTD` for stop status 1 and 2 (`cmdline.f`). Whether that reload overwrites values written through the API after the stop was not traced (about 80 percent that it does).
  - Resolved by the trace, with a correction: GETSTD is called only when a restart file is open (unit 72, opened only for --restart, `base/cmdline.f:154-160`, `293-298`), not when only a stop point file is named (`base/cmdline.f:186`, `301-303`). After a minor stop (stop status 3, the rFVS case) no GETSTD is called and values written through the API are kept (`base/cmdline.f:306-307`, `471`). In a run started with --restart, GETSTD reads the next stored stand of the restart file, not the state at the new stop (about 85 percent; the file position logic at `base/cmdline.f:296-297` was read but not run). The sentences were added after the major and minor stop paragraph.
- Code observations of this list were moved to section 15, Potential code bugs.
- `BRATIO` is variant-specific and was not read. The documented formulas use it only as a function of species, `DBH` and `HT`, as the call sites do.
  - Resolved in part: the Rmd now says which BRATIO file each variant compiles, that KT, CS and NE (`kt/bratio.f`) and LS (`ls/bratio.f`) return a constant by species, and that only ON uses the height (`canada/on/bratio.f:44`). Open for the user: whether to add the forms of the other files (no coefficients).
  - Resolved: the user asked for the form of each variant, grouped by form. The Rmd now has equation {4.2.1.3.1} with eight forms and the table `bratio-forms`, which gives for each variant the file, the forms and species, and the limits, with no coefficients; ON is described in its own paragraph (section "Diameter increment through the projection cycle").


#### REGENT, DGBND and DGDRIV compared across the variants (second pass)
All REGENT files with a source list were read at the diameter increment statements (AK, BC, BM, CA, CI, CR, CS, EC, EM, HI, IE, KT, LS, NC, NE, OC, ON, OP, SN, SO, TT, UT, WC, WS; PN compiles the WC REGENT, DGDRIV and DGBND). The table in "Diameter increment through the projection cycle" follows the code, which differs from the earlier statement that diameter growth is never averaged: it is averaged in 14 variants for the species shown.
Code observations: moved to section 15, Potential code bugs.
Not verified:
- The units of the thresholds in BC and ON (the Canadian variants are metric builds); the table gives the values as coded.
  - Resolved: the thresholds are in inches. REGENT compares them with DBH(i), which BC and ON keep in inches (`canada/bc/regent.f:1322`); ON codes 8 cm and 12 cm as 3.15 and 4.72 (`canada/on/regent.f:8-10`, `78`), and BC converts 2 cm with CMtoIN (`canada/bc/regent.f:1656`). No change to the Rmd.
- For TT, UT, CI, KT, EM, IE and BC, only the diameter statements were read in full; the height increment code was not compared across variants.
- The bounds on the small-tree increment (0 or 0.1 below; a species maximum above in many variants) were read per variant but are summarized in the text only in general terms.
- `SMHGDG` (HI, OP, PN, WC) was not read; only how `REGENT` uses its result.
  - Resolved: SMHGDG is now described in the section "The SMHGDG equations of OP, PN and WC" (`#sec-sdg-smhgdg`); the definition of ATAVH there was corrected to the average height after thinning at the start of the cycle (`common/PLOT.F77:53`, `base/grincr.f:318`).

- The repository's `acd/` directory is not used in this documentation: the ACD variant is an R hybrid of the FVS-NE solution in the fvsOL package (as for FVS-ADK), not the Fortran in `acd/`. It was removed from the VARMRT variant list and from the Appendix A directory list.
  - Resolved: record of a change made.

### Large-tree diameter and height increment, small-tree height increment (DGF, AUTCOR, DGSCOR, HTGF, REGENT, SMHTGF, SMHGDG)

Corrections to the old text (applied in ModelStructure_FVS.Rmd):
- WK2 is ln(DDS), the natural logarithm of the change in squared inside bark diameter, not the logarithm of basal area increment.
  - Resolved: record of a correction applied.
- The ARMA(1,1) model applies to the annual increments in AUTCOR only. Between cycles DGSCOR applies an AR(1)-type carry-over with the correlation RHO.
  - Resolved: record of a correction applied.
- CLGMULT is called in BC, BM, CA, CI, CR, EC, EM, HI, IE, KT, NC, OC, OP, SO, TT, UT, WC, WS and PN (through the WC file). It is not called in AK, CS, LS, NE, SN and ON.
  - Resolved: record of a correction applied.
- The record tripling branch of DGDRIV does not call DGSCOR.
  - Resolved: record of a correction applied.
- SN DGBND sets DG to 0.048 above the upper diameter, not only a minimum of 0.048.
  - Resolved: record of a correction applied.
- The keyword is TREESZCP (not TRESZCP); its fifth field defaults to 999 feet.
  - Resolved: record of a correction applied (no TRESZCP remains in the Rmd).
- HTGF adds 5 years, not 10, to the age in NC, OC and OP.
  - Resolved: record of a correction applied.
- The small-tree equation period (REGYR) is 5 years in CA, NC, OC, OP and SN, and for some species of SO and WS.
  - Resolved: record of a correction applied.
- The period sub-cycles are split evenly (7 years gives 3 and 4), not as 5 and 2.
  - Resolved: record of a correction applied.
- The mid-cycle CCF and top height interpolation is made only in the regeneration establishment call (BM, CR, EC, HI, OP, PN, SO, UT, WC, WS).
  - Resolved: record of a correction applied.
- The survival factor of the sub-cycles is 0.985 per year (1.5 percent), not 1 percent.
  - Resolved: record of a correction applied.
- The FIXHTG diameter limits are not normalized as they are for FIXDG.
  - Resolved: record of a correction applied.

Code observations: moved to section 15, Potential code bugs.

Not documented (the text states only what was read):
- DGCON for the variants other than IE, WC, PN, HI and OP (entry point DGCONS of each file). Now described for all 25 variants in section 4.2.1.1.1 (see "Large-tree diameter increment section (4.2.1.1.1) rewrite" below).
  - Resolved: DGCON is described for the variants in section 4.2.1.1.1.
- The coefficients of the diameter and height arrays (DGLD, DGCR, HGLD, COFLM, COFAS, COF1 to COF11, SMLD and the others) are listed by array name and file only.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Where lists of the diameter and height sections now give the DATA statements (for example `ie/dgf.f:96-120`, `bm/dgf.f:130-156`, `ie/htgf.f:87-105`, `tt/htgf.f:125-221`).
- The species equations of GEMHT (`cr/gemht.f` lines 200 to 421), the inline GEMHT of TT, UT and WS, the PP and OS curves in `em/pothtg.f`, the AK arrays (NOPERMH1 to NOPERMH6, PERMH1 to PERMH6) and the ON function HTONT. Now described (equations, with the arrays by name) in section 4.2.1.1.2 (see "Large-tree height increment section (4.2.1.1.2) rewrite" below).
  - Resolved: the equations are described in section 4.2.1.1.2.
- The BC coefficient tables (ST_COEF, LTHG, LTSP), the SEISTHG entry, and the SN, LS, NE and CS curve coefficients (LTBHEC and the SN B1 to B5 values). The equations of BC (V3HTG), SN, LS, NE and CS are now in section 4.2.1.1.2; the coefficient arrays remain by name.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives `canada/bc/regent.f:225-1087` (ST_COEF), `canada/bc/htgf.f:134-1566` (LTHG), `canada/bc/htgf.f:111-127` (LTSP) and `sn/htcalc.f:36-134` (LTBHEC).
- Species that exceed the cases listed for WC in `wc/htgf.f` (the species equations of WO and RW were read; the rest follow the site index form).
- Large-tree height growth of the ORGANON trees in OC and OP, and dwarf mistletoe, fire and insect effects on DG and HTG.

### Large-tree diameter increment section (4.2.1.1.1) rewrite: tracker and open points

Plan: rewrite the subsection "Large-tree diameter increment" (heading 4.2.1.1.1 of `ModelStructure_FVS.Rmd`) so that no equation appears in running text, in a table or in a list; every equation is a display equation with a tag and one Where block; the section is organized by equation form; the tables only map variants and species groups to equation numbers. User decisions: DGCON equations for all 25 variants in their own subsection; diameter increment only (the height increment subsection 4.2.1.1.2 and its tags 4.2.1.1.11 to 4.2.1.1.15 are unchanged); constants that are part of the code statements stay in the equations, arrays of coefficients are described by name; `toc_depth` is 6 in both outputs; no commit until the user says "commit and push". The diameter equations are tagged 4.2.1.1.1.n in document order (the old tags 4.2.1.1.1 to 4.2.1.1.10 no longer exist; the three serial-correlation equations are renumbered with them).

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| D0 | Tracker; backup; `toc_depth` 6; tag scheme; scaffold | done, uncommitted | |
| D1 | Form map and the constant DGCON (25 variants) | done, uncommitted | Forms of the equation; The constant DGCON |
| D2 | Form F1 for IE, EM, CI, BM, KT, TT, UT, SO | done, uncommitted | Form F1 |
| D3 | Form F1 for EC, WC family, CA and OC, NC, WS; form F2, aspen, BM blend | done, uncommitted | Form F1; Form F2 |
| D4 | SN, AK, CS and LS, NE, ON | done, uncommitted | one section each |
| D5 | CR (GEMDG) and BC | done, uncommitted | The CR equations; The BC equations |
| D6 | Special species, conversions, bounds; splice; old tables and lists removed | done, uncommitted | Special species, conversions and bounds |
| D7 | Facts, numeric checks, open points, final checks | done, uncommitted | |

#### Open points

- **Tags and links.** The old tags 4.2.1.1.1 to 4.2.1.1.10 are gone; no text outside the section referred to them (searched `ModelStructure_FVS.Rmd` and this file). The section has 78 display equations, each with one Where block; the document has 488 (script `check_where.py`: 0 equations without a Where, 0 with several, 0 duplicate tags). The `toc_depth` of 6 adds the existing level-5 and level-6 headings of the whole document to the table of contents.
  - Resolved: record of work done.
- **Variable CRID of the old text.** The old text defined CRID wrongly and gave no separate equation for the NC species 2, 6 and 9. CRID is 1.8 for DBH below 2 inches and ICR squared divided by 1000 ln(DBH + 1) for larger trees, with ICR in percent (`nc/dgf.f:372-424`; the WS species 7 uses the same term); the text now has the equation and the definition. The row for CR in the variable table was changed to say that the crown ratio is a proportion, and a percent in CS and LS.
  - Resolved: record of a correction applied.
- **The lower bound of ln(DDS).** The old text said that the bound of -9.21 applies "in all variants". It does not: NE and ON have none (NE bounds DIAGR at 0.0001; ON assigns WK2 only when DDS is above 0), CR applies it inside GEMDG, before DGF adds COR and DGCON, CS and LS apply it twice and BC after the logarithm. In OP, OC, CA, NC and WS the conversion between 5 and 10 years comes before the bound, so the bound applies to the converted value (table of the section; `cr/gemdg.f:370-375`, `cs/dgf.f:546`, `555`, `canada/bc/dgf.f:1995`, `ne/dgf.f:159`, `canada/on/dgf.f:557-566`).
  - Resolved: record of a correction applied.
- Code observations of this list were moved to section 15, Potential code bugs.
- **Numeric checks.** The real subroutines were compiled with gfortran (`-fdefault-real-8` for the comparison to remove the cancellation of single precision in the difference of two squares) and compared with Python ports written from the equations of the section: GEMDG of CR with all 38 species and the five model types (8,000 random cases, 0 mismatches above 2E-7, largest relative difference 4.7E-8; in single precision 12 cases differed by up to 2E-3 because DIAGR is a small difference of two nearly equal numbers) and DGFASP (aspen; 5,000 random cases, largest relative difference 1.9E-15). The other equations were checked against the source with the facts `diam-dg-*` (237 statements) and were read, not run: DGF of each variant needs the common blocks of the stand and the ENTRY DGCONS, and BALMOD, the DF forms, SN, AK, CS and LS, NE, ON and BC were not compiled.
  - Resolved: record of work done.
- **Facts.** The 237 facts `diam-dg-*` fix the order of the tokens of the equations of this section in the source files; `tools/facts.json` has 4,954 facts after this batch. `check_doc_names.py` reports only `vol-voleqdef-valid` (the directory `volume/NVEL` is empty in this container).
  - Resolved: record of work done.
- **Constants.** Every numeric constant of the old cells and lists was searched in the new text: 270 distinct constants, all present.
  - Resolved: record of work done.

### Large-tree height increment section (4.2.1.1.2) rewrite: tracker and open points

Plan: rewrite the subsection "Large-tree height increment" (heading 4.2.1.1.2 of `ModelStructure_FVS.Rmd`) with the same logic as the diameter increment section: no equation in running text, in a table or in a list; every equation is a display equation with a tag and one Where block; the section is organized by equation form; the tables only map variants and species groups to equation numbers or give rules and constants of the statements. User decisions: scope is the large-tree increment only (the subsection "Growing the small trees" is unchanged); all batches run without pausing; no commit until the user says "commit and push" (branch Documentation only, no attribution lines). The height equations are tagged 4.2.1.1.2.n in document order (the old tags 4.2.1.1.11 to 4.2.1.1.15 no longer exist; nothing outside the section referred to them).

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| H0 | Backup; tag scheme; scaffold | done, uncommitted | |
| H1 | Form map and the constant HTCON (ENTRY HTCONS, 25 variants) | done, uncommitted | Forms of the equation; The constant HTCON |
| H2 | Site index curve: POTHTG, FINDAG, HTCALC of the nine variants | done, uncommitted | Potential height growth from the site index curve; Site index curves |
| H3 | Modifiers (HTGMOD, CA and NC), HDG form, Johnson SB, EM potential growth | done, uncommitted | Modifiers; The HDG form; The Johnson SB form; Potential growth of EM |
| H4 | GEMHT (CR) and the inline copies in TT, UT and WS | done, uncommitted | The GEMHT equations |
| H5 | SN, LS, NE and CS, AK, ON | done, uncommitted | one section each |
| H6 | BC, WS default, redwood and giant sequoia, scaling and limits | done, uncommitted | one section each; Scaling and limits |
| H7 | Splice, facts, numeric checks, open points, final checks | done, uncommitted | |

#### Open points

- **Tags and links.** The old tags 4.2.1.1.11 to 4.2.1.1.15 are gone; no text outside the section referred to them (searched `ModelStructure_FVS.Rmd` and this file). The section has 82 display equations, each with one Where block, and 6 tables (form map, HTCON map, POTHTG rules, FINDAG limits, site index curve map, Johnson SB use); the document has 565 equations (script `check_where.py`: 0 equations without a Where, 0 with several, 0 duplicate tags). The section has 17 level-6 headings.
  - Resolved: record of work done.
- **MISHGF is not applied in every variant.** The old text said that HTG "is then multiplied by the dwarf mistletoe factor MISHGF". HTGF of SN, LS, NE, CS and ON has no such statement (`sn/htgf.f`, `ls/htgf.f`, `ne/htgf.f`, `cs/htgf.f`, `canada/on/htgf.f`; the other 19 HTGF files multiply; PN uses `wc/htgf.f`; BC puts MISHGF in the factor Y = SCALE x XHT x MISHGF, `canada/bc/htgf.f:1612-1617`). The text now says so. About 95 percent that this is as the files read.
  - Resolved: record of a correction applied.
- Code observations of this list were moved to section 15, Potential code bugs.
- **FINDAG: starting age differs by variant.** The old text said that FINDAG starts at 2 years in steps of 2. In EC the starting age is 0.5 years for the species 1 to 10, 12, 16 and 31 (with an expression of SI for PP and 18 years for DF); in SO it is 2.0 years, with an expression of SI for SP and PP and 18 years for DF (`ec/findag.f:142-165`, `so/findag.f:71-75`). The text now gives the starting ages.
  - Resolved: record of a correction applied.
- **WS: HTCON has no HCOR2 term.** In WS the location sum of ENTRY HTCONS replaces the term of the multiplier; HCOR2 enters as XHT2 in the scaling statement (`ws/htgf.f:313-315`, `456`, `518`, `777`, `910`), the same as in ON. The old text stated this for ON only.
  - Resolved: record of a correction applied.
- **Redwood: the year basis of DGLT (resolved from the code).** DGDRIV returns DG as an inside bark increment on the YR-year basis, and GRADD scales it to the cycle only after HTGF and REGENT have run (`base/grincr.f:431-449`, `base/gradd.f:77-90`). YR is 10 in WC, PN, HI, CA and WS and 5 in OP, OC and NC (`DATA YR` of the BLKDAT files). In the five 10-year variants DGLT of the height equation is therefore DG itself, and the DGF equation enters WK2 unscaled, so the equation is a 10-year equation (about 95 percent). In OP, OC and NC the DGF comment says that the equations predict 10-year growth and the code halves the change in squared diameter to 5 years (`op/dgf.f:480-485`, `oc/dgf.f:402-403`, `nc/dgf.f:396-397`, `415-416`), and HTGF doubles DG and halves LTHTG (`op/htgf.f:212-230`, `oc/htgf.f:116-159`, `nc/htgf.f:131-175`). The doubling is an approximation: the 10-year increment is sqrt(D^2 + 2 DDS5) - D, which is smaller than twice the 5-year increment. Arithmetic of the two forms (not a run of the code) gives an overstatement of the increment of 0.8 to 6.5 percent and of LTHTG of 0.3 to 4.4 percent for D of 10 to 30 inches and a 10-year increment of 1 to 3 inches; the largest value of the sweep was 6 percent of LTHTG (D of 5 inches, increment of 5 inches). About 85 percent that this is a simplification and not a defect. The Where line of the equation had said "of the cycle outside bark"; it now says inside bark and the period of YR years.
  - Resolved: record of a correction applied; the doubling in OP, OC and NC is described as coded.
- **Reference of the EM curves.** The old text cited "Monserud (1985)" for the DF curve of EM. The source comment names Monserud without a year (`em/htgf.f:144`); the new text gives the names of the comment and not the year. About 50 percent that 1985 is correct (the list of literature of the document does not have the entry).
  - Resolved: the Rmd gives the names of the source comment and no year, so it makes no claim about the year.
- **Numeric checks.** The real routines were compiled with gfortran (`-cpp -fdefault-real-8 -ffpe-trap=...`, with the include directories of the variant) and compared with Python ports written from the equations of the section, on random inputs, with 0 mismatches (largest relative difference 1.1E-10, in the WS curve): HTCALC of nine variants (12,000 cases), GEMHT of CR (22,443 cases; the check found the rule of H2 for the species 10, now in the text), POTHTG of EM (8,000), the Chapman-Richards curve of LS, CS and NE (8,160) and of SN (2,700), BALMOD of LS (2,720) and CS (3,840). Not compiled, read and compared with the source by the facts `diam-ht-*`: HTONT, BALMOD of NE, the AK equation, V3HTG of BC, the WS default equation, and the HTGF bodies (their statements need the common blocks of the stand).
  - Resolved: record of work done.
- **Facts.** 251 facts `diam-ht-*` fix the order of the tokens of the statements of this section in the source files; `tools/facts.json` has 5,205 facts. `check_doc_names.py` reports only `vol-voleqdef-valid` among the facts (the directory `volume/NVEL` is empty in this container).
  - Resolved: record of work done.
- **Constants.** Every numeric constant of the old text (114 distinct numbers) was searched in the new text; the script reported 7 that it could not match (-1.31, -0.1997, 0.01679, 57, 58, 400 and 1985), and all but the year 1985 were found by hand (57 and 58 were line numbers of the old cite, 400 is the AGMAX of CA and OC for IFOR of 5 or less, in the table of limits).
  - Resolved: record of work done.

### Small-tree diameter increment section (4.2.1.2.3) rewrite: tracker and open points

Plan: replace the four places of `ModelStructure_FVS.Rmd` that hold the small-tree diameter increment (the threshold paragraph and the conversion sentence of section 4.2.1.2, the SMHGDG equations of the subsection "Small-tree height equations", and the table `regent-dg-by-variant` with its four steps in section 4.2.1.3) with one subsection "Small-tree diameter increment" (`#sec-small-dg`, equation tags 4.2.1.2.3.n) organized by equation form, with the same rules as the large-tree sections: no equation in running text, in a table or in a list; every equation is a display equation with a tag and one Where block; no coefficient tables; a `file:line` cite for every statement of the code; the LESTB diameter statements of REGENT go to Chapter 10.

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| S0 | Backups; tracker; build script with the tag mapping | done, uncommitted | |
| S1 | Survey of the diameter block of REGENT in 24 variants; form map; common equations (conversion, weights) | done, uncommitted | `sec-small-dg`, `sec-sdg-form-map` |
| S2 | Height-diameter relations (Wykoff, Curtis-Arney, Chapman-Richards, linear, site-index ratio, fixed forms, crown ratio forms, regression forms) | done, uncommitted | `sec-sdg-hd` |
| S3 | SMHGDG (HI, OP, PN, WC) | done, uncommitted | `sec-sdg-smhgdg` |
| S4 | Variants with sub-cycles (KT, IE, EM, CI, TT, BC); diameter at the end of each period | done, uncommitted | `sec-sdg-subcycle`, `sec-sdg-period` |
| S5 | Families and special cases: CS, CA/OC, NC, SN, AK; BM, EC, CR/UT, SO, WS | done, uncommitted | `sec-sdg-cs` to `sec-sdg-ws` |
| S5b | Chapter 10: LESTB diameter statements of REGENT (equation 10.9.5.2) | done, uncommitted | `sec-regen-esgent` |
| S6 | Splice into `ModelStructure_FVS.Rmd`; renumbering of the literal tags 4.2.1.2.6 to 4.2.1.2.10 to 4.2.1.2.3 to 4.2.1.2.7; facts `smdg-eq-*`; this section | done, uncommitted | |
| S7 | Numeric checks of all variants except HI; render; anchors; Where blocks; KaTeX; `check_doc_names.py` | done | |

#### Open points

- **Tags, anchors and counts.** The new subsection has 33 display equations (tags 4.2.1.2.3.1 to 4.2.1.2.3.33), each with one Where block, and one table (the form map, chunk `regent-dg-by-variant`, 6 columns). The old tags 4.2.1.2.3 to 4.2.1.2.5 (SMHGDG) moved into it (now 4.2.1.2.3.21 to 4.2.1.2.3.23, with the equation of the species 17 as 4.2.1.2.3.24, and the equations of the two evaluations and of the combination as 4.2.1.2.3.25 and 4.2.1.2.3.26); the literal tags 4.2.1.2.6 to 4.2.1.2.10 are now 4.2.1.2.3 to 4.2.1.2.7, and their references were renumbered by script. The anchors `sec-growing-the-small-trees` and `sec-diameter-increment-through-the-projection-cycle` are kept; the SMHGDG sentence of the height subsection and the paragraph of section 4.2.1.3 point to the new subsection.
  - Resolved: record of work done.
- Code observations of this list were moved to section 15, Potential code bugs.
- **Items already recorded in earlier sections and confirmed here.** WS species 41 has no conversion to the YR basis (`ws/regent.f:601-621`), the species 9 and 27 of SO skip DGBND (`so/regent.f:635-663`), and the weight of the species 17 in WC, PN and OP is applied twice in the height increment (and once in the diameter increment).
  - Resolved: record; the items are in section 15.
- **HI.** The diameter block of HI was not run. `hi/smhgdg.f` and `vwc/smhgdg.f` have the same statements and differ in the DATA arrays (45 and 39 species), and `hi/regent.f` has the same structure as `wc/regent.f`; the section states them from the code with the cites of both. About 85 percent that a run of HI gives 0 mismatches.
  - Resolved: the HI variant is not documented in the Rmd (removed in commit 84117e67), so the item no longer applies.
- **Numeric checks.** The real `regent.f` of each variant was compiled with gfortran (`-fdefault-real-8`, `-ffpe-trap=invalid,zero`, `-ffixed-line-length-none`, stubs for the routines outside the diameter block, and for the sub-cycle variants the heights and diameters WK3 and WK5 of the periods given by the driver), run on 1,120 random trees per variant (random species, heights below and above 4.5 feet, diameters, crown ratios, site, calibration and height-diameter coefficients, XRDGRO multipliers and FINT, with HTG(K), WK4 and the large-tree DG(K) given by the driver in place of the height model, and with WK3 and WK5 of the periods given by the driver in the sub-cycle variants), and DG(K) after the call was compared with a Python port written from the equations of the section. CS, LS, NE, ON, SN, CA, OC (with the ORGANON records), NC, AK, WC, PN, OP (with the ORGANON records), BM, EC, CR, UT, SO, WS, KT and BC: 0 mismatches, largest difference 5.6E-15. IE, EM, CI and TT: 0 mismatches (largest 4.8E-16) with a constant BARK of 0.85, and with the real BRATIO mismatches of IE 156, EM 247, TT 169 and CI 6 records of 1,120, all in the forms of the stale BARK item above. The harness also confirmed that the inverse of the Curtis-Arney equation of HTDBH matches the relation of the section (CS family). Not run: HI; the LESTB branch (the statements of Chapter 10); the fallback of NC and AK (stale value); EM TT and EMVAR forms with a negative difference; the first loop of the periods of the TT form of IE; subroutine DGBND and the large-tree DG, which are stubs (the large-tree increment is read as given by the driver).
  - Resolved: record of work done.
- **A step of the survey that was not a defect.** The statement `DDS = DG(K)*(2.0*BARK*D+DG(K))` of the TT branch of EM has no SCALE factor, while the other conversions have it. Without the factor, $\sqrt{(BARK\,D)^{2} + DG\,(2\,BARK\,D + DG)} = BARK\,D + DG$, so the statement returns DG(K) unchanged (`em/regent.f:953-957`); the conversion with SCALE follows in the statements that all the forms share (`em/regent.f:1007`). The section does not record it as a defect (about 90 percent that it has no effect).
  - Resolved: record of work done.
- **Facts.** 327 new facts `smdg-eq-*` fix the order of the tokens of the statements cited in the subsection and in the Chapter 10 paragraph (323 cites); `tools/facts.json` has 5,634 facts. `check_doc_names.py` reports only `vol-voleqdef-valid` among the facts. The final render has 629 display equations, each with one Where block, no unresolved anchors, and 0 KaTeX errors in 2,269 math strings.
  - Resolved: record of work done.
- **Chapter 10.** The LESTB statements (`DBH = max[D1, DIAM] + 0.001 HK`, with the variants of the diameter at the height 4.5 feet and of SMHGDG) are in section 10.9.5 as equation 10.9.5.2, after equation 10.9.5.1 of ESGENT. The numeric checks did not run the LESTB branch. About 75 percent that the paragraph is complete for all the variants; the bullets of the SMHGDG species and of the $D_{4.5}$ replacement (BM, EC, SO, UT, WS, CI, TT) carry most of the risk.

### Small-tree height increment section (4.2.1.2.4) rewrite: tracker and open points

Plan: replace the subsection "Small-tree height equations" of `ModelStructure_FVS.Rmd` (the equations in running text, in lists and in the tables `smhtgf-forms` and `smhtgf-ca-ws`, and the literal tags 4.2.1.2.3 to 4.2.1.2.7) with one subsection "Small-tree height increment" (`#sec-small-ht`, equation tags 4.2.1.2.4.n) organized by equation form, with the same rules as the other rewritten sections: no equation in running text, in a table or in a list; every equation is a display equation with a tag and one Where block; every constant of the old text is kept in an equation; a `file:line` cite for every statement of the code. The paragraph on the division of the cycle into periods moves into the new subsection and stays also in "Growth estimation and calibration".

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| H0 | Backups; tracker; build script with the tag mapping | done, uncommitted | |
| H1 | Survey of the height blocks of REGENT in 25 variants; form map; common steps | done, uncommitted | `sec-small-ht`, `sec-sth-form-map`, `sec-sth-common` |
| H2 | Site-index-curve forms (CS, LS, NE, ON, SN, AK) and NC (HTGR5) | done, uncommitted | `sec-sth-cs`, `sec-sth-ak`, NC |
| H3 | SMHTGF forms (BM, EC, SO, CA, OC, WS) | done, uncommitted | SMHTGF forms |
| H4 | POTHTG, PCTRED, VIGOR family, aspen; SMHGDG height statements | done, uncommitted | POTHTG family, SMHGDG |
| H5 | Variants with sub-cycles (KT, IE, EM, CI, TT, BC); period paragraph | done, uncommitted | `sec-sth-subcycle` |
| H6 | Splice; facts `smht-*`; pointers to the new subsection | done, uncommitted | |
| H7 | Numeric checks of all 25 variants; render; KaTeX; Where blocks; anchors | done | |

#### Open points

- **Tags, anchors and counts.** The new subsection `#sec-small-ht` has 38 display equations (tags 4.2.1.2.4.1 to 4.2.1.2.4.38), each with one Where block, and one table (the form map, chunk `sth-form-map`). It replaces the block "Small-tree height equations" (214 lines: the CR, KT, UT, BC and WS paragraphs, the tables `smhtgf-forms` and `smhtgf-ca-ws` with their 80 equations, and the numbered list of forms); the old literal tags 4.2.1.2.3 to 4.2.1.2.7 are gone (they were referenced only inside the removed block), 4.2.1.2.1 and 4.2.1.2.2 (the weight XWT) are kept, and the diameter tags 4.2.1.2.3.n were not renumbered. Three links `[Small-tree height equations](#sec-growing-the-small-trees)` and the keyword table link were pointed to `#sec-small-ht`; the anchor `sec-growing-the-small-trees` is kept for the paragraph on the periods of "Growth estimation and calibration", which now points to `#sec-sth-subcycle`. The document has 662 display equations, each with one Where block.
  - Resolved: record of work done.
- Code observations of this list were moved to section 15, Potential code bugs.
- **The old text of the CI form omitted four terms.** The terms SBA BA, SRLHT RELHT, SCRSQ RCR squared and SCR RCR of the regression were not in the old text; the section gives the equation as coded (`ci/regent.f:639-641`).
  - Resolved: record of a correction applied.
- **The establishment model.** The statements for the call from the establishment model (LSKIPH, the interpolation of the density from TEMBA and TEMCCF in BC, the dubbing of the crown ratio) are described in the section only where they enter the height equations; the numeric checks run REGENT with LESTB false, so these branches were not run.
- **Numeric checks.** The real `regent.f` of each of the 25 variants (and `smhtgf.f`, `htgr5.f`, `smhgdg.f`, HTCALC, BALMOD, FINDAG, CCFCAL and RDPSRT where the height block calls them) was compiled with gfortran (`-fdefault-real-8`, `-ffixed-line-length-none`), with a `WRITE` of the intermediate values before the statements of the height block (heights of the periods, density variables, stale multipliers, coefficients of the species) and stubs for the routines outside the block, and run on 840 or 980 random trees per variant (random species, heights below and above 4.5 feet, diameters, crown ratios, site index, XRHMLT, RHCON and calibration, FINT of 5, 7, 10, 13 and 15 years, and the large-tree increment given by the driver). HTG(K) after the call was compared with a Python port written from the equations of the section; the periods of the sub-cycle variants were compared period by period. CS, LS, NE, ON, SN, AK, NC, CA, OC, BM, EC, SO, CR, UT, WS, WC, PN, HI, OP, KT, IE, EM, CI, TT and BC (zones V2, V3 and SBS): 0 mismatches, largest relative difference 1.7E-14. Not covered: the random term is 0 in all runs except BC (a second run of BC with a draw of 0.3 and DGSD of 1.0 confirmed HSIGMA of 0.59 and the standard deviations of ST_COEF; the draws of 0.1, 0.2 and HSIGMA of the other variants were not exercised); the density statistics BANEXT and RDNEXT of the sub-cycle variants (the ports did not recompute them, and the tests used the dumped values where the height equations need them, so the density equations are fixed by reading and by the facts only); the branch for the establishment model; and a negative argument of the Chapman-Richards logarithm (see above).
  - Resolved: record of work done.
- **Facts.** 245 new facts `smht-*` fix the order of the tokens of the statements cited in the subsection (245 cites); `tools/facts.json` has 5,879 facts. `check_doc_names.py` reports only `vol-voleqdef-valid` among the facts. The final render has 662 display equations, each with one Where block, no unresolved anchors, and 0 KaTeX errors in 2,598 math strings.
  - Resolved: record of work done.
- **Constants.** The numbers of the old text (93 distinct) were searched in the new text; 22 were not found as such: the line numbers of the old cites (166, 170, 173, 177, 178, 180, 192, 209, 212, 259, 410, 418, 602, 1765, 1790, 2050, 2100), the four constants of the SEISTHG branch (see above), and 7.0 (DGMIN of GS and RW of CA and OC, which belongs to the diameter increment and is in section 4.2.1.2.3 of the document). 3.5 and 4.0 (XMAX of WS, CA and OC) and 0.0328084 (CMtoFT) are now given in the Where blocks.
  - Resolved: record of work done.

### Mortality (MORTS and the distribution subroutines)

Text revised: "Mortality" (equations 4.2.1.4.1 to 4.2.1.4.12 of the earlier text; the section was rewritten later, see "Mortality section (4.2.1.4) rewrite"), the mortality kinds in the growth chapter introduction, and the ORGANON mortality paragraph. Facts in `facts.json` have ids beginning `mort-`.

Existing text corrected:
- "Prognosis-type or SDI-based in all variants except OC and OP" is not true. AK uses an individual logistic survival equation, PN, WC and OP use survival equations derived from ORGANON, EM and TT combine two models by species, and BC is Prognosis-type with a BC-specific individual rate in the zones that are not V2.
  - Resolved: record of a correction applied.
- Subroutine SEAMRT is compiled in AK but never called. No distribution subroutine is called in AK, BC, CI, EM, IE, KT, OP, PN and WC. OC (the CA source file) and ON were missing from the VARMRT list.
  - Resolved: record of a correction applied.
- MORTS and the distribution subroutines do not reduce PROB; they store the dying trees in WK2, and UPDATE subtracts it.
  - Resolved: record of a correction applied.
- CLMORTS is not called in CS, LS, NE, SN and ON.
  - Resolved: record of a correction applied.
- MORTMULT multiplies the whole combined rate in the Prognosis-type model, and only the background rate in the SDI-based model. It is not applied to ORGANON mortality.
  - Resolved: record of a correction applied.
- OP does not fall back to SDI-based mortality; it uses the survival equations of WC and PN.
  - Resolved: record of a correction applied.
- The manual (Dixon 2002, section 7.3.3) describes a TWIGS-based model that has no code in MORTS of LS, CS and NE.
  - Resolved: record of a correction applied.

Code observations: moved to section 15, Potential code bugs.

Not documented (the text states only what was read):
- The habitat index arrays IPDG and IPDG2 (30 habitat types by 6 to 15 forests) and the potential index of each habitat type are not listed.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives the DATA statements of IPDG, IPDG2 and POT (`ie/morts.f:96-149`, `ci/morts.f:136-191`, `kt/morts.f:91-144`, `em/morts.f:145-244`, `canada/bc/morts.f:127-200`).
- The SDI-based background coefficients (PMSC, PMD) and species group maps are not listed (array names and variants only).
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives the DATA statements of PMSC and PMD of each SDI-based variant (for example `ca/morts.f:102-105`, `vls/morts.f:99-100`).
- The distribution efficiencies of VARMRT (other than CA), BMTMRT, NWCMRT, SCOMRT, TTMRT and UTMRT, and the metric equations of ON, are not described.
  - Resolved: the efficiencies of all the distribution subroutines are described in the mortality section (paragraph on VARMRT, NWCMRT, SCOMRT, BMTMRT, TTMRT and UTMRT), with the ON equations.
- The BC non-V2 individual rate and the ON mortality equations were not read.
  - Resolved: both are described in the mortality section (`canada/bc/morts.f:357-386`, `508-626`; `canada/on/morts.f`).
- Mortality interactions with dwarf mistletoe, the fire and fuels extension, and snag creation were not in scope.
- Whether XMMULT is reset between cycles: no reset was found in MORTS.
  - Resolved: GRINIT sets XMMULT to 1.0 for the stand (`ie/grinit.f:82`), MORTS assigns it only from a MORTMULT record (`ie/morts.f:159-178`) and no other routine assigns it except GETSTD at a restart (`pg/getstd.f:757`); the MORTS paragraph now says that a multiplier stays in effect until replaced.

### Mortality section (4.2.1.4) rewrite: tracker and open points

Plan: rewrite the subsection "Mortality" (heading 4.2.1.4 of `ModelStructure_FVS.Rmd`) with the same logic as the diameter and height increment sections: no equation in running text, in a table or in a list; every equation is a display equation with a tag and one Where block; the section is organized by equation form; the tables only map variants and species groups to equation forms or give rules. User decisions: the mortality equations of every variant are described (including the distribution subroutines, the BC rate outside the V2 zones and the ON equations); the value columns of the coefficient tables are replaced by the names of the arrays, with a species-to-form map; the HI variant is removed from the mortality section only (the HI row, sentences, table and the facts `mort-hi-*`; HI stays in the other sections); the ORGANON mortality sections are out of scope; the tags keep the prefix 4.2.1.4 and are renumbered in document order; no commit until the user says "commit and push" (branch Documentation only, no attribution lines).

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| M0 | Backup; tracker; scaffold; tag mapping | done, uncommitted | |
| M1 | Variant table without HI; common steps | done, uncommitted | |
| M2 | Prognosis-type model including the BC rate outside the V2 zones | done, uncommitted | |
| M3 | SDI-based model and the distribution subroutines | done, uncommitted | |
| M4 | Individual tree survival (AK, WC, PN, OP); removal of the HI text | done, uncommitted | |
| M5 | Steps after the mortality; MORTMSB; ON equations; ORGANON paragraph | done, uncommitted | |
| M6 | Splice; facts; numeric checks; open points; final checks | done, uncommitted | |

#### Open points

- **Tags, anchors and counts.** The old tags 4.2.1.4.1 to 4.2.1.4.13 are gone; the section has 46 display equations (tags 4.2.1.4.1 to 4.2.1.4.46), each with one Where block, and 6 tables (variable definitions, models by variant, species multipliers of the Prognosis-type rate, BC species classes, MORTMSB fields, form of the survival equation by species); the document has 598 equations (script `check_where.py`: 0 without a Where, 0 with several, 0 duplicate tags). No text outside the section referred to the old tags. The anchors `#sec-mortality-models`, `#prognosis-type-mortality-model`, `#sdi-based-mortality-model` and `#steps-after-the-mortality-of-the-tree-records` are kept for the links of Appendix D. The tables of coefficient values (PMSC of the Prognosis-type rate, BM0 to BM5 of the survival equations, the table of the HI variant) and the table of the cases of TN10 were removed; the arrays are described by name and the TN10 cases are one equation.
  - Resolved: record of work done.
- **HI removed.** The HI row, sentences, coefficient table and the facts `mort-hi-form5`, `mort-hi-form6` and `mort-hi-alpha` were removed from the mortality section; the HI variant stays in the other sections, and `hi/morts.f` was not read in this batch.
  - Resolved: record of work done.
- **DG in MORTS is inside bark on the YR-year basis.** The old variable table said "outside bark, of the cycle". DGDRIV gives the increment inside bark on the YR basis, and GRADD scales it to the cycle after MORTS (`base/grincr.f:431-437`, `base/gradd.f:77-90`); the equations of MORTS divide by BARK to get the outside bark increment and scale it by FINT/YR themselves (YR is 10 years, and 5 in SN, NC, OC and OP). About 95 percent.
  - Resolved: record of a correction applied.
- **The points of the line are logarithms.** The old text said that d55 and d85 are diameters ("d85 = 1.25 d55, limited to 0.125 to 5.0"). In the code, D55M and D85M are natural logarithms of diameters: D55M is divided by -1.605 as a logarithm of the diameter, T85M uses EXP(D85M), and the line is `CEPT + SLP * ALOG(DIA0)` (`ca/morts.f:386-403`). The comments of the source call them diameters. About 95 percent that they are logarithms (the numeric comparison below runs the real routine).
  - Resolved: record of a correction applied; the text describes the code.
- Code observations of this list were moved to section 15, Potential code bugs.
- **The size cap uses FINT/5 in more variants.** The old text said that the size cap uses FINT/5 in NC. It is FINT/5 in NC, OC, OP and SN, and FINT/10 in the others (`nc/morts.f`, `oc/morts.f`, `op/morts.f`, `sn/morts.f`); the same holds for G of the SDI-based model.
  - Resolved: record of a correction applied.
- **The logit limits.** The old text gave the limits of CI, BC and TT and sent the reader to the source files for the others. The limits are 70 in IE, KT, EM and BC (V2 zones), and in CI for the species 11 to 17 and 19, and 88.5 in CI for the other species and for PP of TT.
  - Resolved: record of a correction applied.
- **The protection of the best trees only in some variants.** X is multiplied by 1 - XCHECK only in AK, BC, CI, EM, IE, KT, OP, PN, TT and WC (the statements with IESTAT); the SDI-based variants and ON do not have them (counts of IESTAT in the MORTS files). The comment says 20 years after the disturbance date (`ie/morts.f:300-304`).
  - Resolved: record of a correction applied.
- **BC outside the V2 zones.** The equation was not in the old text. For the species 1 to 10 and 14 the rate is a table of rates by species class, class of basal area and class of diameter (arrays FMRT, 9 classes by two BEC classes); for the species 11, 12, 13 and 15 it is a logistic equation with one set of coefficients (`canada/bc/morts.f:357-386`, `508-626`). The code sets RIP to 99 for a species without a fit, so that every tree of it dies; every species of the four zones has a table or a fit, so that fallback is not reached (about 90 percent). The FMRT comment lists six species classes, the code has nine.
  - Resolved: record of a correction applied.
- **The comments of the old text that were checked.** The statement that the previous increment is 0.05 inch per year for a tree of 1.0 inch or less and 0.05(5 - D)/4 between 1.0 and 5.0 inches is as in the code for D after the minimum of 0.5 inch; the old sentence "in the first cycle, and when the previous increment is 0, and the predicted increment is more than 0.5 inch" is, in the code, (first cycle or previous increment 0) and the predicted increment above 0.5 inch (`ie/morts.f:273-274`).
  - Resolved: record of work done.
- **Numeric checks.** The real MORTS and distribution files were compiled with gfortran (`-fdefault-real-8`, stubs for DBCHK, OPFIND, OPGET, OPDONE, SDICAL with a given SDIMAX, CLMORTS, RDPSRT and a linear BRATIO) and compared with Python ports written from the equations of the section, on random stands. Prognosis-type MORTS (the equations of Rb, G, Ra, MORCON on the grid POT, RIPP, the species multipliers, the protection of the best trees, the size cap and SDIMAX below 5): IE 2,019, CI 1,871 and KT 1,941 values, 0 mismatches, largest relative difference 8.5E-15. SDI-based MORTS with its VARMRT-type routine and MSBMRT linked (the stand sums with DBHSDI, DBHSTAGE and the Zeide diameter, TN10 in all of its cases including the iteration of the line, the direct line, the 5 trees per acre special case and SDIMAX below 5, RN, RI with the variant differences, the iteration on D10, the size cap and the basal area check): CA 3,966, SN 3,624, NC 3,651, BM 3,638, CR 3,513, EC 3,581, SO 3,847, UT 3,724, WS 3,353, CS 3,626, LS 3,810 and NE 3,622 values, 0 mismatches, largest 2.2E-12. Survival MORTS (the six forms, the small-tree equation, the limits of the rate, the passes, with the quirk of the species index): AK 2,493, WC 2,600, PN 2,600 and OP 2,600 values, 0 mismatches, largest 5.3E-16. Distribution subroutines alone (efficiency of the 13 files and the passes): 19,429 values, 0 mismatches, largest 8.6E-13; VARMRT of ON 1,562 values, largest 3.2E-15; MSBMRT 4,401 values, largest 5.2E-16. Not run: MORTS of EM, TT, OC, ON and BC (the stand sums and the rates are written from the code and fixed by the facts `mort-eq-*`), FIXMORT (the statements are fixed by facts only), the carry-over of CEPMRT, SLPMRT and TPAMRT between cycles (the SDI test is one cycle), MORTMSB inside MORTS (QMDMSB 999; MSBMRT alone was run), CLMORTS, and the arrays IPDG and IPDG2 (the test checks that POTEN is a value of the grid POT).
  - Resolved: record of work done.
- **Facts.** 105 new facts `mort-eq-*` fix the order of the tokens of the statements of the section in the source files; 3 facts `mort-hi-*` were removed; `tools/facts.json` has 5,307 facts. `check_doc_names.py` reports only `vol-voleqdef-valid` among the facts.
  - Resolved: record of work done.
- **Constants.** The numbers of the old text (95 distinct) were searched in the new text; five were not found as such: -88.5 and -0.6001 (the minus sign is part of the expression in the new text, 88.5 and 0.6001 are present), 0.999 (replaced by the corrected statement above), 2.90 (the end of the array POT, which is now given as 0.25 + 0.05 (j - 1) for j = 1 to 54) and 45 (the number of species of HI).
  - Resolved: record of work done.

### Crown ratio change and crown width (CROWN, GEMCR, CWIDTH, CWCALC)

Corrections to the old text (applied in ModelStructure_FVS.Rmd):
- The limit of 1 percent per year is a fraction of the crown ratio at the start of the cycle (ICR x 0.01 x FINT), not a percentage point, and it applies to a decrease as well as an increase. AK limits an increase to 3 percent and a decrease to 1 percent.
  - Resolved: record of a correction applied.
- The height growth limit CRMAX is not applied in KT, in EM species LL, or in the NI-type species of IE (14 species: the species with index 12 or less, 14 and 23). It is applied in all other variants, including to the ORGANON trees of OC and OP.
  - Resolved: record of a correction applied.
- Crown ratio is held constant for trees smaller than 3.0 inches during the cycles only in KT, EM species LL and IE NI-type species; no other variant has a threshold in the cycles (the 1.0 inch test applies only when missing crown ratios are dubbed).
  - Resolved: record of a correction applied.
- The NI-type species of IE are 14, not 11.
  - Resolved: record of a correction applied.
- RANN is used in CROWN only for a tree with a diameter of zero (Weibull branch); BACHLO with RANN appears in KT, EM, IE and BC only when missing crown ratios are dubbed with DGSD of 1.0 or more.
  - Resolved: record of a correction applied.
- The code has more than three model forms: Weibull, NI-type new minus old, TWIGS, crown length regressions (CR and species of CI, EM, IE, TT, UT, WS), logistic (AK and the redwood equations), and ORGANON.
  - Resolved: record of a correction applied.
- CWIDTH has a second loop for the dead tree records of the first cycle, processes FIXCW, and CWCALC is compiled from four files (the VIE file for 19 variants, HI, the LS file for CS, LS, NE and SN, and the ON file).
  - Resolved: record of a correction applied.

Code observations: moved to section 15, Potential code bugs.
- The EFVS guide section 7.4 (the "three general types") was not compared.
  - Resolved from Essential FVS (Dixon 2002 rev. 2026, section 7.4 and 7.4.1, p. 188): the three types are the Prognosis model, the Weibull-based model and models from other systems; the guide's constraints of the Prognosis model agree with the PCR(start) definition of the Rmd. A paragraph was added at the start of "Crown ratio change".

Not documented (the text states only what was read):
- The Weibull coefficient arrays (C0, C1, WEIBA, WEIBB0, WEIBB1, WEIBC0, WEIBC1), the SN arrays MCREQN and WEIBUL, the NI-type arrays CRCON and PARM, the TWIGS arrays BCR1 to BCR4, and the AK arrays are cited by name and line only.
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The crown model table already gave the lines by variant; the lines of CS, NE and ON in it were corrected (`cs/crown.f:59-86`, `ne/crown.f:59-78`, `canada/on/crown.f:61-80`).
- The species groups of the IMAP arrays of CA, HI, PN, OC and OP, and the BC CRCONS data (CRKONST).
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now names IMAP with its lines in CA, OC, PN, WC and OP (`ca/crown.f:63-67`, `195`, and the others), and CRKONST (`canada/bc/crown.f:178-272`, `690-717`). HI is not documented in the Rmd.
- The coefficients of the Bechtold, Crookston, Donnelly and Castle equations of the western CWCALC, of the equations of the eastern CWCALC, and of R5CRWD; the species caps; the forest values of BF (forests 601 to 999).
  - Closed by the user's decision of 2026-12-17: coefficient values are not added to the Rmd, and the text names the arrays with their file and lines. The Rmd now gives the CASE blocks of the equations and caps (`vie/cwcalc.f:873-2386`), the BF statements (`vie/cwcalc.f:467-848`), the species maps (`vie/cwcalc.f:91-329`) and the R5CRWD arrays (`vws/r5crwd.f:113-266`).
- The ON species map (JSP2) and the ON crown ratio and crown width differences beyond the shared forms.
  - Resolved in part: JSP2 is now named with its lines (`canada/on/cwcalc.f:74-81`, `99`), and the ON crown ratio model is in the crown model table (TWIGS, `canada/on/crown.f:61-80`). Differences of ON beyond these were not compared.
- Crown width and crown competition factor equations in the CCFCAL routines of the western variants.
  - Resolved, no change: the CCF table of the Rmd gives the form, break diameter and lines of each variant (for example `bm/ccfcal.f:160-168`, `ci/ccfcal.f:207-239`); coefficient values are not added, by the user's decision of 2026-12-17.

### Record tripling and fertilizer (Chapter 4.3)

Corrections made to the text: the citation of section 6.4.2 of the EFVS guide for the 60/25/15 split was replaced by the source (`base/triple.f`); FMTRIP copies tree-level fire arrays, not snag attributes; the auxiliary subroutine list was corrected (OPFIND/OPGET/OPDONE/OPDEL1/RCDSET belong to FFERT); NUMTRIP is the last cycle in which tripling can occur; the ISCT array holds (start, end) per species, not (start, count, pointer).

Code observations: moved to section 15, Potential code bugs.
- The same ISCT description error ("start index, count, pointer") remains in the array table near line 1426 of `ModelStructure_FVS.Rmd`.
  - verification.md, section "Tree Data Reading", row 4: X, the same error.
  - Resolved: the ISCT row of the array table now says that ISCT(MAXSP,2) holds the first and the last position of each species in IND1 (`common/CONTRL.F77:166-167`, `base/setup.f:38-40`).

Gaps: whether `orgfert.f` is compiled in OC and OP (about 70%); stop/restart handling of tripled records beyond the saved LTRIP, NOTRIP and ICL4; the YR value by variant used in FFERT.
  - Resolved in part: `organon/orgfert.f` is in no source list (`bin/FVS*_sourceList.txt`) and is described in Chapter 9 as a developer note (section "File orgfert.f"); FFERT uses the YR of the variant from the BLKDAT files (`base/ffert.f:155-166`). The stop and restart handling of tripled records remains open.

### Stand density, CCF, SDI and relative density (Chapter 4.9)

Corrections made to existing text: "relative density by species" for the DENSE output (CCF by species) was changed to "crown competition factor by species" (R: Model Calibration array table and the DENSE paragraph); the RDJ definition in the IE and EM small-tree height text was changed to crown competition factor (`ie/regent.f:77,252,355`, `em/regent.f:77,237,341`: RDNEXT is documented as "RELATIVE DENSITY (CCF)" and starts at RELDEN); the BAL definition now says basal area distribution (`base/pctile.f` is applied to WK5 = D²·P); the DENSE output list in the function table now includes DR016, RELDM1, OLDBA, the point values and PTBAA, PTBALT; "Maximum SDI by species (for relative density)" was shortened to "Maximum SDI by species".

Code observations: moved to section 15, Potential code bugs.

Gaps (not documented in the section): the values of the SDICON, BAMAXA, R4SDI, R5SDI, C5, C6, FMSDI and RD1 to RDB coefficient arrays (cited by name and line only); CLMAXDEN equations (climate extension); BC and ON CCFCAL/SITSET internals beyond the lines cited; the ORGANON density code in OC and OP; RELSDI forms in the crown routines and the stagnation multiplier of TT and UT (only CR was read for SDIMAX use); thinning (CUTS, CUTSTK) and output (DISPLY, database, event monitor) uses of the density values; the use of CCFCAL from CRATET and the REGENT routines.

Stand relative density (section 4.9): in `vdbsqlite/dbssumry.f:301,528` RDSDI divides the integer SDI of the summary table (`vbase/disply.f:336-338`, SDI divided by GROSPC) by BTSDIX, which is not divided by GROSPC; the after-thinning records (line 528) also use BTSDIX in the denominator. The relative SDI used in the crown routines is `SDIAC / SDIDEF(ISPC)` (for example `bm/crown.f:193`), with SN `*10.0` (`sn/crown.f:177`) and CI/TT variants that use `BA / BAMAX` (`ci/crown.f:219`, `tt/crown.f:181`); only the pointer to the crown section was added to section 4.9.

## 4. Volume

### National Scale Volume and Biomass (NSVB) section and the volume subroutine description
Existing text corrected:
- The paragraph on "Subroutine VARVOL" (initialization and "Updating the tree descriptions", auxiliary subroutines) was replaced. `VARVOL` exists only in `canada/on/varvol.f`. `NATCRS`, `OCFVOL`, `OBFVOL` and `GETEQN` are entry points of `FVSVOL` in `vvolume/fvsvol.f`. `NATCRS` calls `VOLINITNVB` in NVEL, not `PROFILE` directly (`VOLINIT` calls `PROFILE` and `R6VOL`). No subroutine `R5HARV` was found in the repository. Correction (2026-12-18): with the submodule initialized, `R5HARV` is in NVEL (`volume/NVEL/r5harv.f:6`); the Rmd does not name it, so no text changed. `FORMCL` is called by `FVSVOL` for the form class, not as a Region 6 volume routine.
- The sentence that equation numbers are written to the main output file by the National Cruise Program was replaced: `SITSET` writes the volume equation number table (23 `SITSET` files contain the table).

Not verified (the text says only what was read):
- `volume/NVEL` is a git submodule (FMSC-Measurements/VolumeLibrary) pinned to commit 38548071. It must be initialized to read `nsvb.f`; no fact in `facts.json` refers to NVEL files for that reason.
  - Still open (2026-12-17). verification.md section 4.7 records that the NVBC statements were checked in a clone of the submodule at the pinned commit. The submodule is not initialized in this clone (`git submodule status`) and is a separate repository, so that check was not repeated. The text in "Calculation in subroutine NVBC" rests on that earlier check.
  - Resolved (2026-12-18, the user's decision to read NVEL). The submodule was initialized at the pinned commit (`git submodule update --init volume/NVEL`; the working tree stays clean) and `check_doc_names.py` passes all facts, `vol-voleqdef-valid` included. The steps of NVBC were read again and rewritten with the lines of `volume/NVEL/nsvb.f`. Corrections: the wood weight of step 3 is the dry weight of wood per cubic foot of `wdbkwtdata.inc` and not the specific gravity alone; the aboveground biomass is scaled by the ratio of the reduced to the gross components and then harmonized (`nsvb.f:529-541`); the carbon fraction is rounded to 3 decimals (`nsvb.f:579-584`); the green weight uses the regional factors of `regndftdata.inc` and the dead weight factor (`nsvb.f:594-605`, `1505-1564`). The paths of VOLINITNVB for trees without a height (Jenkins) and for woodland species (WOODLAND_BIO, `volume/NVEL/fia_rm.f:200`) are described with `volume/NVEL/volinit.f:694-940`.
- The coefficient tables (`tables1.inc` to `tables11.inc`, `wdbkwtdata.inc`, `regndftdata.inc`) and the routines `JENKINS` and `WOODLAND_BIO` were not read.
  - Still open (2026-12-17), for the same reason as the item above. No coefficient values are to be added (the user's decision of 2026-12-17).
  - Resolved (2026-12-18). The include files were read and the Rmd describes their structure and use without values: `tables1.inc` to `tables9.inc` hold the tables S1 to S9 by species, division and stand origin, with the coefficients of the Jenkins groups; `tables10.inc` holds carbon fractions (S10) that no statement reads, because NVB_CarbonFrac (`nsvb.f:1217-1240`) is never called and the carbon fraction comes from the species table; `tables11.inc` holds the average crown ratio by division (S11). JENKINS and WOODLAND_BIO are described by their role.
- The Westfall and others (2023) citation is in the text but not in the Literature Cited list; only the title and "Westfall, J.A. etal 2023" are in the source header.
  - verification.md, section "15 Literature Cited", row 1: P. Westfall and others (2023) is cited in the text and is not in the list.
  - Resolved in part (2026-12-17). Dixon (2002, section 5.3.1.3, p. 104) cites the same title as Westfall and others 2024, Gen. Tech. Rep. WO-104, and gives the full reference in its Literature Cited. The reference was added to Literature Cited as Dixon (2002) gives it, and the two citations in the text were changed to 2024. Open: the source header in NVEL reads "2023" (as recorded above); the user should confirm that 2024 is the year to cite.
  - Resolved (2026-12-17). The user asked for the reference to be looked up. The Forest Service PDF of GTR WO-104 is a postprint marked in press with an October 2023 cover date and 60 pages; the Crossref record of the DOI gives 2024 as the year of the final publication and no page count. The reference keeps 2024, uses the DOI 10.2737/WO-GTR-104, and leaves out the page count because it could not be confirmed on the final version.
- The unit of the per-tree weights (pounds) is inferred from the division by 2000 in `DBSCARBBIOSUMRY`; the section does not state it for the per-tree values.
  - Resolved (2026-12-17). Two places divide the per-acre sums by 2000 to give tons (`base/stats.f:109-110`, `vdbsqlite/dbscarbbiosumry.f:38-45`), `DBS_FIAVBC_TRLS` writes the per-tree arrays without conversion (`dbsqlite/dbs_fiavbc_trls.f:258-287`), and the column descriptions of FVS_FIAVBC_TreeList in Appendix C give lbs. "Use of the results in FVS" now says pounds and cites these.
- Where `ECOREG` is set was not traced. VOLS versions other than `ie/vols.f` were not compared for the NSVB block (`organon/vols.f` and `vls/vols.f` exist).
  - Resolved (2026-12-17). ECOREG is blank at the start (`ie/grinit.f:71`, same in every `grinit.f`), and is set by STDINFO field 8 (`vbase/initre.f:906-910`), by STDINFO field 2 in SN when field 8 is blank (`vbase/initre.f:948-953`) and by the ECOREGION column of the stand table (`vdbsqlite/dbsstandin.f:607-609`). `metric/vdbsqlite/dbsstandin.f` (BC, ON) does not set it. Added to "Selection of the equation" with Dixon (2002, section 5.3.1.3, pp. 104-105).
  - VOLS versions: 20 variants compile `ie/vols.f`; OC and OP compile `organon/vols.f`; BC and ON compile their own; no variant compiles `vls/vols.f`. `organon/vols.f` differs from `ie/vols.f` in the FIAVBC block in three ways: it does not store SCF in SCFV (`ie/vols.f:200-201` has no counterpart after `organon/vols.f:335`), it skips the cubic foot defect of MCFV when FIAVBC is active (`organon/vols.f:444-448`), and it sets CUBSAW_CARB without an index (`organon/vols.f:352`; see section 15). The first two were added to the text.
  - BC and ON do not have the FIAVBC keyword (no FIAVBC option in `canada/bc/initre.f` or `metric/vbase/initre.f`; no `fiavbc/` files in their source lists). The text said that the SITSET of each variant calls NVB_REGION_CHECK; corrected to every variant except BC and ON.
- The comment dated "Spring 2026" in `fvsvol.f` about the top diameter inputs for cruise types `I` and `F` is not described.
  - Resolved (2026-12-18). The comment (`vvolume/fvsvol.f:172-186`) states that the top diameters are passed to NVEL with no allowance for bark (inside bark in every variant except SN, outside bark in SN with the allowance in NVEL), and that the NFS standards should not be used with cruise type `I` nor the FIA standards with cruise type `F`. Added to "Call sequence" of the NSVB section with the statements `vvolume/fvsvol.f:191-199` and `vbase/initre.f:6388-6392`. FVSVOL does not test the combination.
- In the FIAVBC option of `INITRE` the echo of the species uses `KARD(2)` although the species is read from field 3 (`SPDECD(3,...)`); the echo may print the wrong field. Not changed.
  - Confirmed (2026-12-17): `vbase/initre.f:6457` and `6497` echo `KARD(2)`; SPDECD reads field 3. Field 2 is disabled, so the echo prints a blank species code unless field 2 has a value. Copied to section 15.

### Volume timing (initial pass, UPDATE, CUTS)

Volume timing (initial pass, UPDATE, CUTS; text in "Volume at the start of the projection" and "Volume of the removed trees"):
- CUTS and PRTRLS use the per-tree volumes stored by the last VOLS call (start-of-cycle values); VOLS is not called after the cut, so the residual tree volumes in the after treatment list are not recalculated. This is the code as read, not a tested result.
  - Resolved (2026-12-17). The only calls of VOLS in the compiled files are `base/fvs.f:211` and `base/update.f:108` (`canada/on/update.f:107` is not compiled). Added to "Volume of the removed trees and after treatment records".
- The trial totals CMCUT, SCCUT and BFCUT use PREM x (1 - PRLOST) (`vbase/cuts.f:1394-1397`) and the cut list arrays WK5, WK7 and WK6 use PREM2 = PREM - DSNG - SSNG (`cuts.f:1686-1691`). They agree when PRLOST is the same in all requests that cut a record; this equivalence was not verified.
  - Resolved, with a correction (2026-12-17; about 85%, from reading, not a run). Each request adds PREM x PRLOST to DSNG and SSNG (`cuts.f:1382-1385`), so the two agree even when PRLOST differs between requests. The exception is a record whose residual in the final pass is below 0.0005 trees per acre: the record is cut completely (`cuts.f:1631-1638`) and the remainder is in WK2, WK5, WK6 and WK7 but not in the totals. When fire is active without YARDLOSS, FMATV sets LYARD with PRLOST 0 (`cuts.f:367-368`), so no loss is taken. Added to the text.
- The thinning requests that use a volume target, and the path of stop and restart that skips the initial block of `base/fvs.f`, were not traced for volume.
  - Resolved (2026-12-17). No thinning keyword has a volume target (the targets are trees, basal area, SDI, canopy cover, relative density and the six SETPTHIN attributes); the volume totals are used only by the MINHARV tests (`cuts.f:1566-1567`, `1589-1590`). A restart from stop point 7 goes to label 19 and runs CRATET and VOLS (`base/fvs.f:86`, `190`, `197`, `211`); any other restart goes to label 41 (`fvs.f:87`, `369`), and GETSTD reads back the per-tree volumes, biomass, carbon and LSTART that PUTSTD wrote (`pg/getstd.f:394`, `574`, `610`, `655`, `728`; `pg/putstd.f:399`, `586`, `622`, `667`, `740`). Added to "Volume at the start of the projection".
- BC and ON compile `vbase/cuts.f` (`bin/FVSbc_sourceList.txt:96`, `bin/FVSon_sourceList.txt:107`); `canada/on/cuts.f` is in the repository but not in the ON source list. BC and ON compile `metric/vbase/prtrls.f` (`bin/FVSbc_sourceList.txt:93`, `bin/FVSon_sourceList.txt:103`), whose volume columns were not compared with `vbase/prtrls.f`.
  - Resolved in part (2026-12-17). The VOLS of BC and ON store the merchantable volume in WK1 (`canada/bc/vols.f:167`, `canada/on/vols.f:164`), and no file in their source lists assigns MCFV or SCFV other than by copying or scaling. `vbase/cuts.f` uses MCFV and SCFV for CMCUT, SCCUT, WK5 and WK7 (`cuts.f:1395`, `1397`, `1689-1690`); `canada/on/cuts.f` uses WK1 (`canada/on/cuts.f:1101`, `1319`). Added to the text and to section 15.
  - `metric/vbase/prtrls.f` prints CFV, WK1 and BFV converted with FT3toM3 and no sawlog column (for example `metric/vbase/prtrls.f:387`). DGDRIV of BC and ON also writes WK1 (`canada/bc/dgdriv.f:141`, `canada/on/dgdriv.f:128`); whether WK1 still holds the merchantable volume at each call of PRTRLS was not traced (open).
  - Resolved (2026-12-18). At each call of PRTRLS, WK1 holds the merchantable volume of the last call of VOLS: DGDRIV overwrites it after CUTS (`canada/bc/grincr.f:288`, `431`; `base/grincr.f:292`, `437`), and VOLS in UPDATE writes it again before DISPLY and PRTRLS(1) (`base/gradd.f:180`, `base/fvs.f:390`, `412`). Every assignment of WK1 in the BC and ON source lists was checked. Added to the CUTS paragraph of the Rmd.

### Scribner tables of ORGANON (open decision for the user)
- The two tables of the Scribner volume per foot of log length of subroutine LOGVOL (arrays SVTBL, 80 values, and SVTBL16 and SVTBL32, 6 values each, `organon/voleqns.f:963-977`; the red alder arrays of RA_LOGVOL at `voleqns.f:1313-1327` are the same) were removed on 2026-12-18 with the other coefficient values. The Rmd defines T(DI, L) and cites the arrays.
  - Open (2026-12-18). The user will look at the tables and decide whether they come back; until then they stay out of the Rmd.

## 5. Output, option processing and event monitor (Chapters 5 to 7)

### Chapter 5 (Projection Summarization Phase) vs code
Done: ECEND moved to DISPLY; RDROUT removed (root disease output through GENPRT); SVOUT duplicate removed; stop point -1 and ICYC increment added; GENPRT described; DBSSUMRY (SUMOUT), DBSCMPU (OPLIST), DBSSUMRY2 and DBSCARBBIOSUMRY (DISPLY) call sites added.
- [M] The Crookston guide says FVS_Summary2 is written at the end of the simulation of a case; in the code DBSSUMRY2 is called from DISPLY after each cycle and once more at the end (rows keyed by ICYC). The Rmd follows the code.
  - Closed (2026-12-18, the code is the truth). No change: the Rmd describes the calls of DBSSUMRY2 from DISPLY.
- [M] Array tables at the start of Chapter 5 (Output Generation Arrays, Multi-Stand Processing Arrays) were audited earlier but not rechecked in this pass.
  - Resolved (2026-12-18). Rechecked against `common/CONTRL.F77`, `common/OPCOM.F77` and the code. JOSCRT is in the named COMMON block GENRCM of GENRPT, not local (`base/genrpt.f:15`); LSTART and LFLAG had the description of the multi-stand table, and are now described for the final reports (LSTART is false from `base/fvs.f:355`; LFLAG is set true before ESOUT so that ESOUT writes no line of dashes, `base/fvs.f:454-455`, `estb/esout.f:50-54`). The other rows of both tables agree with the code. The sentence of the final report auxiliary subroutines that SDICAL computes the end-of-cycle SDI maximum was replaced: FVS calls SDICLS at the end of the projection and stores the SDI as the before-thinning and after-thinning values (`base/fvs.f:440-442`).


### Chapter 6 (Option Processing Logic) vs code
Done: step list in "Adding new keyword records" restored as numbered steps 1 to 7 with lettered sub-steps (the list structure was lost, which broke references such as "step 2b" and "step 3b"); subroutine name typo KEWYDS corrected to KEYWDS. Verified against code: OPNEW/OPNEWC, OPCOM arrays IACT/IDATE/IEVCOD, KEYCOM TABLE and ISIZE, THINABA (keyword 27, activity 226, ITRSL1 position 38), CRNMULT (keyword 96, activity 81, ITRSL1 position 3), CUTS MYACTS dimension 23, OPCACT/OPGETC/OPGET2, AGPLABEL and SPLABEL keywords, GETSTD/PUTSTD.
- [L] The statement that CUTS organizes its activities into "3 groups" was not confirmed (CUTS has several OPFIND calls on overlapping parts of MYACTS).
  - Resolved (2026-12-18). CUTS calls OPFIND for activity 200 (MINHARV) alone, for the 21 activities from 201 to 248 together and for activity 249 (pruning) alone, and a fourth call for the activities 223 to 237 suppresses THINAUTO (`vbase/cuts.f:80-84`, `397`, `403`, `429`, `1873`). The sentence now says this.
- [L] The text still says the numbers (TABLE index 96, ITRSL position 3) were true "at the time this document was written"; they are correct for the current code but will drift as keywords are added.
  - Not changed (2026-12-18). The numbers agree with the code and the sentence already says that they can change.

### Chapter 7 (Event monitor logic) vs code
Done: ALGKEY typo; TSTV1 to TSTV5 dimension rule (all sized by MXTST1 to MXTST5 PARAMETER values in OPCOM); constants array named PARMS (CONSTS in ALGCMP) in Tables 7-1 and 7-2; numbered steps restored for adding an event monitor variable and function; IEVACT column 6 described as the former Parallel Processing Extension branch weighting factor. Verified: operation codes in Tables 7-1 and 7-2 (BTOPHT 109, BBA 107, ABA 205, MIN 10900 plus argument count, GT 6), phase 1 and phase 2 evaluation around CUTS, "group 1 always known" (EVTSTV comment), N1 to N8 name tables in ALGKEY.
> verification.md, section "7.1 Event monitor logic and structure", rows 4 and 7: X for the codes of the constants in Tables 7-1 and 7-2. A run gives 8999, 8998 and 8997 (constants stored from the top of PARMS, MAXPRM = 7999) where the tables give 1001 and 1002; the codes 109, 6, 107, 205 and 10904 agree.
  - Resolved (2026-12-18, the code is the truth). Tables 7-1 and 7-2 now give 8999, 8998 and 8997, and the text before Table 7-1 says that the code of a constant is 1000 plus its location in PARMS (`base/evldx.f:74-75`), that the constants of event monitor expressions are stored from the top of PARMS (7999) down and that a stored constant is used again (`base/opinit.f:26`, `base/evcomp.f:91-92`, `base/algcmp.f:316-357`). Table 7-2 is stated to follow the expression of Table 7-1.
- [M] IEVACT column 6 and the THEN/ALSOTRY multiplier have no effect now that the Parallel Processing Extension is gone, but EVTACT still sets the column and OPSAME still tests it. Removing the feature is a code change (both routines), not a documentation change.
  - Not changed (2026-12-18). The Rmd describes the column as the former branch weighting factor; removing it is a code change and is outside this document.
- [L] The array tables at the start of Chapter 7 (Event Monitor Control Arrays, Expression Evaluation Arrays, Event Variables Groups) were audited earlier and not rechecked in this pass.
  - Resolved (2026-12-18). Rechecked against `common/OPCOM.F77`, `common/CONTRL.F77`, `base/evldx.f` and `base/evkey.f`. The dimensions of IEVACT, IEVNTS and IEVCOD are now given (MAXEVA by 6, MAXEVT by 3, MAXCOD), and the codes of group 5 are given as 501 to 899 (`base/evkey.f:45`, `base/evldx.f:103-118`) in place of "varies". The other rows agree with the code.
- [L] Other numbered or lettered step lists may have been flattened in the same way as those restored in Chapters 6 and 7 (compare against the docx list numbering). Chapters 8, 9, and 10 have not yet been checked for this.
  - Resolved (2026-12-18). The numbered lists of the 2018 docx were compared with the Rmd. In Chapters 8 to 10 the docx has two lists (the rules for best trees and the two steps of planting and natural regeneration); both parts of Chapter 10 were later rewritten from the code (the rules for best trees are a numbered list in "Best trees of the inventory, ESFLTR"), so none is flattened. Four flattened lists were found in other chapters and their list marks restored with no change of words: the tasks of the projection initialization phase in "The Main FVS Routine" (bullets), the five steps of the control loop of the projection cycling phase (numbered; the next paragraph refers to "Step 1"), the processing sequence of growth and mortality (numbered) and the users of subroutine MULTS (bullets). The two threshold diameters of REGENT are still paragraphs, because the first contains a displayed equation.

## 6. Stop and restart and the FVS API (Chapter 8)

### Chapter 8 (Stop/restart and the FVS API) vs code and rFVS
Done: Fortran stop/restart routines verified (see list in session notes: PUTSTD/GETSTD, putgetsubs, STASH, extension put/get routines, cmdline entries; STOP only in MAIN). rFVS section updated against the rFVS source (Interface repo, DESCRIPTION version 2024.07.01, 23 R files, 24 exported functions): function names and arguments, tree and species attribute names, summary columns, `fvsGetDims` values, `fvsSetupSummary`, `fvsMakeKeyFile`, `fvsUnitConversion`, examples rewritten (untested), repository link changed to USDAForestService/ForestVegetationSimulator-Interface, Suppose comparison removed.
- [M] The rFVS help for `fvsRun` says `stopPointYear` is ignored for stop point 7; the Rmd (from tests with a built FVSie) says a year above 0 must be in the first cycle. The two sources disagree.
  - Resolved on 2026-12-18 (code as the truth): `fvsStopPoint` applies the year test to code 7 (`base/cmdline.f:467-469`). Tested with FVSie built from this repository and rFVS 2026.12.04 on the rFVS test stand (`rFVS/tests/iet01.key`, inventory year 1990, 10-year cycles): `fvsRun(7, 0)`, `fvsRun(7, 1990)`, `fvsRun(7, 1991)` and `fvsRun(7, -1)` stopped at code 7, and `fvsRun(7, 2000)` ran to the end of the stand. The Rmd now says that the rFVS help is wrong on this point. The test also showed that `fvsRun(7)` with no year sets no stop request (`rFVS/R/fvsRun.R:35`); the Rmd now says so.
- [L] The rFVS examples in the Rmd were written from the function help pages and have not been run (R is not installed here).
  - Resolved on 2026-12-18: R 4 was installed, FVSie was built as a shared library (`make FVSie.so` in `bin`), and rFVS was installed from the repository. The workflow sketch and the three sketches of Advanced Use Cases ran with `rFVS/tests/iet01.key` in place of `base.key`. The site index sketch gave the same summary for every realization, because the IE diameter growth equations use site index only for species 13 and 15 to 22 (`ie/dgf.f:453-503`, `580-585`); the Rmd now says so. The test also found errors that are now corrected in the Rmd: `fvsGetSummary()` and `fvsGetSpeciesCodes()` return matrices, `fvsGetStandIDs()` returns a list, `fvsSetCmdLine()` returns the list from `.C()`, `fvsCompositeSum()` returns a list of four tables, the tree attribute `ptbal` is `ptbalt` in the API (30 tree attributes, not 25), and the license is CC0, not MIT.
- [L] "Building FVS as a Shared Library" steps and the "Future Developments" list in 8.3 are unsourced; the Installation options (devtools::install_github, local install, load_all) were not tested.
  - Partly resolved on 2026-12-18: the build steps were replaced by the `bin/makefile` command that was tested (`make FVSie.so`). Installation option 2 (`install.packages` from local source) was tested; options 1 and 3 need devtools, which was not installed. Decided by the user on 2026-12-18: Future Developments and the Comparison section are kept; the Comparison line on restart files, the Memory Management bullets and the Memory bullets of Limitations were reworded after a test of the stop with store (`--stoppoint=2,1990,stop.bin` through `fvsSetCmdLine()` stored the three stands of `rFVS/tests/iet01.key` and `--restart` reloaded them), and the Performance bullets and "Faster execution" were removed. The site index example in IE is kept with its note. The Platform bullets, Key Benefits and Coupling with External Models were not changed.
- [L] The `fvsLoad` step-by-step description and the claim that errors in FVS may not propagate cleanly to R were not checked against the rFVS code.
  - Resolved on 2026-12-18: the `fvsLoad` steps match `rFVS/R/fvsLoad.R:13-55`. The error claim was replaced by tested facts: a keyword file that cannot be opened makes `fvsSetCmdLine()` and `fvsRun()` return 1, and an invalid keyword is written to the main output file while `fvsRun()` returns 0.
- [M] The text of "Other similar routines exist for the root disease, west-wide pine beetle, and budworm extensions" matches RDPPPT/RDPPGT, BMPPPT/BMPPGT, and BWEPPPT (budworm has no BWPPPT/BWPPGT pair).
  - verification.md, section "8.2.1 Subroutines called within FVS", row 4: V (verified). Closed.
- rFVS 2026.12.04 (FVS-Interface repository, USDAForestService/ForestVegetationSimulator-Interface, commit 2534e90 of 2026-12-15; the only repository of that name found) adds six functions to the 24 of 2024.07.01. Decided by the user on 2026-12-18: the Rmd documents 2024.07.01 and leaves the six functions out; the note on them was removed.
- The FVS-Interface repository also shows how stop points are used outside rFVS itself: the custom run scripts of fvsOL (`fvsOL/inst/extdata/customRun_fvsRunAcadian.R:85-90`, `customRun_fvsRunHi.R:63-76`) call `fvsRun(7, 0)` to find the records with missing height or crown ratio, then `fvsRun(1, -1)` to replace the values that FVS filled in; `AcadianGY.R:46` notes that this imputation was disabled "due to problems with FVS stop point 7". This bears on the Stop point 8 option below.

### Stop point 8 option

Not implemented. Cycle 0 only. Goal: externally imputed heights, crown ratios and volumes overwrite the FVS values, are used in the stand-level calculations, and are written to the output database.

#### Summary

- Stop point 7 (`base/fvs.f:185`) is before CRATET (`fvs.f:197`). The covariates needed to impute height and crown ratio (BAL, PCT, PCCF, PTPA, BAAA by point, SDIAC) come from DENSE inside CRATET and do not exist at stop 7. Stop 7 can only identify records with `ht` or `cratio` equal to 0.
- OC (`oc/cratet.f`): PREPARE 269, first DENSE 499, height-diameter adjustment and height dubbing 578-755, `CALL CROWN` 856, DGDRIV calibration 875, REGENT 912, DENSE 937, SDICHK 948. For valid ORGANON trees PREPARE dubs height and crown ratio before the first DENSE, using ORGANON's own covariates.
- After CRATET (`fvs.f`): ESFLTR 201, CWIDTH 207 (uses HT and ICR), VOLS 211 (overwrites CFV, MCFV, SCFV, BFV), totals 215-259, DISPLY 321 (loads the summary row from the totals), PRTRLS(1) 328 (database tree list through DBSTRLS), FVSSTD(1) 337. Any stop before line 215 reaches the output database.
- Option 1, one stop after VOLS (before `fvs.f:215`): sets height, crown ratio and volume. Values computed earlier from FVS's heights and crown ratios stay stale: CRATET calibration (DG uses ICR and HT/AVH, `oc/dgf.f:331-335`), AVH and CCF from DENSE, CWIDTH crown widths (printed by PRTRLS, `vbase/prtrls.f:350,460`), ABIRTH from FINDAG (`oc/cratet.f:904`), ESFLTR best-tree flags (`estb/esfltr.f:117`), and the counts of missing heights and crown ratios.
- Option 2, one stop before CWIDTH: cannot set volumes, because VOLS (`fvs.f:211`) overwrites them. Not viable alone.
- Option 3, a stop inside CRATET plus a stop after VOLS: the only placement where the calibration, DENSE, SDICHK, CWIDTH and VOLS use the external values. It needs edits to `cratet.f` in 24 variants.
- AVH (top height) and RELDEN (stand CCF) cannot be set through the API. `fvsTreeAttr` handles tree arrays; `fvsSpeciesAttr "spccf"` sets RELDSP but RELDEN is assigned only in DENSE (`dense.f:223-247, 285-297`); `fvsEvmonAttr "bccf"` and `"btopht"` write TSTV1 copies that EVTSTV reloads. DENSE recalculates AVH and RELDEN at each call (CRATET, `grincr.f:311`, `gradd.f:192,244`). To make them reflect external values, set the tree attributes before DENSE runs (option 3).
- Risk of option 3: heights set before the height-diameter adjustment (`oc/cratet.f:578-`) are treated as measured heights and enter that calibration. There is no field that marks a height as imputed.
- Stop 8 in option 3 is inside CRATET, which returns up the call stack. Locals of CRATET are lost unless saved. Restart from a stop-with-store file in a new process would not restore them; continuing in the same process would.

#### Suggested code modifications

##### 1. `base/cmdline.f`: allow stop codes 8 and 9 (line 64)

```fortran
      keywordfile = " "
-     maxStoppts = 7
+     maxStoppts = 9
      stopptfile = " "
      fvsRtnCode = 0
```

`fvsStopPoint` (`cmdline.f:400`) compares `LOCODE` with the requested code and has no other range check, so no other edit is needed there. `--stoppoint=` clamps to `maxStoppts` (`cmdline.f:125-130`).

##### 2. `common/GLBLCNTL.F77`: document the codes (comment block, after the code 7 entry)

```fortran
C                        8 = Stop inside CRATET at cycle 0, after the first
C                            call to DENSE and before heights and crown
C                            ratios are dubbed.
C                        9 = Stop at cycle 0 after VOLS and before the
C                            volume totals are built.
```

##### 3. Option 1 only (one stop after VOLS): `base/fvs.f`

Restart dispatch (lines 85-90):

```fortran
      if (IRSTRTCD.lt.0) return
      if (IRSTRTCD.eq.7) goto 19
+     if (IRSTRTCD.eq.9) goto 22
      if (IRSTRTCD.ge.1) goto 41
```

After VOLS (line 211):

```fortran
C     COMPUTE INITIAL VOLUME STATISTICS
C
      CALL VOLS
+C
+C     PROCESS STOPPOINT 9: EXTERNAL HEIGHT, CROWN RATIO AND VOLUMES
+C
+      CALL fvsStopPoint (9,ISTOPRES)
+      IF (ISTOPRES.NE.0) RETURN
+      CALL fvsGetRtnCode(IRTNCD)
+      IF (IRTNCD.NE.0) RETURN
+C     BRANCH HERE IF RESTARTING FROM STOPCODE 9
+   22 CONTINUE
C
C     COMPUTE INITIAL PERCENTILE POINTS IN THE DISTRIBUTION OF
```

(Use code 8 instead of 9 if this is the only new stop.)

##### 4. Option 3, stop 8 inside CRATET

`base/fvs.f`, restart dispatch and the CRATET call (lines 85-90 and 196-198):

```fortran
      if (IRSTRTCD.eq.7) goto 19
+     if (IRSTRTCD.eq.8) goto 19
      if (IRSTRTCD.ge.1) goto 41
...
      CALL SDICLS(0,0.,999.,1,SDIAC,SDIAC2,STAGEA,STAGEB,0)
      CALL CRATET
+     CALL fvsGetRtnCode(IRTNCD)
+     IF (IRTNCD.NE.0) RETURN
+     CALL getAmStopping (ISTOPDONE)
+     IF (ISTOPDONE.NE.0) RETURN
C
C     SET CALIBRATION AND FLAG BEST TREE RECORDS FOR ESTAB. MODEL.
```

`oc/cratet.f` (the same pattern is needed in each `cratet.f`; the insertion point differs by variant). Declarations, top of routine, and the stop:

```fortran
      SUBROUTINE CRATET
      IMPLICIT NONE
...
+     LOGICAL LRESUME
+     INTEGER ISTOPRES
+     SAVE
+     DATA LRESUME/.FALSE./
...
      CALL DBCHK (DEBUG,'CRATET',6,ICYC)
+C----------
+C  RESUMING AFTER STOP POINT 8: SKIP THE PART ALREADY DONE
+C----------
+     IF (LRESUME) GO TO 61
```

At label 60 (`oc/cratet.f:575`):

```fortran
   60 CONTINUE
      DO 65 I=1,MAXSP
      KNT(I)=0
   65 CONTINUE
+C----------
+C  STOP POINT 8 (CYCLE 0 ONLY): TREE LIST AND DENSE STATISTICS ARE
+C  AVAILABLE; HEIGHTS AND CROWN RATIOS ARE NOT YET DUBBED.
+C----------
+     IF (LSTART) THEN
+       CALL fvsStopPoint (8,ISTOPRES)
+       IF (ISTOPRES.NE.0) THEN
+         LRESUME = .TRUE.
+         RETURN
+       ENDIF
+     ENDIF
+  61 CONTINUE
+     LRESUME = .FALSE.
C----------
C  ENTER LOOP TO ADJUST HEIGHT-DBH MODEL FOR LOCAL CONDITIONS.  IF
```

The `GO TO 60` earlier in the routine (when there are no dead records) lands on label 60, so the stop is reached on both paths. For OC and OP, PREPARE (`oc/cratet.f:269`, `op/cratet.f`) runs before this point, so heights and crown ratios of valid ORGANON trees are already dubbed there; for those trees the stop would have to be before the PREPARE call, where the DENSE statistics do not yet exist.

`fvsTreeAttr` uses `IREC1` as the expected record count while LSTART is true (`apisubs.f`, `ntest = IREC1`).

##### 5. Option 3, stop 9 after VOLS: `base/fvs.f`

Same insertion as in section 3 (code 9, label 22, dispatch line `if (IRSTRTCD.eq.9) goto 22`). External volumes are then set after VOLS and before the per-acre conversion and percentile block, so OCVCUR and the other totals, DISPLY (`vbase/disply.f:298-302`), PRTRLS and the database use them.

##### 6. Not covered by the modifications above

- Rerunning DENSE or CWIDTH after an overwrite (option 1): add `CALL DENSE` and `CALL CWIDTH` after the new stop. CRATET's calibration cannot be rerun.
- Biomass and carbon: no `fvsTreeAttr` name exists for ABVGRD_BIO and the related arrays.
- Rmd: the stop-point table and the API section need rows for codes 8 and 9.

## 7. ORGANON-FVS variants (Chapter 9)

### Chapter 9 (ORGANON-FVS variants) findings
Text corrected: size minimum (DBH at least 0.1 inch) and the mortality condition (sum of MORTEXP greater than zero in `oc/morts.f`).
Open:
- Species counts: text says PN 38 and CA 49; MAXSP is 39 in `pn/` and `op/`, 50 in `ca/` and `oc/`. Not changed; check against the variant overviews (about 60 percent likely stale).
  - verification.md, section "9.2.2.1 Species codes", row 1: P, with the same MAXSP values (39 in PN and OP, 50 in CA and OC).
  - Resolved on 2026-12-18: code as the truth, CA has 50 species codes, all used (`ca/blkdat.f:154-162`), and PN has 38 codes and one unused place (`pn/blkdat.f:134-140`); the text now says 50 for CA and keeps 38 for PN. The numbers 38 and 49 came from the 2018 document.
- Not added to the text: `CYCLG = ICYC - 1` passed to EXECUTE; `base/exorganon.f` stub in 23 other source lists.
  - Resolved on 2026-12-18: CYCLG is defined with equation {3.6.2.3.9} (the FVS cycle number minus 1), and the `base/exorganon.f` stub is named in the Rmd.
- Not confirmed: PN/CA foundation history, the 3.0 inch breakpoint wording (REGENT blends over 2.0 to 4.0 inches), ln(DDS) conversion after EXECUTE, default `VERSION` in `op/grinit.f`.
  - Resolved on 2026-12-18: the PN and CA foundation history and the 3.0 inch wording come from the 2018 document; the history is kept as that source states it. The 3.0 inch wording was replaced in both places ("Tree size limits" and "Small tree diameter and height growth"): REGENT takes the non-valid records below XMAX and weights its height growth between XMIN and XMAX, 2.0 and 4.0 inches for most species, and in OC its diameter growth between 1.5 and 3.0 inches (`oc/regent.f:102`, `176`, `244-245`, `347-354`; `op/regent.f:117-118`, `202`, `282-283`). The ln(DDS) conversion after EXECUTE is equation {3.6.2.3.41} (batch B1), and VERSION in OP is set by SITSET (`op/sitset.f:58-70`, batch B6).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON height calibration (OC and OP, section 3.6.2.3)

ORGANON height calibration (OC and OP, section 3.6.2.3):
- The comments in `oc/cratet.f:165-167` and `op/cratet.f:154-156` say that only valid ORGANON trees are passed to PREPARE, but the loop that fills the ORGANON arrays (`oc/cratet.f:219-239`, `op/cratet.f:208-228`) loads all IREC1 records, with a surrogate FIA species from ORGSPC for the invalid species, and PREPARE is called with IREC1 records. Whether EDIT or HDCALIB excludes the invalid-species records from the height calibration was not traced.
  - Resolved on 2026-12-18: HDCALIB uses every record with a height above 0 (`organon/start2.f:112-116`, `154-160`), so the surrogate-code records of species that are not valid ORGANON species, and the heights that CRATET raised to 4.6 feet, enter the calibration of their group; the Rmd now says so. The CRATET comment is wrong on this point.
- RAP (model type 4) is documented only for the EDIT checks; the OC and OP variants select SWO, NWO and SMC only. The checks of EDIT (SERROR, TERROR, warnings) and DGCALIB are documented in the Rmd (sections "ORGANON PREPARE: EDIT checks" and "ORGANON diameter growth calibration"); the RAP checks of EDIT are documented in the Rmd, and the other RAP branches of ORGANON are not.
  - Resolved on 2026-12-18: the RAP branches are documented in the RAP section (batches B6a and B6b).
- The ORGANON predicted height equations (PTRHT) are documented in section 3.6.2.3 (equations {3.6.2.3.10} to {3.6.2.3.16}), but the values of the coefficient arrays HDPAR and HD40PAR are cited by name and line only.
  - Resolved on 2026-12-18: the arrays are cited by name and line, in line with the user's decision on coefficients (section 2).
- F_H40 passes the breast-height age to SITECV_F_EDIT without conversion and the site index in meters; the curves are described in the source comment as metric and unpublished (J. Flewelling). SITEF_C_EDIT has no reference for its coefficients (`organon/start2.f:765-796`).
  - Resolved on 2026-12-18: the Rmd names the curves as the unpublished metric curves of J. Flewelling ("ORGANON predicted height").
- The site index passed to HS_H40, B_H40 and F_H40 is SI_1 and SI_2 as imputed by EDIT when one is missing (`organon/prepare.f:356-368`); the stand equations therefore use an imputed site index in that case.
  - Resolved on 2026-12-18: documented; the Rmd table of the completion of a missing site index cites `organon/prepare.f:356-368`.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON crown ratio dubbing (OC and OP, section 3.6.2.3)

ORGANON crown ratio dubbing (OC and OP, section 3.6.2.3, equations {3.6.2.3.17} to {3.6.2.3.24}):
- Subroutine INGRO_FILL (`organon/execute2.f:1153`) dubs height and crown ratio of ingrowth trees with HD_SWO, HCB_SWO and a different limit on HCB (0 to 0.95 HT), but no `.f`, `.F77` or `.c` file outside `archive/` and `working/` calls it (grep). It is not described in the text.
  - Resolved on 2026-12-18: INGRO_FILL is in the table of routines that do not run (batch B8).
- Dubbed ORGANON crown ratios are limited to 0.05 to 1.0 (5 to 100 percent), and the FVS Weibull dubbing in CROWN is limited to 5 to 95 percent; ORGANON values are not limited to 95 when loaded (`oc/cratet.f:359`).
  - Resolved on 2026-12-18: documented (the Rmd says that the reloaded ICR is not limited to 95, `oc/cratet.f:359`).
- All records, including those of non-valid species with a surrogate FIA code, enter CRCALIB and PRDCR, but only valid ORGANON trees are reloaded; the effect of the surrogate records on the calibration multiplier was not traced (same note as for heights).
  - Resolved on 2026-12-18: CRCALIB uses every record with a crown ratio above 0 (`organon/start2.f:346-381`), including the surrogate-code records; the Rmd now says so. The size of the effect on the multiplier was not measured.
- The coefficient arrays HDPAR, HD40PAR, HCBPAR, MCWPAR and DIBPAR (SWO, NWO and SMC) are tabulated in the Rmd, extracted from the source by script. The DG, mortality, height growth and other arrays are not. The CCFL and BAL arrays for trees above 50 inches (CCFLL, BALL, classes by inch) are documented in the Rmd under equation 3.6.2.3.18. Equation 3.6.2.3.18 as written uses tenth-inch classes for all records, which differs from the by-inch classes above 50 inches. Model type 4 (RAP) is not documented.
  - Resolved on 2026-12-18: the arrays are cited by name (user's decision on coefficients); the by-inch classes above 50 inches are described with equation {3.6.2.3.18} (GET_CCFL_EDIT), and RAP is documented (batch B6).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON tripling (OC and OP, section 4.3.1)

ORGANON tripling (OC and OP, section 4.3.1, equations {4.3.1.4} and {4.3.1.5}):
- INDS(5) is set to 0 in `oc/grinit.f:360` and `op/grinit.f:358` and nothing else in the `.f` and `.F77` files outside `archive/` and `working/` assigns it (grep), so GROW, DGTRIP, HGTRIP and XTRIP never triple in OC and OP. The code is described as inactive.
  - Resolved on 2026-12-18: documented as code that does not run.
- A record of a major group that DGTRIP triples is a candidate for HGTRIP in the same cycle (`organon/grow.f:110,115-153`), so up to nine records could result from one. This was read from the code, not tested.
- The ORGANON split is one third of the trees per acre for each record; `oc/dgdriv.f:60-80` and `op/dgdriv.f` describe the FVS 60, 25 and 15 percent split. How FVS would read back a changed NTREES from EXECUTE if INDS(5) were 1 was not traced.
  - Resolved on 2026-12-18: not traced further, because INDS(5) is never set in OC or OP.
- The wood quality arrays (BRCNT, BRHT, BRDIA, JCORE) that XTRIP also copies, and the extra record-count conditions when WOODQ is true, are not documented; WOODQ is off by default (`oc/grinit.f:365`).
  - Resolved on 2026-12-18: the wood quality code is documented as code that does not run (batch B9).
- The values of the arrays DGLRES, DGURES, HGLRES and HGURES are cited by name and line only.
  - Resolved on 2026-12-18: cited by name and line, in line with the user's decision on coefficients.

### ORGANON PREPARE: EDIT checks

Verified in `organon/prepare.f`, `oc/cratet.f` and `op/cratet.f`; documented in the Rmd, equations 3.6.2.3.25 and 3.6.2.3.26.

- PREPARE calls EDIT first (`prepare.f:67`). When EDIT sets ERROR, PREPARE returns with IERROR = 1 before any calibration or dubbing (`prepare.f:71-74`): HDCALIB, PRDHT, CRCALIB, PRDCR and DGCALIB are all skipped for the stand. The stand then goes to the FVS dubbing and calibration in CRATET with the heights and crown ratios as input (the arrays CRATET reloads are unchanged; not traced to the end, about 85 percent).
- CRATET writes the error and warning codes only when DEBUG is on (`oc/cratet.f:276`; `op/cratet.f` has the same logic). Without DEBUG an aborted PREPARE is silent.
- Stand errors, array SERROR (`prepare.f:199-245`). EDIT returns at the first of codes 1 to 13 that is set (`prepare.f:233-238`); code 5 is set later, at `prepare.f:339-342`:

| Code | Condition |
|---|---|
| 1 | NTREES below 1 or above 2000 |
| 2 | model type outside 1 to 4 |
| 3 | NPTS of 0 or less |
| 4 | both site indices 0 or less |
| 5 | no basal area in the major species groups (B6SBA of 0 or less) |
| 6 | even-aged and BHAGE of 0 or less |
| 7 | not even-aged and BHAGE above 0 |
| 8 | even-aged and STAGE - BHAGE of 1 or less |
| 9 | any of the three maximum SDI values above 1000 |
| 10, 11, 12, 13 | model type 4 only |

- Tree errors, array TERROR (`prepare.f:250-271`); any one of them aborts PREPARE for the whole stand (`prepare.f:273-280`):

| Code | Condition |
|---|---|
| 1 | species code not in SCODE1 (type 1), SCODE2 (types 2, 3) or SCODE3 (type 4), from CKSP_EDIT |
| 2 | DBH of 0.09 or less |
| 3 | height above 0 and 4.5 or less (a height of 0 or less only sets MISSHT) |
| 4 | crown ratio above 1.0 (a crown ratio of 0 or less only sets MISSCR) |
| 5 | EXPAN below 0 |

- CRATET sets DBH to at least 0.1 and a height above 0 to at least 4.6 before the call (`oc/cratet.f:231-233`), and loads the FIA surrogate code for species that are not valid ORGANON species, so codes 1 to 3 of TERROR cannot occur from those inputs. A crown ratio above 100 percent in ICR would set code 4.
- Warnings, array SWARNING, do not stop PREPARE (`prepare.f:372-459`): (1) SI_1 outside 40 to 150 (type 1) or 90 to 142 (types 2, 3); (2) SI_2 outside 50 to 140 (type 1) or 90 to 142 (types 2, 3); (3) the tallest tree of a species is above the maximum height for the site index; (4) even-aged with BHAGE below 10 (types 1 to 3); (5) basal area of the major groups plus hardwoods below 20 percent (type 1) or 50 percent (types 2, 3) of the stand; (6) fewer than 50 records; (7) 50 percent or more of the major-group trees are older than the growth-effective age limit (CKAGE_EDIT); (8) BHAGE above 500 (type 1) or 120 (types 2, 3). TWARNING flags a tree whose height is above 4.5 + B0 DBH/(1 - B1 DBH), with B1 = -0.04484724 and B0 by species (`prepare.f:461-482`).
- EDIT also counts the records with a measured diameter growth (RADGRO above 0) per species group, which sets RAD and turns on DGCALIB (`prepare.f:484-487`).
- Not replicated in the R script written for these routines: the EDIT checks, the warnings, and the DGCALIB step.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON DGCALIB: open points

- The ORGANON diameter growth equations DG_SWO, DG_NWO_RUN and DG_SMC, with the DGPAR coefficients, the thinning and fertilizer adjustments, and the genetic gain and Swiss needle cast multipliers, are documented in the Rmd (equations 3.6.2.3.34 to 3.6.2.3.40). DG_RAP is not.
  - Resolved on 2026-12-18: DG_RAP is documented in the RAP section (batch B6a).
- PN, YSF (fertilizer) and INDS(14), INDS(15), RVARS(6) to RVARS(8) (genetic gain, Swiss needle cast) are set only to their initial values in OC and OP (`oc/grinit.f`, `op/grinit.f`); no statement of the OC, OP, VORGANON, base or common directories sets them. The fertilizer, genetic gain and needle cast adjustments are therefore 1.0 in OC and OP. A search of the *.f and *.F77 files; an .INP file field that sets them was not found in `vorganon/org_intree.f`.
  - Resolved on 2026-12-18: documented (the YSF and the multipliers of 1.0 in OC and OP).
- The RAD field of the first line of the ORGANON .INP file, when it is F, sets INDS(3) to 0 (`vorganon/org_intree.f:134`). INDS(3) is the diameter growth calibration flag of EXECUTE; PREPARE (DGCALIB) does not test it, so the F value turns off only the attenuated use of the multiplier, not its calculation.
  - Resolved on 2026-12-18: documented (`vorganon/org_intree.f:134` is cited in the Rmd).
- When EDIT fails because a stand has more than 2000 live records (SERROR 1), no message is written without DEBUG and FVS uses its own dubbing and calibration for the stand.
  - Resolved on 2026-12-18: documented (the Rmd says that CRATET writes the error codes only with DEBUG).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON first cycle and restart: open points

- Restart from stop point 2 gives the same summary as the uninterrupted run for OC (the repository test oct02, and a run with the DGDRIV and CRATET debug output on, in which INDS and STOR of the restarted cycles equal those of the uninterrupted run). Restarts from stop points 1, 3, 4, 5 and 6 at year 1990 were tried with the multi-stand file oct01.key and gave fewer stand summaries than the uninterrupted run (42 of 68 lines); this was not investigated, and may come from the use of a stop year with several stands.
  - Corrected on 2026-12-18: the cause of the missing stands was found by a run. In the run that stops and stores, the first stand that does not reach the stop point after a stand that stopped ends with "FVS19 ERROR: INCORRECT RECORD TYPE OR END OF DATA FOUND WHILE READING SAMPLE TREE SCRATCH FILE" from PRTEXM (`vbase/prtexm.f:70-144`), and the run ends with return code 40, so the later stands are not run, and the restart file holds only the stands that stopped. In oct01.key the fourth stand (inventory year 1993) does not reach a stop year of 1990. Reproduced with FVSoc at stop points 1 and 2, and with FVSie (the rFVS test stand with the second stand moved to 1993), with and without a stop point file, and with a bare-ground second stand (NOTREES). The year is not the cause. Recorded in section 15.
- The ORGANON mortality variables in STOR(1), STOR(2), STOR(5) and STOR(6) (NO, RD0, A1MAX, PA1MAX) are not described in the Rmd.
  - Resolved on 2026-12-18: documented in the mortality section (batch B5).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON .INP file: open points

- Checked with a run of OC on a small .INP file (6 records, 5 points): the summary gives 7 trees per acre for expansion factors that add to 35, the calibration multiplier of line 2 appears in ACALIB(1,1), RAD = F sets INDS(3) to 0, and CRATET reports LORGPREP = T.
- The fields NEST, MAJOR, MINOR, MEXP, EDITION, the breast height age, the planting density and line 5 of the file are read and not used by ORG_INTREE. Whether other code reads them was not searched beyond this file.
  - Resolved on 2026-12-18: documented (the Rmd table of the .INP fields marks them as read and not used).
- The radial growth of the file goes to DG without conversion; with IDG set to 1 or 3 the field is taken as a diameter (`oc/cratet.f:482-493`). The unit of the .INP value in the ORGANON program was not checked.
  - Still open: the unit of the radial growth in the ORGANON program itself was not checked; see the RADGRO item in section 15.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON audit tracker

Plan: close the gaps found by the audit of `organon/*.f`, `vorganon/*.f`, `oc/*.f` and `op/*.f` against `ModelStructure_FVS.Rmd` (110 of 193 `organon/` routines were not mentioned). Each batch ends with the checks (`check_doc_names.py` 0 failing facts, every equation with one Where block and unique tags, numeric check where an equation is documented) and an update of this table. New sections go in the chapter "ORGANON-FVS variants" after "ORGANON growth and mortality estimates"; equation tags continue from 3.6.2.3.41. Model types are named SWO, NWO, SMC and RAP. The audit script (list every SUBROUTINE or FUNCTION in the four directories and count its name in the Rmd) is kept outside the repository.

| Batch | Content | Routines | Status | Commit | Rmd section |
|---|---|---|---|---|---|
| B0 | Tracker; chapter 9 heading renamed "ORGANON-FVS variants" | | done | | |
| B1 | FVS-side hooks | DGDRIV ln(DDS) conversion and error report, HTGF, MORTS, REGENT, CROWN (OC and OP), EXECUTE data flow | done | | "Data exchange between FVS and ORGANON in each cycle" (equations 3.6.2.3.41 to .45) |
| B2 | Growth-cycle checks and growth effective age | EDIT_RUN, CKSP_RUN, CKAGE, SPGROUP_RUN, GET_ORGRUN_EDITION, HS_HG, B_HG, F_HG, whphg.f (HS_HG_EDIT, B_HG_EDIT, F_HG_EDIT noted; WHHLB_* in B6a) | done | | "Checks of the projection cycle and the growth effective age" (equations 3.6.2.3.46 to .48) |
| B3 | Height growth | HTGRO1, HTGRO2, HG_SWO, HG_NWO, HG_SMC, HG_RAP, HG_FERT, HG_THIN, LIMIT, RAGEA, RAH40, RASITE, CON_RASI, HTFORTY, HGMOD part of GG_MODS and SNC_MODS (HS_HG, B_HG, F_HG were done in B2; WHHLB_* go to B6a) | done | | "Height growth (OC and OP)" (equations 3.6.2.3.49 to .58) and the HGPAR table of "ORGANON coefficient arrays (OC and OP)"; WHHLB_HG is in the RAP section (B6a) |
| B4 | Crown growth and crown closure | CROWGRO, MAXHCB_SWO/NWO/SMC, CRNCLO, CROWN_CLOSURE, CALC_CC, GET_CCFL, OLDGRO (used here; B5 refers to it), LCW_SWO/NWO/SMC, HLCW_SWO/NWO/SMC, CW_SWO/NWO/SMC (the RAP versions go to B6a) | done | | "Crown growth and crown closure (OC and OP)" (equations 3.6.2.3.59 to .66) and the LCWPAR, DACBPAR, CWAPAR and MAXPAR tables of "ORGANON coefficient arrays (OC and OP)" |
| B5 | Mortality | MORTAL_RUN, PM_SWO/NWO/SMC, RAMORT, QUAD1, PM_FERT, SUBMAX, GET_BAL, the STOR variables NO, RD0, A1MAX, PA1MAX (OLDGRO was documented in B4; QUAD2 and PM_RAP in B6b) | done | | "Mortality (OC and OP)" (equations 3.6.2.3.67 to .76) and the MPAR tables of "ORGANON coefficient arrays (OC and OP)" |
| B6a | RAP structure and growth | HCB_RAP, A_HCB_RAP, MCW_RAP, LCW_RAP, HLCW_RAP, CW_RAP, MAXHCB_RAP, DG_RAP, DIB_RAP, DOB_RAP, HG_RAP, HD_RAP, A_HD_RAP, HD40_RAP, WHHLB_* (RUN and EDIT versions), RAP branches | done | | "Red alder plantation model type (RAP) in the OC and OP source" (equations 3.6.2.3.77 to .80 and .83) and the RAP tables of "ORGANON coefficient arrays (OC and OP)"; RAP is not reached in OC or OP |
| B6b | RAP mortality, tripling, arrays | PM_RAP, QUAD2, DGRES_RAP, HGRES_RAP, SUBMAX and MORTAL_RUN RAP values, RAP arrays | done | | same section (equations 3.6.2.3.81 and .82) and the RAP tables; the RAP volume routines are in B7c |
| B7a | OSU volume interface and keywords | VOLCAL, EDIT_VOL, SPGROUP_VOL, CKSP, GET_ORGVOL_EDITION, the LORGVOLS branch of VOLS, ORGVOLS, OSUCFVOL, OSUBFVOL | done | | "OSU volume equations (OC and OP)" (keyword and error tables) |
| B7b | OSU volume equations (SWO, NWO, SMC) | CF, SWO_DIB, NWO_DIB, SWO_DIB1FT, NWO_DIB1FT, SWO_CCFV, NWO_CCFV, SWO_HCFV, NWO_HCFV, SWO_TAPER, NWO_TAPER, SCRIB_VOL, LOGVOL | done | | same section (equations 3.6.2.3.84 to .90), the SVTBL table and the volume array tables of "ORGANON coefficient arrays (OC and OP)" |
| B7c | OSU volume, red alder and RAP | TAPER_RA, RA_MH, RA_SCRIB, RA_LOGVOL, RAP_DIB, RAP_DIB1FT, RAP_CCFV, RAP_HCFV, RAP_TAPER; RA_CFV and LOG_TABLE (not called) | done | | same section (equation 3.6.2.3.91) |
| B8 | Keywords, output, remaining routines | ORIN keyword block (END, ORGINFO, ORGVOLS, INPFILE, OSUCFVOL, OSUBFVOL, ORGOFF), ORGTAB, GETORGV, VARPUT, VARGET, VARCHPUT, VARCHGET, orgfert.f (not compiled), routines that are never called (GET_ORGRUN_EDITION, GET_ORGEDIT_EDITION, GET_ORGVOL_EDITION, CROWN_CLOSURE, INGRO_FILL, LOG_TABLE, RA_CFV); names added for PM_FERT, PHTS, HS_HG_EDIT, B_HG_EDIT | done | | "ORGANON keywords, output table and stored state (OC and OP)" (tables of keywords, ORGOFF tests, ORGTAB blocks, VARPUT values, routines that do not run) |
| B9 | Inactive code (text only) | WOODQUAL, SPGROUP_WOOD, WHHLB_SI_UC_WOOD, TAPER_RA_WOOD, WQ_FILL, WQ_CALC, BRANCH, CORE, WQ_END (woodqual.f, woodq2.f); pruning (INDS(6), PRUNE, NPR, PRAGE, PRLH, PRDBH, PRHT, PRCR, PREXP) | done | | "Wood quality and pruning code that does not run (OC and OP)" (routine table and four reasons) |
| B10 | Reconciliation | audit rerun (227 routines, functions and entries of `organon/`, `vorganon/`, `oc/` and `op/`: all 227 named in the Rmd, 0 not mentioned); model type integers replaced with SWO, NWO, SMC and RAP in the older ORGANON sections (the integer, name and abbreviation table and the RAP selection paragraph keep the integers); the three paragraphs of "ORGANON growth and mortality estimates" that deferred to the OC and OP variant overview documents now name the sections that hold the equations; GRINIT table cites corrected (INDS(9) 364 and 362, ACALIB 384-388 and 382-386, YST and the fertilizer arrays 432-443 and 430-441); names PM_FERT, PHTS, HS_HG_EDIT and B_HG_EDIT added | done | | "ORGANON-FVS variants" chapter, older ORGANON sections |

### ORGANON FVS-side hooks (batch B1): open points

- In OP, the statements of DGDRIV, HTGF, REGENT, MORTS and CROWN were compared with the OC ones by reading and by regular expression facts; the numeric check (a run of FVSoc with a 10-year cycle, DEBUG on DGDRIV, HTGF, MORTS, CROWN, GRADD: equations 3.6.2.3.41, .43 and .45 matched for all 36 valid-tree records of two cycles, and equation .42 matched within the 0.01 inch rounding of the printed diameter) was made for OC only.
- The Rmd sections "Small tree diameter and height growth", "Mortality" and "Crown ratio change" under "ORGANON growth and mortality estimates" said that the ORGANON equations are detailed in the OC and OP variant overview documents; batch B10 replaced those sentences with pointers to the sections that hold the equations.

Audit result after B10: the audit lists every SUBROUTINE, FUNCTION and ENTRY of `organon/`, `vorganon/`, `oc/` and `op/` (227), whether the file is in `bin/FVSoc_sourceList.txt` or `bin/FVSop_sourceList.txt` (all are), the number of CALL or function references in the base, variant, extension and ORGANON directories, and the number of mentions of the name in the Rmd (all 227 are mentioned). The routines with no reference are GET_ORGRUN_EDITION, GET_ORGEDIT_EDITION, GET_ORGVOL_EDITION, CROWN_CLOSURE, INGRO_FILL, LOG_TABLE, RA_CFV and WOODQUAL (the entries CRCONS, DGCONS, HTCONS, MORCON and REGCON are called by `ie/rcon.f`, which the audit did not search); they are in the tables of the sections "ORGANON keywords, output table and stored state (OC and OP)" and "Wood quality and pruning code that does not run (OC and OP)". The audit counts names, not the depth of the description; 29 names are mentioned once.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON growth-cycle checks (batch B2): open points

- Numeric check of HS_HG, B_HG and F_HG: a gfortran driver calling the routines of `organon/htgrowth.f` and `organon/whphg.f` matched a Python implementation of the documented closed forms and search for 60 random cases (tolerance 0.002 for the ages of HS_HG and B_HG, 0.02 for F_HG; PHTGRO within 0.02 feet).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON height growth (batch B3): open points

- The RAP branches of HTGRO1 (WHHLB_HG for red alder, GP of 1 year, F_HG with the site index -0.432 + 0.899 (SI_2 + 4.5)) were read, not run. Batch B6a tests whether RAP can be reached.
- The numeric check of batch B3: a gfortran driver calling HTGRO1, HTGRO2, LIMIT, HTFORTY, RAGEA, RAH40, RASITE and CON_RASI of `organon/htgrowth.f` and `organon/statsorg.f` matched a Python implementation of the documented equations for 4,700 comparisons (1,500 HTGRO1 trees with SWO, NWO, SMC and RAP groups; 600 HTGRO2 trees; 300 HTFORTY stands; 200 each of the red alder functions). The tolerance is a relative 2e-4 or an absolute 2e-4 feet, because the routines use single precision; the largest relative difference, 0.01, is for growth values below 0.1 foot. The HTGRO1 cases covered TCCH of 0 (tree at or above the tallest tree), the interval below the top (i = 41), F below -20, crown ratios of 0.17 or less, thinning and fertilization values above 0, and every branch of LIMIT.
- The Rmd sentences under "Mortality" and "Crown ratio change" that deferred to the variant overview documents were replaced in batch B10 with pointers to the new sections.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON crown growth and crown closure (batch B4): open points

- The shadow crown ratio is 0 for every tree at every call of EXECUTE in OC and OP (`oc/dgdriv.f:276`, `op/dgdriv.f:270`), so the cases A and B of CROWGRO (`crngrow.f:124-139`) and the shadow crown branches of LCW and HLCW are not reached; they are documented from the source and were checked by a driver, not by an FVS run.
- Numeric check of batch B4: a gfortran driver calling CROWGRO (with OLDGRO, GET_CCFL, HCB_*, MAXHCB_*, CRNCLO, CALC_CC, MCW_*, LCW_*, HLCW_* and CW_*) and OLDGRO matched a Python implementation of the documented equations for 30,336 comparisons: 400 random stands of 2 to 14 records for SWO, NWO and SMC (the crown ratio and the three shadow values of every record, the first-cycle value TDATAR(I, 6), and the 41 values of CCH) and 150 OLDGRO stands. The tolerance is 3e-4 on the crown ratios and a relative 2e-3 on CCH. The cases covered were A (1,153 records), B (127), C (1,909; 37 limited by MAXHCB and 65 already above it) and A limited by MAXHCB (2).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON mortality (batch B5): open points

- RAMORT is called when RAAGE is 55 or more, and EXECUTE limits RAAGE to 55 (`organon/execute2.f:318-320`), so the red alder mortality of equation 3.6.2.3.76 applies in every cycle in which the tallest red alder tree has a growth effective age of 55 years or more, or the age is 0 or less. The source gives no reference for the functions RAQMD(a) and RABA(a).
- PM_SWO has no argument SI_2, so SWO mortality uses SI_1 for all groups; NWO and SMC use SI_2 for western hemlock and western redcedar (`mortality.f:441`, `604`, `671`).
  - Resolved on 2026-12-18: documented in the mortality section (the Rmd says that SWO uses SI_1 for all groups).
- QUAD2, PM_RAP and the RAP values of the constants (A_3 of 3.88, RDCC of 0.5211, the power of 0.2, NO = PDEN) are described in the RAP section (batch B6).
  - Resolved on 2026-12-18: documented in the RAP section (batch B6).
- Numeric check of batch B5: a gfortran driver calling MORTAL_RUN (with OLDGRO, GET_BAL, PM_*, PM_FERT, QUAD1 and RAMORT), PM_SWO, PM_NWO, PM_SMC, PM_FERT and SUBMAX matched a Python implementation of the documented equations for 36,000 comparisons: 700 random stands of 4 to 40 records for SWO, NWO and SMC (the trees dying and the trees remaining of every record, and A1MAX, PA1MAX, NO, RD0 and RAAGE), 300 random trees for PM_* and PM_FERT, and 600 random stands for SUBMAX (1,200 comparisons). The tolerance is a relative 3e-4 on the trees per acre and 1e-4 on the intercepts, because the routines use single precision. The cases covered were IND = 1 (406) and IND = 0 (172), no additional mortality (221) and the search for KR1 (357), RAMORT with and without a search (40, 201 calls), and the branch of RAMORT with a logit of 1000 (66).
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON RAP routines (batch B6): open points

- RAP is not reached in OC or OP. VERSION is 1 in OC (`oc/grinit.f:345`) and is IMODTY after SITSET in OP (`op/sitset.f:58-70`), which sets any value other than 2 and 3 to 2. Runs with the .INP field OVER = 4 (FVSoc and FVSop of the current source): OC ran as SWO (the DEBUG line of DGDRIV shows VERSION = 1; IMODTY = 4 is printed by CRATET), and OP printed "MODEL TYPE NOT RECOGNIZED. BEING SET TO 2" and ran as NWO (VERSION = 2). The only other statement that assigns VERSION is VARGET, which restores the saved value. Probability that RAP growth or mortality runs in OC or OP: below 3 percent. In OC the value 4 of IMODTY reaches only the OSU volume subroutine VOLCAL (`organon/vols.f:216`; batch B7) and the model type test of ORGTAB (`vorganon/orgtab.f:46,73,97`).
- Numeric check of batch B6: a gfortran driver calling HCB_RAP, A_HCB_RAP, MCW_RAP, LCW_RAP, HLCW_RAP, CW_RAP, MAXHCB_RAP, DG_RAP, PM_RAP, QUAD2, WHHLB_HG, WHHLB_SI_UC_RUN, WHHLB_SI_UC_EDIT, HGRES_RAP, DGRES_RAP, HD_RAP, A_HD_RAP, HD40_RAP, DIB_RAP and DOB_RAP matched a Python implementation of the documented equations for 8,901 comparisons (400 random values of every routine; tolerance a relative 3e-4, 5e-3 for the growth of WHHLB_HG, which is a difference of two nearly equal heights). MORTAL_RUN with VERSION = 4 matched a Python port for 5,385 comparisons of 115 random stands with KR1 below 12 (3e-4), and SUBMAX with VERSION = 4 for 400 comparisons.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON OSU volume (batch B7): open points

- RA_CFV (a cubic volume from the red alder taper) and LOG_TABLE (a table of logs) are not called by any statement; the call of RA_CFV in RAP_HCFV is a comment (`voleqns.f:751`; facts orgq-nocall-*). The red alder cubic volume of RAP is a linear function of DBH^2 HT (`voleqns.f:750-754`).
- Numeric check of batch B7: a gfortran driver calling VOLCAL (with EDIT_VOL, CF, SCRIB_VOL, LOGVOL, RA_SCRIB, RA_MH, TAPER_RA and the other routines of `organon/orgvol.f` and `organon/voleqns.f`) matched a Python port of the documented equations for 5,000 comparisons (2,500 random trees of the model types 1 to 4, with random volume specifications; the cubic volume and the board foot volume; tolerance a relative 1.5e-3; the port reproduces the indexing of RAP_CCFV, and western redcedar of RAP was left out because it reads beyond the arrays). The simplified forms of the three segments of equation 3.6.2.3.88 were checked against the source form for 20,000 random values (relative 1e-9). The driver does not trap underflow, unlike the executables.
- Code observations of this list were moved to section 15, Potential code bugs.

### ORGANON keywords, output and stored state (batch B8): open points

- The routines that no statement calls are GET_ORGRUN_EDITION, GET_ORGEDIT_EDITION, GET_ORGVOL_EDITION, CROWN_CLOSURE, INGRO_FILL, LOG_TABLE and RA_CFV; the wood quality routines are in batch B9. The audit script (scratchpad `audit2.py`, which lists every SUBROUTINE, FUNCTION and ENTRY of `organon/`, `vorganon/`, `oc/` and `op/`, its source list membership, the number of references and the number of mentions in the Rmd) shows after B8 only the wood quality routines WQ_FILL, WQ_CALC, WQ_END, SPGROUP_WOOD, WHHLB_SI_UC_WOOD and TAPER_RA_WOOD with 0 mentions; the entries CRCONS, DGCONS, HTCONS, MORCON and REGCON of OC and OP show 0 references in the audit only because the audit did not search `ie/`; they are called by `ie/rcon.f` (lines 40-44), which the source lists of FVSoc and FVSop compile (`bin/FVSoc_sourceList.txt:89`, `bin/FVSop_sourceList.txt:71`).
- The keyword runs were made with FVSoc only (the stand was an .INP file; the keywords END, ORGINFO, ORGVOLS, OSUCFVOL, OSUBFVOL, ORGOFF and INPFILE, unknown keyword, missing file, missing END, ORGOFF outside the block). The OP branches (ORGINFO field 1 of 2 or 3, the NWO and SMC headings of ORGTAB, the OP calibration table) are from the source only; probability that FVSop behaves as read: about 95 percent.
- Code observations of this list were moved to section 15, Potential code bugs.

### Wood quality and pruning code (batch B9): open points

- The wood quality code is compiled into FVSoc and FVSop but nothing calls its entry routine WOODQUAL (no CALL in `organon`, `oc`, `op`, `vorganon`, `base` or `vbase`; the 118 facts `orgx-*` check this and the other statements of the section). Probability that no other directory of the repository calls it (for example an API or R interface file): about 97 percent; the search covered the directories listed and the whole-repository search for the name found only its own definition.
- No keyword, `.INP` field or other statement of OC or OP sets INDS(6) (pruned), INDS(10) (wood quality) or the pruning arrays (NPR, PRAGE, PRLH, PRDBH, PRHT, PRCR, PREXP), so neither feature can be used from FVS as the source stands. A pruned stand would change only two crown ratio columns of EXECUTE (`organon/execute2.f:287-291`, `368-372`); I found no pruning term in the diameter growth, height growth, crown or mortality equations of the source. Probability that no pruning effect exists in the ORGANON equations of this source: about 90 percent (a search for PRUNE and the pruning array names in `organon/`).
- Code observations of this list were moved to section 15, Potential code bugs.

## 8. Regeneration establishment (Chapter 10)

### Chapter 10 (Regeneration establishment in FVS variants) vs code
Done: full model variants named (IE, KT, EM, CI, plus AK with its own ESNUTR/ESTAB code in `ak/`), source directories named (`estb` full, `strp` partial), REGNBK value stated per variant (2.999 versus 1.000 in AK), NATURAL keyword implications added. Verified: LAUTAL, LINGRW, STOADJ and MINREP defaults for both models, THRES1 and THRES2, ESUCKR constants (0.001, tree value class 2, crown ratio 70), sprout entries in `vestb/essprt.f`, 2.95 inch maximum size, 20 year tally limit, species counts.
- [H] The 13-step ESTAB description of Ferguson and Carlson (1993) was replaced by sections written from the code of `estb/estab.f`, `ak/estab.f` and `strp/estab.f`; the steps map to the sections in section 10.15 (the rule of more than 10 trees per acre, the rule of 5 or 15 excess trees and PASSALL are in section 10.11).
- [L] The statement of the chapter introduction that the model applies to "11 conifer species in northern Idaho and western Montana", and the calibration history for EM and CI, cannot be checked in the code (about 50 percent that the calibration history is as written). The species counts were checked: KT has 11 species with equations for 10, IE has 23 with equations for 10, CI has 19 with equations for 10 and EM has 19 with equations for 8 (section 10.9.7).
  - Kept on 2026-12-18: the introduction keeps these statements as the 2018 document and its sources (Ferguson and Crookston; Ferguson and Carlson) state them; they cannot be checked in the code.
- [H] The 50-year AK regeneration period is only a header comment of `ak/esnutr.f`; the code limits the tallies to 20 years after the disturbance (section 10.5.1; R3). The chapter introduction still says that the period was adjusted from 20 to 50 years (older text, not changed; about 90 percent that the code is what runs).
  - Resolved on 2026-12-18: code as the truth, the introduction now says that only the header comment of `ak/esnutr.f` gives 50 years and that the code limits the tallies to 20 years after the disturbance (`ak/esnutr.f:10`, `203`, `257`).
- [H] NSPSPE is a parameter of the include file ESPARM.F77 that each variant has in its `common/` directory (for example 82 in NE and 3 in BM); section 10.4.3 lists the values for all variants.
  - Resolved on 2026-12-18: documented in section 10.4.3.

### Regeneration record allocation (section 10.11)

Regeneration record allocation (now section 10.11, equations {10.11.1.1} to {10.11.5.3}; moved from section 4.7 in batch R1 of the regeneration chapter):
- In the existing text of Step 12, "5 trees per stocked plot" is the default of PASMAX only; ingrowth uses 15 and PASSALL changes it.
  - Resolved on 2026-12-18: the old Step 12 text was replaced in batch R10; the Rmd no longer says "5 trees per stocked plot".
- The records are created for each plot copy, so a planting makes (number of plots) x DUP x m records per request (m from equation {10.11.5.3}); the existing text says one record per species per plot.
  - Resolved on 2026-12-18: the old text was replaced in batch R10; the record counts are in section 10.11.
- ESTOCK, ESTPP, ESNSPE, ESPADV, ESPSUB, ESPXCS, ESDLAY, ESADVH, ESSUBH, ESXCSH, ESGENT and the partial-model differences were not read when this item was written; they are documented in sections 10.7 to 10.14 (batches R5 to R9). ESB is the logit of the stocking of the inventory regeneration (`estab.f:302-326`); the coefficients -5.17397 and 0.85131 were not described in the text.
  - Resolved on 2026-12-18: documented in sections 10.7 to 10.14.
- Code observations of this list were moved to section 15, Potential code bugs.

### Code update ideas: number of tree records per plot created by PLANT and NATURAL

Status 2026-12-18: a design proposal for the code maintainers and the user, not a documentation item; not changed.

Code update ideas: control of the number of tree records per plot created by PLANT and NATURAL (not implemented; for discussion):
- Current behavior: for each request and each plot copy, the number of records is m = INT(PTREE/10 + 1) and each record has PROB = PTREE/m (`estb/estab.f:1374-1411`, `strp/estab.f:589-625`). The total is about (number of plots) x DUP x m, where DUP comes from MINREP (50 by default; MINPLOTS sets it, with a minimum of 20; `estb/esin.f:587-588`). The constant 10 and the minimum of 20 cannot be changed by the user.
- Field availability: PLANT and NATURAL use fields 1 to 7 (date, species, trees per acre, survival, age, height, shade code; `estb/esin.f:206-243`) and store six parameters with `OPNEW(KODE,IDT,IACTK,6,ARRAY(2))` (`esin.f:235`). The keyword reader accepts up to 12 fields on a 130-character record (`base/keyrdr.f:36,104`), so fields 8 to 12 are free.
- Option A, field 8 of PLANT and NATURAL = maximum trees per acre per record (default 10): m = INT(PTREE/field8 + 1). A default of 10 reproduces the current results. It is set per request, so species can differ. A larger value gives fewer records, but it cannot reduce the count below one record per plot copy.
- Option B, field 8 of PLANT and NATURAL = number of records per plot copy: m is set directly and PROB = PTREE/m. This is the most direct control, but a small m can give a large PROB per record, and there is no ceiling on that value. A and B would use the same field, so only one of them can be field 8 unless the other uses field 9.
- Mechanics common to A and B: raise the parameter count in OPNEW from 6 to 7; in ESTAB, test NP from OPGET so activity records with six parameters take the default (the `OPGET(...,6,...)` calls are at `estb/estab.f:416,976,1482`); the climate extension adds PLANT and NATURAL activities with six parameters (`clim/base/clauestb.f:232`) and would take the default.
- Files: `estb/esin.f` and `estb/estab.f` (AK, CI, EM, IE, KT); `strp/esin.f` and `strp/estab.f` (the partial model of OC, OP and 15 other variants); `metric/strp/estab.f` (BC and ON). The documentation was written from `estb/estab.f`; `strp/estab.f` has the same PTREE and IBRKUP lines, but the rest of it was not compared.
- Per-request fields (A or B) are preferred over a separate keyword for per-request control. Global controls (a lower MINPLOTS minimum, skipping plot replication when only planting is requested, or a cap on records per call that raises the trees per acre per record until the total fits) would follow the pattern of MINPLOTS and PASSALL and need a separate keyword or a changed minimum. This recommendation is about 70 percent likely to be the best fit; it was not tested.
- Risks: changing m changes PROB per record and therefore later growth and mortality, so results must be checked against the saved baselines in `tests/`; a default that reproduces the current output makes that check simple.

### Regeneration audit tracker

Plan: bring chapter 10 (Regeneration establishment in FVS variants) into agreement with the source, merge the body of section 4.7 into it (the introductory paragraph of 4.7 stays), and describe the full model, the AK version (in full) and the partial model. User decisions: no coefficient tables (the arrays of the variants are described by their structure), the AK model in full, all batches without pausing, no commit until the user says "commit and push". The audit script lists every SUBROUTINE, FUNCTION and ENTRY of `estb/`, `vestb/`, `strp/`, `vstrp/` and `ak/es*.f` and counts the mentions of each name in the main text of the Rmd. At the start: 92 entries, 38 distinct names; ESMSGS and ESPRIN are not mentioned, and 20 names are mentioned once or twice (ESADDT, ESDLAY, ESKEY, ESNOAU, ESOUT, ESPLT1, ESPLT2, ESADVH, ESETPR, ESPXCS, ESRNSD, ESTIME, ESXCSH, ESASID, NSPREC, ASSPTN, SPRTHT, ESPREP, ESFLTR). A mention is not a description; the target is a section for each routine.

Findings of R0 that change the plan: the source lists show that the 7 routines ESADVH, ESDLAY, ESPADV, ESPSUB, ESPXCS, ESSUBH and ESXCSH have their own copies in `ie/`, `em/` and `ci/` (CI also ESINIT), so the `estb` copies are the ones of KT; the partial variants have 13 variant copies of ESSUBH (OC takes `ca/essubh.f`, OP and PN take `wc/essubh.f`), LS has its own ESTAB which CS and NE also use, HI has its own ESSPRT and no file of `vstrp`, and BC and ON use `metric/strp/` copies of ESIN, ESTAB and ESUCKR. The old text of chapter 10 says that IE, KT, EM and CI "use the source code in the `estb` directory"; that holds for KT only, and for the other three except for the 7 routines (changed in the text, section "Variants and source files").

Environment note: the fact `vol-voleqdef-valid` fails in this container since the restart of the session because the directory `volume/NVEL` (a submodule of another repository) is empty; it was checked out earlier in the session and the fact passed then. (2026-12-18: the submodule is initialized again and the fact passes.) It is not related to the regeneration work, and the submodule was not fetched because it is outside the repository of this session.

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| R0 | Tracker; audit script; variants and source files (table from the source lists) | done | 10.1 |
| R1 | Overview, files, calls; merge of the body of 4.7 into chapter 10 | done | 10.2, 10.3, 10.11; skeleton 10.4 to 10.14 |
| R2 | Initialization and keywords (ESINIT, ESIN, ESBLKD) | done | 10.4 |
| R3 | Tallies and ESNUTR (three versions) | done | 10.5 |
| R4 | Stump and root sprouts | done | 10.6 |
| R5 | Site preparation and time since disturbance | done | 10.7 |
| R6 | Stocking, trees per plot, number of species | done | 10.8 |
| R7 | Species probabilities and heights, best trees | done | 10.9 |
| R8 | Planting, NATURAL, reports | done | 10.10, 10.12 |
| R9 | AK version in full and the partial model | done | 10.13, 10.14 |
| R10 | Reconciliation, Usage links of Table D-15, facts | done | 10.15; Table D-15; links in older text |

### Regeneration chapter: open points

#### R1 (routines, calls, merge of section 4.7)

- **What was moved from section 4.7.** The body of 4.7 was merged into chapter 10, and 4.7 keeps its introductory paragraph. The sequence in a cycle (10.3.2) and the table of routines (10.2) are new and checked against the source. The old paragraphs were placed in the section that they belong to and are still the old text: the ESTAB flow (10.3.3, checked against the order of the calls of ESTAB; rewritten in R6 to R8), the tallies (10.5, rewritten in R3) and the sprouts (10.6, rewritten in R4). The allocation of the records (10.11) was checked earlier and only renumbered. The old list of auxiliary subroutines was replaced by the table of routines and one sentence on the routines of the base.
- **The old text of chapter 10 on the source directories** said that IE, KT, EM and CI use the code of `estb` and the other variants the code of `strp`; the variant copies (section 10.1) were not mentioned. The sentence was corrected.
- **Facts.** The 66 facts `reg-r1-*` fix the calls from the base, the order of the calls of ESTAB and ESNUTR, the codes 430, 431 and 432, and the behavior of CLAUESTB.

#### R2 (initialization and keywords)

- **Table D-15 lists PASSALL, SPECMULT and STOCKADJ for AK, CI, EM, KT and NI only.** ESIN reads them in all variants (`strp/esin.f`); the effect in the partial model is the one of the previous points.
  - Not changed on 2026-12-18: the Variants column of Table D-15 is the guide's; see the Table D-15 item below.
- **Numeric checks.** None; the routines of this section were read.

#### R3 (tallies and ESNUTR)

- **Numeric checks.** None; ESNUTR needs the option processor. The equations {10.5.2.1}, {10.5.2.2} and {10.5.3.1} are the statements of the code.

#### R4 (stump and root sprouts)

- **The text of the old section 4.7 on the sprouts.** It said that a SPROUT with the multiplier 0 turns sprouting off; the code gives no records for the trees covered but keeps LSPRUT true (`esuckr.f:215`), and the full model then divides by zero in the report (first point). The text also said that the number of records and the height depend on the variant and the species; the chapter now gives the forms of the equations.
- **Numeric checks.** The real entries of `vestb/essprt.f` (ESASID, NSPREC, ESSPRT, ASSPTN, SPRTHT) were compiled and run against a Python port of the rules of the text for AK, CI, EM, IE, KT, NI and an unknown variant code: 3000 random cases, 0 mismatches, largest relative difference 5.1e-6. The real `vstrp/essprt.f` was compiled and swept over 21 variant codes, 108 species and 14 diameters (31,752 cases): the number of records is always one of the values or forms of equation {10.6.3.1}, the height is always one of the forms of equation {10.6.3.4}, and the factor is between 0 and 1 except in the 23 cases of the cubic form above 26.2 inches. For every variant the species with a rule are in ISPSPE; the species of ISPSPE without a rule are the aspen, and in CS (71), LS (51), NE (20 and 65) and SN (38 species) other species that get the default values. ESTUMP, ESUCKR and ESCPRS were read and not run.

#### R5 (site preparation and time since disturbance)

- **The Ferguson text on site preparation (to be dissolved in R10).** It says that the percentages "are determined from equations in the model" and that road site preparation "is not simulated". Both agree with the code, but the text gives neither the equations, nor the series, nor the way the preparations are assigned to the plot copies; the chapter now gives them, and also the fact that the code 4 can come from the inventory.
- **Numeric checks.** The real routines were compiled with gfortran (`-cpp -ffixed-form -ffixed-line-length-none -std=legacy -fallow-argument-mismatch -w`, the includes of KT and of `common/`) and run against Python ports of the equations, with the constants read from the source files. ESPREP and ESBLKD (XPREP): 3000 random cases of series, slope, aspect, basal area and elevation; 0 mismatches, largest relative difference 8.8e-6. ESTIME: 2000 random cases with 0 to 4 budworm periods, up to 20 years after the event; 0 mismatches, largest absolute difference 5.2e-7; the weights SQRVEC are the differences of the square roots to 5 digits (largest difference 4.9e-6). ESDLAY: the copies of KT (`estb`), IE, EM, CI and AK with 3000, 2223, 1485, 1746 and 3000 random cases (the species with zero constants were left out); 0 mismatches, largest absolute difference 2.8e-5. ESTAB lines 381-400 (the assignment) were compiled as they are: 600 random cases of 1 to 60 plots and 1 to 12 replications, 0 mismatches with the port, and the number of copies of each class differs from DUPNPT x q by at most 1.35. ESPLT2 was compiled with a stub of DBCHK. The ESETPR activity handling (OPGET2, OPDON2) and the call of ESTAB were not run; they need the option processor.

#### R6 (stocking, trees per plot, number of species)

- **The partial model has no stocking code** (`strp/estab.f:370-374`), as the old text on the full model implies. The text of the old section "Concepts used" and the step list say that the stocking adjustment applies "whenever the year of inventory is within the years the regeneration model is making predictions", which agrees with the code (INADV, 20 years; `estab.f:167-170`, `319`).
- **The text of the old section 4.7.1.3, "Natural regeneration", gave PNN as the stocking of the previous tally.** For the first tally with the calibration PNN is ESA of the inventory and for the first tally without it is 0 (`estab.f:284`, `545`, `953`); the where-lines of equations {10.11.3.1} and {10.11.3.2} were changed, and also the sentence on MATCH, which now says that the last year of the cycle is more than 20 years after the inventory year (`estab.f:236-237`).
- **Numeric checks.** The real routines were compiled as for R5. ESTOCK: 4000 random cases over the 16 habitat groups, the 4 preparations, 20 forests, slope, aspect, time, elevation, basal area and budworm variables; 0 mismatches with a Python port that reads SHAB, SPRE, FORDF, FORGF and SSER from the source, largest relative difference 8.4e-6. ESTPP: 4000 cases, 0 mismatches, 8.9e-6. ESNSPE with the selection of NUMSPE (lines 694-718 of ESTAB compiled as they are, with a stub of ESRANN): 3000 cases, 0 mismatches of NUMSPE, largest difference of the probabilities 3.6e-7. The lines of ESTAB for ESA and ESB (1000 cases), the correction with STOADJ and PNN (3000 cases), the limits of ITPP and NEWTPP (3000 cases) and the choice of the species IBEST (lines 724-763, 3000 cases) were compiled as they are: 0 mismatches with the ports. ESTAB as a whole, the calls through ESNUTR and the keyword processing were not run.

#### R7 (species probabilities, heights, best trees)

- **The text of the Ferguson sections on the species and heights (to be dissolved in R10)** gives the steps of "Estimating the species of the best trees" and "the heights" at the level of the paper; the chapter now gives the equations of the code.
- **Numeric checks.** The real estb routines were compiled as for R5. ESPADV, ESPSUB and ESPXCS: the table of terms of the text was made from the source statements and tested against the compiled routines by changing each covariate of 60 random base points (slope, aspect, time, basal area, elevation, REGT, BWB4, BWAF, SQREGT, SQBWAF, habitat group, preparation, the overstory of each species, the 19 forest indexes, the physiographic positions): the 30 species equations show the dependences of the table, and the only change that the table does not list is the dispatch for the preparation of the western larch (the probability is 0 for IPREP 3). ESADVH and ESSUBH: the same test for the 22 equations (60 times 150 base points) gave 0 mismatches; the standard deviations sigma were recovered from the compiled routines with a largest difference of 3.2e-7, and BNORML read at the index of the text. ESXCSH: 4000 random cases against a Python port with BB, CC and SHIFT read from the source, 0 mismatches, largest relative difference 3.7e-6. The IE, EM and CI copies were compiled and compared with the `estb` routines on 1500 random inputs for ESPADV, ESPSUB and ESPXCS (species 1 to 10) and 300 inputs for each species of ESADVH, ESSUBH and ESXCSH (species 1 to 11): IE and CI are the same as `estb` for the species 1 to 10 in all, IE also for 11 of the heights; EM is the same for the species 1, 2, 3 and 7 to 10 only. ESGENT was not run (it needs REGENT of a variant and the tree list); ESFLTR was read only.

#### R8 (planting, NATURAL, reports)

- **The PLANT and NATURAL requests are processed in the same way.** The only difference in ESTAB is IASEP 3 or 4, which only the debug output uses (`estab.f:1046-1047`, `1164`, `1169`). The differences of the two keywords are in ESIN (section 10.4, R2).
- **The Year column of FVS_Regen_Tally is KDT + 1.** DBSTALLY adds 1 to the year (`dbsqlite/dbstally.f:130`), while the report says "IN THE FALL OF" KDT (`estab.f:1560-1562`). Appendix C says "Year of the tally" (R10 changes nothing there; to be compared). TallyNumber is NTALLY, so it can be above 2 (Appendix C says 1 or 2).
  - Resolved on 2026-12-18: the Year descriptions of Appendix C now give the last year of the cycle plus 1 for FVS_Regen_Tally and FVS_Regen_Sprouts and the last year of the cycle for FVS_Regen_Ingrow.
- **The text of the old sections on PLANT and NATURAL (to be dissolved in R10)** was not changed here.
  - Resolved on 2026-12-18: the old sections were dissolved in batch R10 (see the item on the Ferguson sections).
- **Numeric checks.** The slice `estab.f:1055-1064` (GENTIM, HTIMLT, AGEPL) was compiled and run for 30 combinations of FINT and DELAY, 0 mismatches with the equation. The slice `estab.f:1026-1038` and 1040 (height of the trees of a request) was compiled with the real BACHLO and a generator in place of ESRANN: 3000 cases; the height is within the stated limits for TREEHT of 0.1 or more (2155 cases) and equals the rule for the others, 0 violations. ESADDT was read only (it needs the option processor and an external program); the report was read only.

#### R9 (AK version and partial model)

- **The constants of ESSUBH of the partial variants are not documented.** The files give a constant for each species with no source in the comments; the table in section 10.14.2 gives only the type of the rule and the range.
  - Resolved on 2026-12-18: constants are not listed, in line with the user's decision on coefficients.
- **Numeric checks.** The compiled ESTOCK, ESTPP and ESNSPE of AK were compared with Python ports whose constants are parsed from the source: 4,000 random cases, 0 mismatches above 2e-4, largest relative difference 7.7e-6. The slice of ESTAB that maps IFORTP to IFT and EXPAND was compiled and run for 600 cases, 0 mismatches. The partial ESTAB, ESSUBH and the metric copies were read, and the slices at `strp/estab.f:467-492` were not compiled.

#### R10 (reconciliation)

- **The audit script finds every routine named.** The rerun of the audit script lists the same 92 entries with 38 distinct names of `estb/`, `vestb/`, `strp/`, `vstrp/` and `ak/` and finds 0 names without a mention (at the start ESMSGS and ESPRIN had none and 20 names had one or two). A mention is not a description; each routine has its place in sections 10.2 to 10.14.
- **The old Ferguson sections were replaced by section 10.15.** "Concepts used in the full establishment model" and "Full establishment model structure" (the 13 steps) were dissolved; the first table of section 10.15 gives the place of each concept and the second the place of each step. The three differences between that text and the code are listed in the section: the 50-year regeneration period of AK, the 20-year ingrowth, and the species of the equations (R3, R7). Two statements of the old text have no counterpart in the code: "a minimum of 5 regeneration plots is recommended" (the code has a minimum of 20 with MINPLOTS, default 50: `estb/esin.f:580-591`) and "EM does not recognize the species 4, 5 and 6, whose probabilities are 0" (the code of EM has an own advance equation for the species 5: section 10.9.7). About 85 percent that the chapter, which compared the compiled routines of EM, is right.
- **Links of the older text.** The mentions of ESEZCR in the text on the stand and tree input and on the PROCESS and NOTREES keywords, of ESTUMP in the base text and in the FFE and Fire-and-fuels passages, and of the regeneration activities in the Economics chapter now link to sections of chapter 10. The Usage column of Table D-15 has links for all 28 rows, with the section of ESIN for each keyword and the section where the keyword acts; the links to the anchors of the old sections (`#planting`, `#ingrowth`, `#best-trees`, `#stump-and-root-sprouting`, `#planting-and-natural-regeneration`, `#regeneration-period-and-tally-sequence`) were replaced, and so was the link of NOAUTOES in the Program Control table of Appendix D.
- **Appendix C, the year of the regeneration tables.** The column description says "Year of the tally"; DBSTALLY and DBSSPRT write the year plus 1 (`dbsqlite/dbstally.f:130`, `255`; `dbsqlite/dbssprt.f:98`), DBSINGROW writes the year that ESTAB passes, KDT (`dbsqlite/dbsingrow.f:88`; `estb/estab.f:1628`), so FVS_Regen_Ingrow has the last year of the cycle and the two other tables the first year of the next one. The report says "in the fall of" the last year of the cycle (section 10.12.2). About 70 percent that the year of the table is the first year of the next cycle on purpose. The description was not changed.
  - Resolved on 2026-12-18: code as the truth, the Year descriptions now say what the code writes (last year of the cycle plus 1 for FVS_Regen_Tally and FVS_Regen_Sprouts, the last year of the cycle for FVS_Regen_Ingrow); whether the plus 1 is intended was not found (about 70 percent that it is).
- **Appendix C, TallyNumber.** The description says "1 or 2". The value is NTALLY, which ESNUTR increases by 1 for each cycle of a sequence while the end of the cycle is within 19 years of IDSDAT (`estb/esnutr.f:298-306`), so cycles shorter than 10 years give tally numbers above 2 (read, not run). About 85 percent that the description assumes cycles of 10 years or more.
  - Resolved on 2026-12-18: the TallyNumber description now gives NTALLY and says that cycles shorter than 10 years can give numbers above 2.
- **Appendix C, ProbStock.** The note says that the value is only present for the variants with the full model. That agrees with the code: the partial ESTAB gives DBSTALLY the value 1.1, which DBSTALLY takes as no probability of stocking and creates the table with 14 columns (`strp/estab.f:773`, `dbsqlite/dbstally.f:41`; section 10.12.4). In the full model the value is 0 when STOCKADJ is 0 (`estb/estab.f:1559`).
  - No change needed: the note agrees with the code.
- **Appendix C, which variants write which table.** FVS_Regen_SitePrep is written by the full variants and by BC and ON; the 18 other partial variants never call DBSSITEPREP. FVS_Regen_HabType and FVS_Regen_Ingrow are written by the full variants only (`estb/estab.f:1545-1547`, `1628`; `ak/estab.f:2373-2452`; facts `reg-r10-n-*`). The descriptions of Appendix C do not say so.
  - Not changed on 2026-12-18: the table descriptions of Appendix C do not list variants; which variants write which table is in section 10.12.
- **Appendix C, TpaSmall and PctOfTotalSmall.** The descriptions say less than 1 inch in AK and less than 3 inches in the other variants; the limit is REGNBK, which is 0.499 in CR, 1.000 in AK and 2.999 in the other variants (`cr/blkdat.f:242`, `ak/blkdat.f:194`).
  - Resolved on 2026-12-18: the descriptions of TpaSmall and PctOfTotalSmall now give REGNBK (0.499 inch in CR, 1.000 in AK, 2.999 in the other variants).
- **Table D-15, the Variants column.** BUDWORM, EZCRUISE, HABGROUP and PASSALL list AK, CI, EM, KT and NI; the ESIN of the partial model reads the four keywords as well (section 10.4.2), and the code has no variant NI (IE is the NI variant with 23 species). About 80 percent that the column lists the variants where the keyword has an effect. The column was not changed.
  - Not changed on 2026-12-18 (low): the column is the guide's, and its meaning (the variants where the keyword has an effect) was not confirmed.
- **Table D-15, MINPLOTS.** The guide text says "minimum number of regeneration plots to process"; the code sets a floor of 20 (`estb/esin.f:587-588`), so a value below 20 gives 20.
  - Resolved on 2026-12-18: Table D-15 now says that a value below 20 gives 20 (`estb/esin.f:587-588`).
- **Facts.** The facts `reg-r10-*` fix the REGNBK values, the floor of MINPLOTS, the 20-year message of ESNUTR in `estb` and `ak`, the header comment of `ak/esnutr.f`, the year of DBSTALLY and the calls of the DBS routines in ESTAB of the three models. The chapter has 1,359 facts `reg-*` after this batch.
- **Stale statuses.** The rows of the tracker of ORGANON (B0 to B10) and of the FFE (F0 to F10) said "done, uncommitted" although both were committed (`a468a14` and `fb85cb8`); they say "done" now.
- Code observations of this list were moved to section 15, Potential code bugs.

## 9. Database extension (Chapter 11 and Appendix C)

### Chapter 11 (Database Input and Output Extension)
Done: column mapping table, FVS_Summary/FVS_Summary2/FVS_TreeList column lists, table list additions (FVS_InvReference, FVS_FIAVBC_*, FVS_Error, FVS_PotFire_Cond), directory structure, output keywords, workflow, FVS_Cases columns, practical examples (MGMTID instead of GROUPS, EndSQL, Variant). Verified against the Crookston and others database extension user's guide (rev. June 2026): FVS_Cases, tree input columns, STANDSQL/TREESQL substitution rules, keyword field meanings (database-only redirect, species code format, COMPUTDB options, ECONRPTS), FVS_PlotInit, metric table naming.
Open (the Rmd follows the repository code; the PDF documents a newer release, 2025.4 and later):
Status 2026-12-18: the Rmd follows the code (code as the truth); the differences of the guide below are kept as information for the guide authors and the code maintainers.
- [H] Summary tables: the PDF says the summary tables were standardized at release 2025.4 (30 Sep 2025): no FVS_Summary_East / FVS_Summary2_East; FVS_Summary gains TPrdTpa, TPrdTCuFt, TPrdMCuFt, TPrdSCuFt, TPrdBdFt (36 columns versus 31 in the code) and its numeric columns are Real (the code uses integers); FVS_Summary2 gains ZeideSDI, ReinekeSDI, SDIMax, RDSDI, GMD. The last change to `vdbsqlite/dbssumry.f` in this repository is 28 Aug 2025 and no fetched branch contains these changes.
- [H] Table name: the PDF documents FVS_Regen_Ingrowth; the code creates FVS_Regen_Ingrow.
- [H] Column name differences, PDF versus code: TreeValue / TreeVal (tree lists); MortPA / MortTPA (FVS_FIAVBC_TreeList, _CutList, _ATRTList); FIA_AbvGrdCrb / FIA_AbvGrdCarb (FVS_Stats_Species).
- [H] Column set differences: code FVS_TreeList has TreeAge (not in PDF); code FVS_CutList and FVS_ATRTList have 29 columns while the PDF lists the 34 tree list columns (TCuFt through Ht2TDBF); PDF FVS_InvReference adds LocationCode and SDIType; PDF FVS_RD_Det has RD_Type and Species where the code has SpeciesFVS, SpeciesPLANTS, SpeciesFIA; PDF FVS_RD_Sum adds RD_Type; PDF FVS_Regen_Tally adds ProbStock; PDF FVS_DM_Sz_Sum adds GT19in; code FVS_Consumption has four extra Consumption_* columns.
- [M] Data types: the PDF lists Real for many columns the code creates as integers (for example FVS_StrClass strata columns, FVS_PotFire fuel model columns, FVS_BurnReport slope and fuel model columns, FVS_CalibStats SpeciesFVSnum is Text in the PDF and integer in the code).
- [M] Tables in the code and not in the PDF: FVS_PotFire_Cond, FVS_DM_TreeList.
- [M] DSNIN/DSNOUT defaults: the PDF text says FVSIn.mdb and FVSOut.xls (apparently left over from the ODBC version); its examples and the code use FVS_Data.db and FVSOut.db.
  - No change needed: the Rmd gives the defaults of the code, FVS_Data.db and FVSOut.db.
- [M] PDF section 2.8 describes tables generated by the user interface (StdStk, Cmp* tables); they are not in the Rmd.
  - Not added (2026-12-18): the tables of the user interface are not created by the FVS code.
- [L] The Common SQL Errors and Performance sections and the GIS and climate examples are generic or illustrative and were not verified. THINBTA field values in the Treatment Optimization example were not checked.
- Full table-by-table comparison: scratchpad file `crookston_vs_code.md` (session-only; regenerate from the PDF if needed).

### Chapter 11 Complete List of FVS Database Output Tables (rebuilt as one row per table)
Rebuilt as a `tribble()` with 45 rows, one per table created by a `CREATE TABLE` statement in `dbsqlite/` and `vdbsqlite/`. Control variables come from the first test in each writing routine; keywords come from the `dbsin.f` option blocks (and `fire/base/fmin.f` for CANFPROF).
- `FVS_DM_TreeList` was removed from the list: it appears only in the table comment of `dbsqlite/dbsinit.f` and in `metric/dbsqlite/dbsmis.f`; the production `dbsmis.f` creates only `FVS_DM_Spp_Sum`, `FVS_DM_Stnd_Sum` and `FVS_DM_Sz_Sum`. MISRPTS still sets `IDM5` and `IDM6`, which no production routine tests.
- The comment table in `dbsqlite/dbsinit.f` also lists `FVS_Summary_East` and `FVS_Summary2_East`, which no code creates. It omits `FVS_InvReference`, `FVS_Error` and the four FVS_FIAVBC tables.
- `DBSREFERENCE` calls `DBSCASE(1)`, which forces a case row, and `FVS` calls `DBSREFERENCE` for every stand. Read from the code, not run: a run without any database keyword may therefore still create a case row and `FVS_InvReference` in the output database (about 70 percent likely).
  - Resolved on 2026-12-18: confirmed by a run: tested with FVSie built from this repository and the rFVS test stand (`rFVS/tests/iet01.key`), with no database keyword, wrote FVSOut.db with the tables FVS_Cases (one row per stand) and FVS_InvReference. The Rmd now says so (Chapter 11, Case Management).
- `FVS_Regen_Tally` is created with one of two column layouts in `dbstally.f` (14 or 15 columns, chosen by `PRBSTK > 1`), under the same table name.
- Existing text not changed: "metric table names end in `_Metric`" (Chapter 11, metric units) is not supported by the code, which contains no `_Metric` table names.
  - verification.md, section "11.4.2 Key Output Keywords", row 2, cites the table FVS_DM_TreeList_Metric (`metric/dbsqlite/dbsmis.f:779-781`). The files of `metric/dbsqlite/` contain table names that end in `_Metric` (for example FVS_DM_Spp_Sum_Metric, `metric/dbsqlite/dbsmis.f:116`); the imperial `dbsqlite/` and `vdbsqlite/` files were not searched for this note.
  - Resolved on 2026-12-18: the statement is right for the metric variants: BC and ON compile `metric/dbsqlite`, whose files create the `_Metric` tables (for example `metric/dbsqlite/dbsatrtls.f:130`); the text now names BC and ON.
- Audit of the other Chapter 11 tables (not changed): the column mapping table puts three parallel names in one cell in the rows `DAMAGE1, DAMAGE2, DAMAGE3` / `DMG1, DMG2, DMG3` and `SEVERITY1, SEVERITY2, SEVERITY3` / `SVR1, SVR2, SVR3`, and the alias pair `HABITAT, PV_CODE`; the `DECAYCD` description now holds two sentences. The FVS_Summary, FVS_Summary2 and FVS_TreeList column descriptions are bulleted lists that group several columns per bullet (for example `TCuFt`, `MCuFt`, `SCuFt`, `BdFt`).

### Appendix C (database output table reference) findings
Appendix C lists 45 tables with 872 columns; names and types come from the `CREATE TABLE` statements, and descriptions are the Crookston guide wording where the column name matches. 846 columns have a description.
Columns with no description because the guide has no column of that name (left blank in the appendix):
- `FVS_TreeList`: `TreeVal`, `TreeAge`
- `FVS_CutList`: `TreeVal`, `TreeAge`
- `FVS_ATRTList`: `TreeVal`, `TreeAge`
- `FVS_Stats_Species`: `FIA_AbvGrdCarb`
- `FVS_PotFire_Cond`: `CaseID`, `StandID`, `Fire_Condition`, `Wind_Speed`, `Temperature`, `One_Hr_Moisture`, `Ten_Hr_Moisture`, `Hundred_Hr_Moisture`, `Thousand_Hr_Moisture`, `Duff_Moisture`, `Live_Woody_Moisture`, `Live_Herb_Moisture`
- `FVS_Carbon`: `Carbon_Released_From_Fire`
- `FVS_RD_Det`: `SpeciesFVS`, `SpeciesPLANTS`, `SpeciesFIA`
- `FVS_FIAVBC_TreeList`: `MortTPA`
- `FVS_FIAVBC_CutList`: `MortTPA`
- `FVS_FIAVBC_ATRTList`: `MortTPA`
- Probable near matches that were not used because the names differ: `TreeVal` (code) and `TreeValue` (guide); `MortTPA` (code) and `MortPA` (guide); `FIA_AbvGrdCarb` (code) and `FIA_AbvGrdCrb` (guide). `FVS_PotFire_Cond` is not in the guide.
  - Resolved on 2026-12-18: the 26 blank descriptions were filled: TreeVal, MortTPA, FIA_AbvGrdCarb and Carbon_Released_From_Fire with the guide wording of TreeValue, MortPA, FIA_AbvGrdCrb and Carbon_Released_From_Fire (the guide does have Carbon_Released_From_Fire, in its FVS_Carbon table); TreeAge, the FVS_PotFire_Cond columns and the species columns of FVS_RD_Det from the code.
Guide columns not created by the code (not added to the appendix):
- `FVS_Summary`: `TPrdTpa`, `TPrdTCuFt`, `TPrdMCuFt`, `TPrdSCuFt`, `TPrdBdFt`
- `FVS_Compute`: `Variable1`, `Variable2`
- `FVS_TreeList`: `TreeValue`
- `FVS_CutList`: `TreeValue`, `TCuFt`, `MCuFt`, `SCuFt`, `BdFt`, `Ht2TDCF`, `Ht2TDBF`
- `FVS_ATRTList`: `TreeValue`, `TCuFt`, `MCuFt`, `SCuFt`, `BdFt`, `Ht2TDCF`, `Ht2TDBF`
- `FVS_Stats_Species`: `FIA_AbvGrdCrb`
- `FVS_RD_Sum`: `RD_Type`
- `FVS_RD_Det`: `RD_Type`, `Species`
- `FVS_FIAVBC_TreeList`: `MortPA`
- `FVS_FIAVBC_CutList`: `MortPA`
- `FVS_FIAVBC_ATRTList`: `MortPA`
The guide documents release 2025.4; where its column lists differ from the repository code, the appendix follows the code.
Knitting Appendix C needs the `tibble` package (`tibble::tribble` is used); the setup chunk loads only `knitr` and `kableExtra`. Resolved on 2026-12-18: `tibble::tribble` needs the package to be installed, not loaded, so no change is needed. R is not installed in the environment used to write it, so the chunks were checked structurally (balanced brackets, three quoted strings per row, row counts equal to the code) but not run.

### Chapter 11 mechanisms (Case Management and Run-Time Behavior; column matching and data types)
Differences between the Database Extension user's guide (release 2025.4) and the code. The Rmd follows the code.
- Guide section 5.0 says a statement is not run when a substituted variable is not defined. In `DBSPRSSQL`, a scheduled statement with an undefined or unknown `%name%` has the token replaced by `NULL` and the statement still runs.
- Guide section 3.3 says a decimal value cannot be coded for an integer variable. `fsql3_colint` truncates a real value and reads the leading integer of a text value; it does not reject either.
- Guide section 5.0 says only user-defined Event Monitor variables are matched to result columns. `DBSEXECSQL` also creates a new Event Monitor variable (first 8 characters of the column name) for an unmatched column when the variable table has room.

Code concerns (not changed; confirmed with a scratch build of `DBSPRSSQL` unless noted).

Existing Chapter 11 text to review.
- The UUID Generation section says the routine guarantees uniqueness; `UUIDGEN` produces a version 4 UUID from pseudo-random numbers, which makes a repeat improbable but is not a guarantee.
  - verification.md, section "11.7.2 UUID Generation", row 1: P, same finding.
  - Resolved on 2026-12-18: the UUID bullet now says that a repeat is improbable but that uniqueness is not guaranteed.
- The keyword example near the end of the chapter still lists FVS_DM_TreeList.
  - verification.md, section "11.4.2 Key Output Keywords", row 2: P, same finding.
  - Resolved on 2026-12-18: the example now lists the three imperial tables and FVS_DM_TreeList_Metric for BC; ON compiles no `dbsmis.f` (`bin/FVSon_sourceList.txt`), so it writes no mistletoe table.
- The Input Workflow section lists `%FVSCase%` among the substitutions; see the `KODE` concern above.
  - Kept (2026-12-18): the substitution is in the code; the `KODE` concern is in section 15.
- Code observations of this list were moved to section 15, Potential code bugs.

### Figure 11-2 (Database processing during a run)
- Correction of an earlier entry: the claim that no call closes the databases at the end of a normal run was wrong. `DBSCLOSE` is called from `FILClose` (an entry in `FILOPN`), `DBSOPEN`, `DBSCHPUT` and `DBSPPGET`. `FILClose` is called by `fvsSetRtnCode` for any nonzero code (`INITRE` sets 2 when it reads `STOP`; `ERRGRO` and `RCDSET` also set codes) and by `fvsSetCmdLine` when the return code or restart code is nonzero. The databases are closed when the call to FVS after the last stand reads `STOP` (or the end of the keyword file, which also writes error FVS02 and sets the exit status through `ICCODE`).
- When a stand finishes, `fvsStopPoint(-1)` sets restart code 100 and FVS returns code 0, so the connections stay open. The `rFVS` function `fvsRun()` (FVSInterface repository, `rFVS/R/fvsRun.R`) breaks out of its loop when the restart code is nonzero, so it returns 0 after each stand and returns 2 only on the following call. The `fvsOL` custom run scripts break at restart code 100 ("end of current stand") and return 0. `fvsInteractRun()` loops until the return code is nonzero and so closes the databases. The explanation for open database handles after a completed `fvsRun()` rests on reading the code (about 90 percent); it was not run because R is not installed in the environment.
  - Resolved on 2026-12-18: confirmed by runs in section 6: `fvsRun()` returned 0 with restart code 100 at the end of each stand and 2 only on the following call (`rFVS/R/fvsRun.R`, test stand of rFVS).
- `DBSINIT` turns off every output switch at the start of each stand, so output keywords must be read for each stand (consistent with the documented per-stand keyword records).
- Code observations of this list were moved to section 15, Potential code bugs.

## 10. Fire and Fuels Extension (Chapter 12)

### FFE audit tracker

Plan: document the Fire and Fuels Extension (`fire/base/`, `fire/vbase/`, the variant directories `fire/<variant>/`, the Canadian and metric files in `canada/fire/` and `metric/fire/`, and the interfaces to `fire/fofem/` and `fire/cfim/`) in a chapter of `ModelStructure_FVS.Rmd` (chapter 12, after the Database chapter). The audit script lists every SUBROUTINE, FUNCTION and ENTRY of `fire/**/*.f`, `canada/fire/**/*.f` and `metric/fire/**/*.f` and counts the mentions of each name in the main text of the Rmd (the text before Appendix A and the chapters after Appendix D). At the start: 298 routines and entries, 274 of them not mentioned. No coefficient tables are written (user decision); the arrays of the variants are described by their structure. Each batch ends with the checks (`check_doc_names.py`, one Where block for each equation, unique tags, render of a scratchpad copy); nothing is committed until the user says "commit and push".

| Batch | Content | Status | Rmd section |
|---|---|---|---|
| F0 | Tracker; chapter skeleton after the Database chapter; Economics renumbered to 13 and Cover to 14 | done | |
| F1 | Overview, files and calls in the projection | done | 12.1 to 12.3 |
| F2 | Initialization and inputs (FMINIT, FMVINIT, FMIN structure) | done | 12.4 |
| F3 | Live fuels (crown biomass, crown profile, litterfall) | done | 12.5 |
| F4 | Dead fuels (coarse woody debris, decay, initial loads) | done | 12.6 |
| F5 | Snags | done | 12.7 |
| F6 | Fuel treatments and the harvest interface | done | 12.8 |
| F7 | Fire behavior | done | 12.9 |
| F8 | Fire effects | done | 12.10 |
| F9 | Carbon, reports and Event Monitor variables | done | 12.11 and 12.12 |
| F10 | Reconciliation, Usage links of Table D-16, facts | done | 12.6.1, 12.9.4, 12.12.1; Table D-16; links in older text |

### FFE chapter: open points

Points found while reading the source for the FFE chapter. Each was read, not run, unless stated. Probabilities are my estimates.

#### F2 (initialization and inputs)


#### F3 (live fuels)

- **Numeric checks.** FMCROWW (species 3, 11 and 13; 600 random trees), FMCROWE (the IE path, with BRATIO, HTDBH and FMSVL2 stubbed; 1500 random trees) and FMPOCR (300 random stands, including the Black Hills branch) were compiled from the source and compared with Python implementations of the equations in the text; no value differed beyond single-precision rounding. The other species of FMCROWW were read and not run.

#### F4 (dead fuels)

- **Numeric checks.** FMCWD (the decay, duff and hard to soft transfer; 60 random cases) and FMCADD (litterfall, breakage, crown lifting and the debris in waiting; 40 random cases) were compiled from the source and compared with Python implementations of the equations in the text; no value differed beyond single-precision rounding (largest relative difference 1.3E-4). FMFMOV, FMCBA and the keywords of FMIN were read, and not run.

#### F5 (snags)

- **Numeric checks.** FMSFALL of IE (400 random cases), FMSNGHT and FMSNGDK in their default forms (300 and 100 cases), CWD1 (300 cases, with FMSVL2 stubbed to a fixed volume) and FMSCRO (200 cases, with all four ICALL values) were compiled from the source and compared with Python implementations of the equations in the text; no value differed beyond single-precision rounding. FMSADD, FMSNAG, and the R6 routines FMR6FALL, FMR6SDCY and FMR6HTLS were read and not run.

#### F6 (treatments and the harvest interface)

- **Numeric checks.** None of the routines of this section were run (FMSALV, FMSCUT, FMTRET and FMUSRFM need the option processor); they were read. The decay of the debris that FMTRET moves is in FMCWD, which was run (section F4).

#### F7 (fire behavior)

- **Numeric checks.** The real routines were compiled with gfortran and run on random inputs against Python implementations of the equations of the section: FMFINT with FMGFMV (400 cases of 1 to 3 fuel models, 0 mismatches, largest relative difference 2e-4), FMCFIR including the torching and the crowning indices and the type of the fire (500 cases: 357 surface, 100 conditional, 29 active and 14 passive; 0 mismatches, largest relative difference 2e-4), FMDYN (1500 cases, 0 mismatches), FMCFMD2 (800 cases, 0 mismatches), FMPOFL_FMPTRH with a fixed random generator (400 cases, 0 mismatches, largest difference 9e-7). The search of the intensity of the crown fire in FMBURN was run as a Python copy of the code (20000 cases, all within 1 percent of the flame length). FMBURN, FMPOFL, FMMOIS, the variant routines FMCFMD (except through the comparisons above), FMCANC, FMCFIM and the C++ model were read and not run.

#### F8 (fire effects)

- **Numeric checks.** The real routines were compiled with gfortran and run on random inputs against Python implementations of the equations of the section: FMEFF with FMBRKT of sn (700 cases for the variants ie, em, kt, sn, cs, ls, ne, on and ws, ICALL 0 and 1, MKODE 0 and 1, 600 trees killed, with the weights of the crowns and the calls of FMSCRO; 0 mismatches, largest relative difference 1.2e-5) and FMCONS of `fire/ie` (600 cases of burns of unpiled and piled fuels, activity and natural fuels, smoke and mineral soil exposure; 0 mismatches, largest relative difference 3.3e-6). FMKILL, the versions of FMCONS of so and bc, FMSOILHEAT, FM_FOFEM and the files of FOFEM were read and not run.

#### F9 (carbon, reports and Event Monitor variables)

- **Numeric checks.** The real routines were compiled with gfortran and run on random inputs against Python implementations of the equations of the section: FMCBIO with the Jenkins path of FMCRBOUT and FMCHRVOUT (300 cases, 0 mismatches, largest relative difference 6.5e-6). The FFE (volume) path of FMCRBOUT, FMDOUT, FMFOUT, FMSOUT, FMSSUM and the entries of FMEVMON were read and not run.

#### F10 (reconciliation: routines that were not yet described, Usage links, older text)

- **Audit.** The list of the 298 subroutines, functions and entries of `fire/`, `canada/fire/` and `metric/fire/` was compared with the names in the main text. After F9, 16 had no mention: FMHIDE, BMSZCLS, SOSPDM, PCNETAVG, CIS9B, ECMOIST, FMLSFT, FMNEFT and the functions FINDMOD and FINDJSS of ca, nc, ws, ls and on. F10 describes them (sections 12.6.1, 12.9.4 and 12.12.1), and the audit now finds 0 routines without a mention. Mentions of one routine in a table only (31 names, among them the entries FMEV* and FMSHRUB) are not a description of the routine.
- **EXFIRE in the older text.** The sections on the program structure (the paragraph on the code segments that form an executable program), on the call of FMSSEE in CRATET, on the interface of CUTS and on the calls of FMPPPUT and FMPPGET say that the routines of the extension exist as subroutines if the extension is part of the program and as entry points of EXFIRE if it is not. All 25 source lists contain `fmin.f` of the extension and none contains `base/exfire.f` (`bin/FVS*_sourceList.txt`; facts `ffe-f10-fmin-all` and `ffe-f10-exfire-none`), so the second case is not built by the makefile of this repository (about 85 percent that the statements describe the design and an earlier build). The paragraphs were not changed; only links to the new sections were added.
  - Resolved on 2026-12-18: the paragraph on the code segments (Chapter 1) now says that every source list of this repository links the FFE; the conditional sentences of the later sections describe the design and were left as they are.
- **Links in the older text.** Links to chapter 12 were added at the first mention of FMINIT, FMIN, FMSSEE, FMSDIT, FMSALV, FMSCUT, FMTREM, FMPRUN, FMTRIP, FMMAIN, FMKILL, FMKEY, FMPPPUT and FMPPGET, FMSFALL and FMEFF in 12 sentences of the sections on initialization, CRATET, GRINCR, CUTS, TRIPLE, GRADD, the keyword table, the stop and restart interface and the Stand Visualization System. The Usage column of Table D-16 now has a link to the section 12.4.3 and to the sections that describe the keyword for each of the 57 rows; the links that were in the column (FMIN, END, MOREOUT, SALVAGE and CANFPROF) are kept.
- **Numeric checks.** The real routines were compiled with gfortran and run against Python implementations: PCNETAVG (401 values of the gross cover from 0 to 200, largest relative difference 1.7e-6), BMSZCLS and SOSPDM with the same stub of the random number generator in both languages (300 random stands, 0 mismatches, the weights equal to 15 digits, and the state of the generator is the same before and after each call), and FINDJSS and FINDMOD of ca, nc and ws (71 inputs, 0 mismatches, the three files give identical results). FMLSFT, FMNEFT, CIS9B, ECMOIST and FMHIDE were read and not run.
- Code observations of this list were moved to section 15, Potential code bugs. The note of 2026-12-18 under the FMHIDE item there records the documentation change for MOREOUT.

### FFE overwrites flagged (negative) crown ratios with 1 percent: problem and potential solutions

Status 2026-12-18: a code change for the user and the code maintainers to decide (the last item); no documentation change is needed for it. The problem itself is item "Flagged crown ratios" of section 15.

Decided by the user on 2026-12-19: document only, with no code change. The behavior is described in the Rmd, in the section on FMKILL (Reconciliation with the base model): the 1 percent from a negative crown ratio present at FMMAIN, the stop points 1 to 4 before FMMAIN, the stop points 5 and 6 after FMKILL, and the flags that are lost when the absolute values read at the stop points 5 and 6 are written back. The advice of the option "Document it" below (take the absolute value of `cratio` before writing it back) was not used, because the test under "Taking the absolute value of everything is not safe" shows that it removes live flags.

A user of FVS-NE reported that the dubbed crown ratios are 25 to 55 percent with FFE off and 1 percent with FFE on. The statements below were read from the source and tested in a scratch build of FVSne (a copy outside the repository, driven through the API from Python). Nothing in the repository was changed.

#### The problem

- **The flag.** A negative `ICR` means "the crown ratio change was computed elsewhere". CROWN changes the sign back and skips its own calculation for the tree (`ne/crown.f:171-172`, and the same statements in the other variants). Statements that set the flag: `fire/base/fmkill.f:94`, `base/htgstp.f:189`, `dftm/tmcoup.f:806`, `wsbwe/bwepdm.f:501`. The API setter for `cratio` stores any integer, including a negative one (`base/apisubs.f:171-173`).
- **The overwrite.** FMMAIN copies `ICR` into `FMICR` without taking the absolute value (`fire/base/fmmain.f:111`). FMKILL then raises any `FMICR` below 1 to 1 and, when that is below `IABS(ICR)`, stores `ICR = -FMICR` (`fire/base/fmkill.f:92-95`). A flagged tree with `ICR = -30` therefore gets `ICR = -1`, and CROWN changes it to +1.
- **When a flagged value is present at FMMAIN.** (a) The API user writes negative values, or writes back a vector that was read at stop point 5 or 6, where `cratio` returns the flags (`base/gradd.f:170`, `210`; CROWN clears them at `base/gradd.f:250`); a sentinel such as -1 or -9 does the same. (b) A pest extension sets the flag earlier in GRADD, before FMMAIN (`base/gradd.f:62-118`); these extensions are not in the source lists of this repository, so this route was not tested. The flags that FMKILL and HTGSTP set inside a cycle are cleared by CROWN at the end of the same GRADD, so a normal run has none at the next FMMAIN.
- **What does not cause it.** FFE on without a fire gave the same dubbed crown ratios as FFE off, for flat file input and for database input, over 4 cycles. A simulated fire legitimately lowers the crown ratio of scorched trees to 1 percent through the same FMKILL statements (`fire/vbase/fmeff.f:513`); that is the designed behavior and is separate from this problem.

#### Test results (27 trees, 4 cycles, FFE off compared with FFE on)

| Crown ratios written at stop point 1 | FFE off, cycle 1 | FFE on, cycle 1 |
|---|---|---|
| none | 30 to 46 | same as FFE off |
| 45, 5, 0 or 150 | same for both | same as FFE off |
| -30 | 30 for all trees | 1 for all 27 trees, 10 to 35 in cycles 2 and 3 |

After a simulated fire, `cratio` read at stop points 5 and 6 returned -1 and -28 for the trees whose crowns FFE had changed. With the change to `fmmain.f:111` below, -30 gave the same result with FFE on and off, and the simulated fire gave identical results (0 differences in 110 records).

#### Potential solutions

The change of the copy is the one that removes the 1 percent. The other readers matter while the flag is set: they read the raw `ICR` and receive a negative number. Do not take the absolute value of `ICR` itself: that removes the flag, CROWN then recomputes the crown ratio, and the result differs from an FFE-off run.

| Site | Current statement | Proposed statement | Tested |
|---|---|---|---|
| `fire/base/fmmain.f:111` | `FMICR(I)  = ICR(I)` | `FMICR(I)  = IABS(ICR(I))` | Yes |
| `fire/base/fmsdit.f:83` (same copy at the start of the cycle; FMMAIN overwrites it) | `FMICR(I)  = ICR(I)` | `FMICR(I)  = IABS(ICR(I))` | No |
| `vbase/svstart.f:77` (temporary copy for the initial SVS display) | `FMICR(I)  = ICR(I)` | `FMICR(I)  = IABS(ICR(I))` | No |
| `fire/vbase/fmpofl.f:501` (canopy base height of the potential fire) | `CBH=HT(1:MXI)*(1.-(ICR(1:MXI)*.01))` | `CBH=HT(1:MXI)*(1.-(ABS(ICR(1:MXI))*.01))` | Yes |
| `fire/base/fmsdit.f:104` (crown lift at the start of the cycle) | `NEWBOT = HT(I) - (HT(I) * FLOAT(ICR(I)) / 100.0)` | `NEWBOT = HT(I) - (HT(I) * FLOAT(IABS(ICR(I))) / 100.0)` | No |
| `fire/*/fmcrow.f`, 22 files (crown weights, called from FMSDIT) | `IC  = ICR(I)` | `IC  = IABS(ICR(I))` | No |
| `fire/base/fmscut.f:98`, `107`, `139`, `167` (crown fuel of cut trees; CUTS runs after stop point 1) | `ICR(I)` as an argument of CWD3 and FMSVL2 | `IABS(ICR(I))` | No |
| `fire/base/fmdout.f:244`, `fire/base/fmcrbout.f:125` | `CRWNRTO=ICR(I)` | `CRWNRTO=IABS(ICR(I))` | No |
| `fire/ci/fmcfmd.f:216`, `fire/vut/fmcfmd.f:480`, `580` | `ICR(I)` in a sum or as an argument of FMSVL2 | `IABS(ICR(I))` | No |

With only the change at `fmmain.f:111`, the potential fire report of the first cycle still differed between +30 and -30 (probability of torching 0.45 and 0.21 against 0.16 and 0.00 for the same crown ratio). After the change at `fmpofl.f:501` the rows were identical. The 22 `fmcrow.f` files are the variants ak, bm, ca, ci, cr, cs, ec, em, ie, kt, ls, nc, ne, oc, op, pn, sn, so, tt, ut, wc and ws.

Alternatives and additions:

- **Skip flagged trees in FMKILL.** Test the sign of `ICR` before the comparison, for example `IF (ICR(I) .LT. 0) CYCLE`, so FFE never rewrites a flagged tree. This is a larger change in behavior than the copy, because a flagged tree that a fire scorches would keep its flagged crown ratio.
- **Clean the API values.** See the section on stop points and the API below: taking the absolute value of every `cratio` value at the API removes live flags and is not recommended.
- **Document it.** Tell the API users to take the absolute value of `cratio` before they write it back. This needs no code change and protects nobody who does not read it.

#### Stop points, the API and the flag

- **Order in a cycle.** GRINCR runs FMSDIT (`base/grincr.f:227`), then stop point 1 (252), then CUTS (292) and the stop points 2, 3 and 4. GRADD runs FMMAIN (`base/gradd.f:118`), FMKILL(1) (122), FMKILL(2) (135) and HTGSTP (158), then stop point 5 (170), UPDATE (180), stop point 6 (210) and, last, CROWN (250). The values of cycle 1 are dubbed in CRATET during initialization.
- **What this means for the flag.** At stop point 1 the flags of the previous cycle have been used and cleared by CROWN, so a negative value written there is stale or invented. At stop points 5 and 6 CROWN has not yet run for the cycle, so the flags that FMKILL and HTGSTP set are live, and `cratio` returns them (-1 and -28 in the test). A negative value written at stop point 1 keeps CROWN from changing the tree for one cycle with FFE off, and gives 1 percent with FFE on.
- **Taking the absolute value of everything is not safe.** I read `cratio` at stop point 5 after a simulated fire, wrote back the absolute value of every tree, and ran on (unpatched FFE, 110 tree records over 3 cycles). 26 records differed from the run that was not touched. The trees that FFE had scorched to 1 percent came out at 33 to 47 (tree 2: 1 against 46), because the flag was gone and CROWN recomputed them. The mean crown ratio of cycle 1 went from 30.9 to 39.9, the minimum from 1 to 17, and the mean of cycle 2 from 36.1 to 38.3. The effect of the fire on the crown ratio was lost.
- **Where a negative value written through the API causes the 1 percent.** The value has to be present when FMMAIN and FMKILL(1) run (`base/gradd.f:118`, `122`). Tested on NE with the unpatched FFE, writing -30 for every tree (27 trees, 3 cycles), FFE on compared with FFE off:

| Stop point of the write | Result with FFE on | Tested |
|---|---|---|
| 1 | 1 percent for all trees in cycle 1, 10 to 35 in cycles 2 and 3 | Yes |
| 2, 3, 4 | Expected to be the same as stop point 1, because they also come before FMMAIN | No |
| 5 and 6 | Same as FFE off: 30 for all trees in cycle 1, no 1 percent trees, and the same values in cycles 2 and 3 | Yes |

  At stop points 5 and 6 FMMAIN and FMKILL(1) have already run in the cycle, and CROWN (`base/gradd.f`, after the DENSE call that follows stop point 6) changes the sign back without a recalculation. The next cycle's FMSDIT and FMMAIN see positive values. The only effect of the negative value is that CROWN does not change the crown ratio of the tree in that cycle, which is the same with FFE off. The call order is in the base code, so I expect the other variants to behave the same (about 90 percent); only NE was tested.
- **Positive values.** Writing +45, +5, 0 or +150 at stop point 1 gave the same result with FFE on and off. A value of 0 is dubbed again by CROWN, and a value above 99 is limited to 95. The absolute value of a vector that was read at stop point 5 or 6 is also safe at stop point 1, because the flags have been used by then: the value that CROWN stored for a scorched tree (+1) is the absolute value of what was read (-1). Writing positive values at stop point 5 or 6 removes the live flags (see the test above).
- **Options for the API.**
  1. The setter ignores a negative input and leaves the stored value, with a return code. A client that writes back the vector it read keeps the live flags, and a stale negative value cannot be stored. A tree for which the client writes a positive value loses its flag, which is the expected result of an intentional change.
  2. The setter keeps the stored sign: when the stored `ICR` is negative and the new value is positive, it stores the negative of the new value. The live flag stays and the new magnitude is used. The statement is `icr(i) = sign(int(abs(attr(i)),4), icr(i))` and needs a rule for a stored value of 0.
  3. The getter returns the absolute value, so clients never see a flag. This is safe only together with option 2: otherwise a write back of the positive vector removes the flags, as in the test above.
  4. Rules for the client, with no code change: write only the trees that were changed (not the whole vector), write at stop point 1 or before CRATET, and never write a negative value.
- **The FFE change is still needed.** The API options cover the builds of this repository, which have no pest extension. The extensions that set the flag before FMMAIN (`wsbwe/bwepdm.f:501`, `dftm/tmcoup.f:806`) are outside the API, so the change at `fmmain.f:111` stays as the protection for those builds.

#### Effects to check before a change

- A positive `ICR` is unchanged by the absolute value, so runs without a flagged tree at FMMAIN should give identical output. The regression tests of the variants that have FFE were not run.
- The types and sizes of the arrays saved by stop and restart do not change.
- In the builds that have the budworm or tussock moth extensions with FFE, flagged trees would stop getting 1 percent. That is a deliberate change of results and needs a check against the baselines of those builds.

#### Open points

- Whether the reporter wrote negative values at stop point 1 (a sentinel or a vector read at stop point 5 or 6) is not known; I put it at about 50 percent. A keyword file and the API script of the reporter would settle it.
- Routines of the base model that read `ICR` between the place where a flag is set and the CROWN call at `base/gradd.f:250` were not reviewed.
- The readers in the table that were not tested were read, not run; I expect them to behave like `fmpofl.f` (about 80 percent).
- Which of the API options to use (and whether the API or the FFE routines should own the rule) is not decided.

## 11. Economics Extension (Chapter 13)

### Economics Extension chapter: open points

These come from writing the chapter "Economics Extension" of `ModelStructure_FVS.Rmd` from the source of `econ/`, `common/ECNCOM.F77` and the calls in `base/` and `vbase/`. The statements were read from the source. The functions computePV, computePNV, calcAppreAmt, calcAppreSev and computeIRR of `econ/eccalc.f` were compiled from the source in a driver and compared with the equations of the chapter on 400 random inputs each; none differed by more than 0.05 percent. The extension itself was not run, so the points below about what the code does to a run are read from the statements.

- **ECEND and ECLBL in the older text (corrected).** The section "Producing final FVS reports" said that ECEND and ECLBL are subroutines of the economics extension. They are entries of ECVOLS in `base/ecvols.f` (`base/ecvols.f:149`, `158`), called only when LECON is true, which the keyword CHEAPO sets (`vbase/disply.f:398-416`, `vbase/initre.f:2731-2733`); `econ/` has no routine with these names. The two paragraphs now say so. The statement about ECNPUT and ECNGET in the stop and restart chapter is correct (they are in `pg/ecnput.f` and `pg/ecnget.f`).
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19. The Rmd now describes the tested consequences of the HRVVRCST and PCTVRCST arrays and of the time of the annual items.

## 12. Cover Extension (Chapter 14)

### Cover Extension chapter: open points

These come from writing the chapter "Cover Extension" of `ModelStructure_FVS.Rmd` from GTR INT-190 (Moeur 1985) and the source of `covr/` and `vcovr/`. The statements were read from the source; where a bullet says tested, a driver called the real subroutines (IE arrays). The bullets from "Resetting the time since disturbance" on are from the shrub sections.

- **Crown width.** The GTR predicts the crown width with the equations of Moeur (1981) (tables 4 and 5, GTR p. 21). CVCW does not use them: it takes the crown width from CRWDTH, which CWIDTH of the variant computes (`covr/cvcw.f:80`), and the comments still name the variables BH1, BH2 and BINT2 of the old equations (`covr/cvcw.f:8-27`). The crown width, the crown area, the canopy closure and the crown shape of the extension are therefore those of the variant and not those of the GTR. Probability that the GTR equations are not used anywhere in the extension: about 95 percent (a search of `covr/` and `vcovr/` for the coefficients of table 4 and for BH1 and BH2 found only the two comment lines of CVCW; the coefficients of table 4 are in `canada/newmist/dmcwni.f` and `dmcwws.f`, a dwarf mistletoe model).
  - Closed on 2026-12-19: the code is the reference, and the Rmd (Crown width) says that CVCW uses the crown width of the variant and not the GTR equations; no change.
- **Signs of the coefficients.** The GTR prints the coefficients of ln(H) and ln(TPA) of table 7 (1.07705 and .14210) and of ln(TPA) of table 8 (.12975) without a sign; the source has negative values (-1.077047, -0.142096 and -0.12975, `vcovr/cvcbms.f:353-366`). Probability that the GTR lost the signs: about 75 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd gives no coefficient values; no change.
- **Group 11.** The GTR calls the eleventh species group Other and says it is whitebark pine (table 3); the comments of the maps call it MH and map mountain hemlock and the other species (OS, OT, and so on) to it, while whitebark pine (WB) goes to white pine, group 1, in the maps of BM, CI, CR, EC, EM, IE, SO and the others (`vcovr/cvcbms.f:91-194`). Probability that the group 11 coefficients are meant for the other species and not for whitebark pine: about 60 percent.
  - Closed on 2026-12-19: the code is the reference; the Rmd (Variables of the equations) names the group with both names, and the maps of the source decide which species use it; no change.
- **Canopy closure and the overlap of crowns.** The GTR defines the canopy closure as the sum of the crown projection areas divided by 43,560 square feet per acre (pp. 3 and 21), and the class values of its example display add up to the total (for example 22 + 14 + 26 + 7 + 6 + 7 + 2 = 84 and a total of 84, p. 5). CVSUM applies 100 (1 - exp(-0.01 x)) to the class values and to the total (`covr/cvsum.f:512-527`), so the classes do not add up to the stand value, and CVBROW tests the crown area without the correction (`vcovr/cvbrow.f:531`). Probability that the correction was added after the GTR and that the GTR describes the earlier version: about 85 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd (Canopy closure) gives the correction for the overlap and says that the classes do not add up to the stand value; no change.
- **Coefficients of the shrub equations.** The GTR describes the models of Laursen (1984) and Scharosch (1984) and says that the equations are in those papers (GTR pp. 31-36); the papers are cited as in preparation. The only record of the coefficients available here is the source, so the species equations of CVBROW, and the arrays of CVSCON, could not be compared with another document. The section of the chapter lists the terms of each species equation and no coefficients, as asked for the chapter; the coefficients can be added as tables made from the source by script.
  - Closed on 2026-12-19 by the user's decision that coefficients are not included unless very relevant to the text; no tables are added.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

## 13. Keywords (keyword sections of the text and Appendix D)

### Program Control keywords: open points

These come from writing the Program Control keywords of the keyword guide (page 6) into `ModelStructure_FVS.Rmd`. The statements were read from the source and not run (no executable was built for this step).

- TIMEINT: a blank field 1 sets the length of all the cycles in the code (`vbase/initre.f:564-565`), while the keyword guide gives 1 as the default of field 1. The guide gives 10 years (5 in NC) as the default length; the code uses 10 when field 2 is blank, and the default of a cycle that no TIMEINT names is 5 in NC, OC, OP and SN (GRINIT) and 10 in the other variants. Probability that the code is as read: about 95 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (3.6.1 Initialization tasks gives the defaults of GRINIT, and its opening paragraph now names the 5-year variants); no other change.
- DEBUG: INITRE assigns field 3 to JOSTND, the unit that the write statements use for the main output file (`vbase/initre.f:1068`), while the guide describes field 3 as the file for the debug output only. A value other than 16 would send all later output of the run to that unit. Probability that the assignment is not the behavior that the guide describes: about 75 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (2.1.1, the DEBUG paragraph says that field 3 sets JOSTND); no change.
- PROCESS: the comment of `vbase/initre.f:278` says that more than one projectable tree record must have been read, and the test is IREC1 below 1 (`vbase/initre.f:280`). The guide says that at least two live-tree records are required. Probability that the code differs from the guide: about 85 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the PROCESS paragraph gives the test IREC1 below 1); no change.
- COMPRESS: field 4 (debug flag) of the guide is not stored (OPNEW receives fields 2 and 3 only, `vbase/initre.f:2915`). The default target number of records is MAXTRE/2, which is 1500 where MAXTRE is 3000 (22 of the 23 variant PRGPRM.F77 files that define it) and 3000 where it is 6000, and not the 675 of the guide; the tripling limit of the guide, 1350 records, is MAXTRE/3 in the code (`base/grincr.f:74`).
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (COMPRESS posts fields 2 and 3, with MAXTRE/2 as the default target); no change.
- NOTRIP: the definition of NOTRIP in "Record tripling" says that it is true after the keyword COMPRESS. COMCUP sets it only when it compresses the list, that is when the target is below the current number of records (`base/comcup.f:97-126`). The definition in "Record tripling" now says that COMCUP sets NOTRIP only when it compresses the list.
  - Closed on 2026-12-19: corrected earlier in the Rmd; no change.
- RESETAGE: the guide says that the age is for reporting and affects only the mean annual increment. In OC and OP the stand age enters ORGANON (`oc/dgdriv.f:195-197`), so RESETAGE changes the ORGANON calculations of an even-aged stand there. Whether the other variants use IAGE in their growth equations was not checked; probability that some do: about 70 percent.
  - Closed on 2026-12-19: the Appendix D row of RESETAGE now follows the code: the new age is field 2, 0 when blank (the user's decision of 2026-12-19). The section on the end-of-cycle updating subroutines now adds that HTGF of BM, CI, EM, IE, SO, TT and UT uses IAGE only up to the first cycle, before RESAGE runs, so RESETAGE does not change it; the other routines of the variants were not searched.
- STATS prints aboveground biomass and aboveground carbon in addition to the trees, basal area, cubic volume and board foot volume of the guide (`base/stats.f:136-162`).
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the STATS paragraph of the final initialization subroutines lists the biomass and the carbon); no change.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Stand and Tree Information keywords: open points

These come from writing the keywords COMMENT, INVYEAR, LOCATE, MODTYPE, SPCODES, TFIXAREA and TREEFMT into `ModelStructure_FVS.Rmd`. The statements were read from the source and not run.

These come from writing the keywords STDINFO, DESIGN, SETSITE, SITECODE, GROWTH, MGMTID and STDIDENT into `ModelStructure_FVS.Rmd`. The statements were read from the source and not run; the line numbers of the GROWTH and DESIGN examples are from the NE variant.

- **GROWTH default of FINT.** The guide says that the default of field 2 is 5 in NC and SN. GRINIT sets FINT to 5 in OC, OP and SN, and to 10 in NC (`nc/grinit.f:169`) and in the other variants. Probability that the guide is wrong for NC: about 90 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the GROWTH table gives 10, 5 in OC, OP and SN); no change.
- **DESIGN default of BAF.** The guide gives 40; AK has 62.5 (`ak/grinit.f`). Probability that the guide is missing the AK value: about 90 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (DESIGN field 1: 40, 62.5 in AK); no change.
- **STDINFO fields not described in the guide.** The code accepts only 0 and 1 for field 9 (stand origin) and stores field 6 (elevation) only when it is above 0, so an elevation of 0 cannot be entered (`vbase/initre.f:905`, `911-922`). The only consumer of field 9 in a search of `base`, `vbase`, `volume` and `fiavbc` is NVBEQDEF, which uses the value 1 for the FIA species codes 111 and 131 in the divisions 0000 and 0230 (`fiavbc/nvbeqdef.f:62-67`).
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (STDINFO table, fields 6 and 9); the text of field 9 was also corrected (it read "0 for natural origin and 1").
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Growth and Mortality Modifiers keywords: open points

These come from writing TOPKILL, HTGSTOP, PRMFROST, REUSCORR (and the other READCOR/REUSCOR keywords), MORTMSB and CCADJ into `ModelStructure_FVS.Rmd`, and from correcting the statement that HTGSTP processes FIXHTG. The tests were run with the FVSne executable of the scratch build on the dubbed crown ratio test stand (3 cycles of 10 years).

- **MORTMSB with QMDMSB and no slope removes nearly all trees.** The guide gives a default of -1.605 for field 2 (slope); GRINIT sets SLPMSB to 0 in all 25 variants (`ca/grinit.f:254`), and MORTS calculates the intercept CEPMSB only when SLPMSB is not 0 (`ca/morts.f:353-355`). With CEPMSB = 0 and SLPMSB = 0, TMMSB is 1 tree per acre. Tested: `MORTMSB 4.0` (stand diameter 5.1 inches) reduced the stand from 536 to 1 tree per acre in the first cycle; `MORTMSB 4.0 -1.8 0.9 0 999 3` gave a change only from 2010 on. Probability that the guide default is wrong for the code: about 95 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the MORTMSB table gives the default 0 of SLPMSB); no change. The removal with no slope is what the code does.
- **MORTMSB variant list.** The guide lists AK and AN and does not list OC and ON. The morts.f files of OC and ON call MSBMRT (14 files in all), and `ak/morts.f` does not. The equation text follows `ca/morts.f`; the key statements (the intercept, the D10 test, TMORE, the MFLMSB 3 branch, the MSBMRT call, TPACLS) occur once in each of the other 12 imperial files, and they were not compared line by line. ON has its own default boundary line (`canada/on/morts.f:700-725`), which is not described by an equation.
  - Closed on 2026-12-19: the Appendix D row of MORTMSB now lists the variants whose morts.f calls MSBMRT (BM, CA, CR, CS, EC, EM, LS, NC, NE, OC, ON, SN, SO, TT, UT, WS).
- **READCORx values persist across stands.** COR2, HCOR2 and RCOR2 are set only in the BLOCK DATA subroutine and the logical flags only in GRINIT, so the REUSCOR keywords reuse the values of the last READCORx record of the run. The statement was read from `ne/blkdat.f:65` and `ne/grinit.f:201-206` and checked by grep in the other variants (each GRINIT and BLOCK DATA has the same statements); it was not run with two stands.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (REUSCORx use the values of an earlier stand); no change.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Thinning keywords: open points

These come from writing the thinning keywords into section 4.1 of `ModelStructure_FVS.Rmd`. The statements were read from the source and not run.

- **POINTREF value for the sequence numbers.** The guide gives 3 for the FVS sequence numbers of the points. INITRE accepts only 0, 1 and 2, gives the message FVS04 and resets the value to 1 for any other value, and the echo calls every value except 1 the sequence numbers (`vbase/initre.f:5617-5634`). Probability that the guide is wrong: about 90 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the POINTREF row gives 1 or 2, default 1); no change.
- **SPGROUP size.** The guide says that a group has at most 50 species; INITRE stores up to 90 (`vbase/initre.f:4817`; the array is `ISPGRP(30,92)`, `common/CONTRL.F77:27`), and for the point groups it stores up to 50 (`vbase/initre.f:6156`; `IPTGRP(30,52)`). When a group has more species than the limit, INITRE overwrites the last stored code and does not give a message. Probability that the guide is out of date for SPGROUP: about 85 percent.
  - Closed on 2026-12-19: the Appendix D row of SPGROUP now gives 90 species codes and the replacement of the last code without a message.
- **CUTLIST field 4.** The guide says that fields 4 and 5 are not used. INITRE echoes a field 4 of 2 as the suppression of the cut list of cycle one, and PRTRLS skips a request with this value except in its call before the projection (`vbase/initre.f:3283-3284`, `vbase/prtrls.f:160-164`). Probability that the guide is out of date: about 80 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the CUTLIST row gives field 4, the cycle one code); no change.
- **MINHARV sawlog field.** The text of the NSVB section said that field 4 is the sawlog field and that it is accepted in every variant. The sawlog field is field 5; CUTS stores it only in CS, LS, NE and SN, or when FIAVBC is active, and gives the message FVS53 for a value above 0 in the other variants (`vbase/cuts.f:409-417`). The text was corrected. The guide does not say that the field is limited to these variants. Probability that the limit is not in the guide: about 80 percent.
  - Closed on 2026-12-19: corrected earlier in the Rmd; no change.
- **TCONDMLT fields.** The text of the priority equation called the multipliers fields 1 to 5 of the keyword record. They are fields 2 to 6 (`vbase/initre.f:2836`). The text was corrected.
  - Closed on 2026-12-19: corrected earlier in the Rmd; no change.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Volume keywords: open points

These come from writing the volume keywords into the subsection "Volume keywords" of section 3.7.2 of `ModelStructure_FVS.Rmd`. The statements were read from the source. The runs named below were made with the NE executable of the repository source (3 cycles of 10 years, 30 tree records); the other statements were not run.

- **Methods that the text describes.** VOLUME and BFVOLUME replace the method values 1, 2, 3, 4, 7 and 8 by 6 with the warnings FVS48 and FVS47 (`vbase/initre.f:1796-1806`, `2089-2100`), and the NE run with a method of 8 wrote them. The description of VOLS in the text lists the methods 8 (OCFVOL and OBFVOL) and the others (CFVOL and BFVOL). Only the default of ON (8, `canada/on/grinit.f:148-149`) and the values outside the replaced list (for example 0, 5 or 9) reach those calls from a keyword file. Probability that the replaced methods cannot be set by a keyword: about 90 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (Merchantability standards gives the replacement by 6, FVS48 and FVS47); no change.
- **Defect of trees below 5 inches.** The guide says that all trees below 5 inches get the defect of the 5-inch field. The first element of CFDEFT and BFDEFT (0 inches) is 0 in GRINIT and no keyword sets it, so ALGSLP interpolates from 0 at 0 inches to the 5-inch value (`ie/vols.f:301`, `399`; `ie/grinit.f:274-279`). The effect is small when the minimum DBH is 5 inches or more, because the volume of a tree below the minimum DBH is 0. Probability that the guide is wrong: about 95 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (Defect and the log-linear correction: the value at 0 inches is 0); no change.
- **BFVOLUME in the eastern variants.** The guide says that BFVOLUME sets the limits of the sawlog volume, cubic foot and board foot. The code sets BFMIND, BFTOPD, BFSTMP, FRMCLS and METHB only; the sawlog cubic arrays SCFMIND, SCFTOPD and SCFSTMP are set by the fields 8 to 10 of VOLUME. In the regions 8 and 9, NATCRS treats the two products as one when the board foot and sawlog cubic standards are equal and the board foot and cubic foot equation numbers are the same (`vvolume/fvsvol.f:244-251`). Probability that the guide is out of date for the code: about 80 percent.
  - Closed on 2026-12-19: the Appendix D row of BFVOLUME now says that the code sets only the board foot limits, the form class and the method, and that the sawlog cubic limits are fields 8 to 10 of VOLUME.
- **Defaults of the merchantability standards.** The text does not list the defaults of DBHMIN, TOPD, BFMIND, BFTOPD and the other standards. GRINIT sets them for each variant (for example 7.0 and 4.5 in EM, 0 in AK), and SITSET of 15 variants sets the values that are still 0 by species (`ak/sitset.f:216-277`, `cr/sitset.f:525-550`). A table by variant and species was not made.
  - Closed on 2026-12-19 by the user's decision: no table of the defaults by variant and species, as for the coefficients.
- **VOLEQNUM list of the region.** INITRE passes the region number from KODFOR or the variant to VOLEQDEF, which checks the equation number against the list of the region (`volume/NVEL/voleqdef.f:212-218`, `348-354`, and the same statements at 451, 559, 779 and 946). The lists were not read.
  - Closed on 2026-12-19: no documentation change; the lists are in the NVEL code (`volume/NVEL/voleqdef.f`).
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Cover keywords: open points

These come from writing the section "Cover" of Appendix D of `ModelStructure_FVS.Rmd` from GTR INT-190 (Moeur 1985, `documents/CoverUsersGuideToCanopyAndShrubExtensions.pdf`) and the source of `covr/` and `vcovr/`. The statements were read from the source and not run. The section covers the keywords only; the submodel equations of the GTR (pages 21 to 38) and its applications (pages 39 to 46) are not described in the document.

- **Output unit of COVER.** The GTR says that field 2 defaults to the data set 18 (pages 14 and 49), the guide says 16 and also says that the report goes to the FVS output file when the field is blank, and the source sets the unit to the main output file (`covr/cvinit.f:28`) and changes it only when field 2 is not blank (`covr/cvin.f:421`). Probability that the GTR and the guide are out of date: about 90 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the COVER row of Table D-14 gives the guide, the GTR and the source); no change.
- **DATELIST.** The GTR describes it; position 11 of the table of CVIN is blank (`covr/cvin.f:104-106`), so a DATELIST record gives the error FVS01. CVNOHEAD, which is at position 14 of the table, is in neither the GTR nor the guide, and its output format (`covr/cvnohd.f:87-98`) is not described anywhere I looked. Probability that DATELIST was removed on purpose: about 80 percent.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the DATELIST and CVNOHEAD rows of Table D-14); no change.
- **HI variant.** CVCBMS and CVSHAP map every species of the variants that are not in their SELECT CASE (HI) to the group 1 (`vcovr/cvcbms.f:259-260`, `vcovr/cvshap.f:325-326`), so the HI trees get the coefficients of one species group. Probability that this is not intended: about 80 percent.
  - Closed on 2026-12-19: the HI variant is not referenced in the document (the user's decision of 2026-12-17).
- **Variants.** The guide lists COVER for BM, CI, EC, EM, KT, NC, NI, SO, TT, UT and WS; there is no NI variant in `bin/`, and the extension is compiled in 19 variants (ak, bm, ca, ci, cr, ec, em, hi, ie, kt, nc, oc, op, pn, so, tt, ut, wc, ws). The GTR says that the models were fitted to data of the Northern Region and parts of Regions 4 and 6; whether the habitat type codes of table 2 of the GTR match the codes of STDINFO in each variant was not checked.
  - Closed on 2026-12-19: the Appendix D row of COVER now lists the 18 variants whose source lists have `covr/` (HI not referenced).
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

### Appendix D: Keywords: open points

These come from writing Appendix D (the keyword reference guide in its six groups, and the Event Monitor keywords of Crookston 1990) into `ModelStructure_FVS.Rmd`. The text of the rows is that of the two guides; the source was read only for the rows that cite a file or section.

- The group list of the keyword reference guide (page 6) omits ATRTLIST, FIXCW, FIXDG, REWIND and STANDCN, which have entries in the body of the guide. Appendix D lists only the keywords of the six groups.
  - Closed on 2026-12-19: no change; Appendix D lists the keywords of the six groups.
- ORGVOL: the guide entry (page 50) does not match the source, whose ORGANON keyword block has ORGVOLS, OSUCFVOL and OSUBFVOL and no ORGVOL (`vorganon/orin.f`). The row says so.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (both ORGVOL rows say so); no change.
- The guide has the typo NUMCYLE in the related keywords of CYCLEAT (page 23).
  - Closed on 2026-12-19: a typo of the guide; no change.
- Crookston 1990 gives 200 characters for an expression and 0 years as the default waiting time of IF. The source has MXEXPR=2000 (`common/OPCOM.F77:11`) and a default of 1 year (`base/evif.f:57-58`). The rows give both values.
  - Closed on 2026-12-19: the code is the reference, and the Rmd follows the code (the rows give both values); no change.
- The keywords of the extensions are in the section "Other" of Appendix D. The guide describes only the start keyword of most extensions; the keywords inside them come from the keyword tables of the source and are quoted from the comments of the source.
  - Closed on 2026-12-19: no change.
- The Crookston 1990 entry of the Literature Cited has no page count; the PDF has 32 pages including the cover, and the printed count was not read.
  - Closed on 2026-12-19: left to section 14 (Literature Cited).

### Appendix D, section Other: open points

These come from comparing the keyword tables of the source (`base/keywds.f` and the tables of the extensions) with the keyword reference guide. The statements were read from the source and not run.

- POINTGRP: the guide describes it (page 50), but the keyword table has PTGROUP at position 142 and no POINTGRP (`base/keywds.f:55`), and the change note of 11 March 2015 says that PTGROUP was put in position 142 (`changeNotes/2015.03.11_gdixon.txt:21`). FNDKEY compares the 8 characters exactly (`base/fndkey.f:34`), so a record that begins with POINTGRP is reported as an unknown keyword. Probability that the guide has the old name and the code is right: about 85 percent.
  - Closed on 2026-12-19: both POINTGRP rows of Appendix D now say that the keyword table has PTGROUP and no POINTGRP.
- The keyword table has blank names at the positions 114, 118, 120 and 148 to 150 (`base/keywds.f:45-56`).
  - Closed on 2026-12-19: no change.
- DFB, DFTM, MPB, BRUST, BMIN (WWPB) and WSBW: the files that process their keywords (`dfb/dfbin.f`, `dftm/dftmin.f`, `lpmpb/mpbin.f`, `wpbr/brin.f`, `wwpb/bmin.f`, `wwpb/bmppin.f`, `wsbwe/bwein.f`) are in no source list, and the stubs in `base` take their place in all 25 variants (error 11 for all of them except WSBW, whose stub returns). Whether another source set builds these extensions is not shown by this repository.
  - Closed on 2026-12-19: no change; the rows say so.
- The guide gives the same description of field 2 of PLANT ("Species code for trees to be naturally regenerated") as for NATURAL; PLANT plants trees.
  - Closed on 2026-12-19: no change; the PLANT row of Table D-15 does not use that description.
- The descriptions of the Economics Extension keywords in Table D-13 are read from the statements of `econ/ecin.f`, which has no comment under the headers; the other extension rows quote comments or echo text.
  - Closed on 2026-12-19: no change.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

## 14. Literature Cited (Chapter 15) and Appendices A and B

### Batch E: stale references
- Done: internal section-number references converted to named links; introduction roadmap rewritten; SourceForge URLs replaced with the GitHub wiki / Interface repo pages (page existence verified).
- Done: table captions no longer carry section numbers; Suppose/DOS sentence replaced with the FVSOnline (fvsOL) description.
- [H] Remaining: the Literature Cited URL `http://forsys.cfr.washington.edu/winsvs/manual.pdf` (McGaughey 2002, SVS 3.30) is dead (host does not resolve). A candidate replacement is `https://www.fs.usda.gov/fmsc/ftp/fvs/docs/gtr/WinSVS3_3.pdf` (found by search, not verified from this environment). [M] The `rFVS` vs. `Suppose` comparison and the "About this Guide" Suppose paragraph have not been reviewed.
  - Resolved on 2026-12-19: the candidate URL serves the SVS 3.30 manual of McGaughey (Pacific Northwest Research Station), read through a web fetch; the Literature Cited now uses it. The Suppose paragraph of "How to use this Guide" now says what the FVS software page of the Forest Service says: Suppose is legacy software whose maintenance ended in April 2020, available on request through the support page. The rFVS comparison with other interfaces was reworded on 2026-12-18 (section 6).
- [M] The GitHub wiki Stop-Restart and FVS-Command-Line pages describe stop point 5 as "after growth and mortality are computed but before they are applied" and do not list `fvsRun`, `--stoppoint` year semantics, or minor stops as tested in code. The wiki may need its own correction; the Rmd text follows the code.
  - Closed on 2026-12-19: the wiki is outside this repository; the Rmd follows the code.

### Chapter 13 (Literature Cited) findings
Text changed: `NE-162` typo fixed; Keyser and Dixon entry moved into alphabetical order; "Van Dyck" in the text; Rebain 2010 now cited where the FFE is first described; Rebain and Essential FVS URLs updated to the usda.gov addresses you supplied (not fetched from this environment; proxy returned 403).
Open:
- McGaughey 2002 URL (`forsys.cfr.washington.edu`) is dead and was left in place. Unverified candidate: `https://www.fs.usda.gov/fmsc/ftp/fvs/docs/gtr/WinSVS3_3.pdf`.
  - Resolved on 2026-12-19 (see Batch E).
- Titles, dates and page counts of the Essential FVS, Keyword guide, Database Extension and FFE entries were not checked against the current documents.
  - Resolved on 2026-12-19 from the documents at the URLs, read through a web fetch. FFE guide: revised July 10, 2026, 413 p.; the entry now says so (it said March 23, 2015, 403 p.). Database Extension guide: eight authors, revised April 2024, 64 p., with the URL; the entry now uses the citation printed in the guide, which keeps "Version 2.0" in the title although the title page says Version 3.0. Essential FVS: revised June 11, 2026, 240 p.; the entry keeps "revised frequently" because the text cites page numbers of the edition that was read. Keyword guide: the PDF shows June 2026 but no revision statement; the entry is unchanged.

### Appendix A (source organization) findings
Text corrected: added `hi/`, `fiavbc/`, `vorganon/`, `canada/fire/on/`; `baseDocument` path; SVN replaced by git; FVSiec example; SQL/SQLite database rows (no source list uses `dbs/` or `vdbs/`); review date.
Open:
- Variant and extension descriptions were not individually verified; whether `dbs/` and `vdbs/` should stay in the repository; `pg/` description not checked against its contents.
  - Resolved on 2026-12-19 against the source lists in `bin` (25 variants): the rows of FIAVBC, VVOLUME, VDBSQLITE, VCOVR, FIRE/PN, FIRE/SN, FIRE/UT, CANADA/FIRE/BC and CANADA/NEWMIST now name the variants that use them, the six insect and disease directories that no source list uses say so, and the notes on METRIC and FIRE/CFIM now say that BC and ON compile them. `pg/` holds the put and get routines of the stop and restart feature, as described. Whether `dbs/` and `vdbs/` stay in the repository is a question for the repository, not the document.

### Appendix B (Stand Visualization) findings
Text corrected: SVFMOUT renamed FMSVOUT and its behavior described; SVNTR rule added; CWD description (litter and duff omitted, four size classes); snag size sentence; "32 SV source files"; SVOUT first-cycle note; note on additional SV call sites; Rebain citation form.
Open:
- McGaughey 2002 URL (see Chapter 13).
  - Resolved on 2026-12-19 (see Batch E).
- Author commentary on object trees disappearing or reappearing and the algorithms being "not perfect" cannot be checked against code.
  - Closed on 2026-12-19: not checkable against the code; kept as the author's statement.
- Not added to the text: `YHFHTH`, `YHFHTS`, `HRATE` defaults in `svinit.f` are used only to back-date heights of snags in the initial treelist and the code comment says they are not valid for most other variants.
  - Closed on 2026-12-19: no change.
- Code observations of this list were moved to section 15, Potential code bugs, on 2026-12-19.

## 15. Potential code bugs

Code observations that may be errors in the FVS code, not in `ModelStructure_FVS.Rmd`. The items were moved here without changes to their wording; the heading of each group names the section they came from. A group whose heading gives a date holds items found on that date. On 2026-12-19 every file and line cited in this section was checked against the repository: four citations were corrected (`strp/essubh.f`, `ls/estab.f`, `estb/esaddt.f`, `organon/diamcal.f`), and three references to sections that are now above this one ("below") were changed to name them; the rest of the wording is unchanged.

### From section 2: Height-diameter calibration and height dubbing (CRATET)

- The Region 5 site index equation in WS (live and dead species lists differ, and R5SI and SC may be stale in the dead-tree loop).
- CI: `IABF` is not set when fewer than 3 trees of species 15 are available.
- SO: HTT2 is 0.0 for many species, so the calibration sum and the dubbing equation use different slopes.
- CR: the comment says the Black Hills logistic is used if calibration occurred; the code uses it when IABFLG is 1.
- CA and OC: the BLKDAT comment says HT1 and HT2 apply to trees of 5.0 inches and larger; CRATET uses 3.0 inches.
- ON: AX and BX are calculated in CRATET and not used in an equation there.

### From section 2: Crown ratio dubbing (CROWN, DUBSCR, CRATET)

- `em/regent.f` line 1039 calls DUBSCR with 8 arguments, and `em/dubscr.f` declares 6. `ie/regent.f` and `ie/dubscr.f` match.
- `canada/on/crown.f` has no assignment of `ISPCC` for CRNMULT (other variants assign it after `OPDONE`).
- `tt/crown.f` evaluates `TPCCF=PCCF(IITRE)` before `IITRE=ITRE(I)` in the dead tree loop (UT and SO assign `IITRE` first).
- `ci/crown.f` and `ie/crown.f` limit `RMAI` where `RMAILM` appears to be intended (`IF(RMAILM .GT. 128.0)RMAI=128.0`).
- The headers of `bm/dubscr.f`, `so/dubscr.f`, `tt/dubscr.f`, `ut/dubscr.f` and `ws/dubscr.f` give a 5.0 inch threshold and `wc/crown.f`, `bm/crown.f`, `ec/crown.f` and `nc/crown.f` give 3 inches; the code uses 1.0 inch.
- `canada/bc/crown.f` has a comment that a bug fails to calculate ICR in the change calculation, and the block is commented out.
- In OC and OP, the lower bounds of 10 percent and CRMAX in CROWN are inside a test of `.NOT.LORGANON`, so they are skipped when ORGANON is on (the default).
- `base/intree.f` has a comment that crown ratios of trees under 3 inches are set to zero in CRATET; no such code was found.

### From section 2: Growth calibration (DGDRIV, REGENT), randomization and multipliers

- The height calibration term HCOR attenuates toward half of the diameter calibration term; when the species has no diameter calibration the goal is 0. HCOR is attenuated only when LDGCAL is true.
- In `ci/regent.f` and `tt/regent.f` SCALE3 is selected with `SELECT CASE (ISPC)` before the species loop, where ISPC is not defined.
- `COR2` is used with `LOG(COR2)` unguarded in some DGF routines (ie, ci, em, tt, ut, ws, ec, so, hi); a value of 0 was not tested.
  - Checked: the variant list was incomplete. The statements in the tree loop that add `LOG(COR2)` with no test of `LDCOR2` or of `COR2` above 0 are in `bm/dgf.f:504`, `ca/dgf.f:374`, `ci/dgf.f:436`, `ec/dgf.f:554`, `em/dgf.f:538`, `ie/dgf.f:487`, `nc/dgf.f:395`, `oc/dgf.f:373`, `op/dgf.f:411` and `457`, `pn/dgf.f:411` and `457`, `so/dgf.f:596` and `612`, `tt/dgf.f:566`, `ut/dgf.f:582`, `wc/dgf.f:378` and `424`, and `ws/dgf.f:715` (HI has the same at `hi/dgf.f:413` and `459`). The `DGCON` statements of every compiled DGF test `LDCOR2.AND.COR2(ISPC).GT.0.0` (for example `ak/dgf.f:597`); AK, BC, CR, CS, KT, LS and SN have only this guarded form, and NE and ON multiply DIAGR by `COR2` with the same test (`ne/dgf.f:158`, `canada/on/dgf.f:556`). READCORD reads `COR2` with `FORMAT (8F10.0)` (`vbase/initre.f:2466-2467`), so a blank field gives 0. A value of 0 was not run.
- NC has YR of 5 in `nc/blkdat.f` and FINT of 10 in `nc/grinit.f`.
- DGBND results are overwritten in the last loop of `wc/dgdriv.f` and `hi/dgdriv.f`.
  - Checked: PN also has it, because PN compiles `wc/dgdriv.f` (`bin/FVSpn_sourceList.txt`). The statement after the call is `wc/dgdriv.f:734` and `hi/dgdriv.f:734`; in the other 21 compiled DGDRIV files the call is followed by the end of the IF block.

### From section 3: Diameter increment sequence (Growth, Update and Stop point 5 sections)

- The `DGDRIV` header comment says `DGF` loads `WK3`; the code uses `WK2`.
  - Checked: the header of every compiled DGDRIV file says WK3 (for example `ak/dgdriv.f:17`); every DGF assigns WK2 (for example `ak/dgf.f:551`, `ie/dgf.f:521`), and WK3 is the diameter argument of the calibration call (`ak/dgdriv.f:373-377`).

### From section 3: Diameter increment sequence (Growth, Update and Stop point 5 sections): REGENT, DGBND and DGDRIV compared across the variants (second pass)

- SO `REGENT`: for species 9 and 27, after the averaging `GO TO 23` skips the `CALL DGBND` that every other path reaches, so the size limit is not applied to those species in the cycle calculation.
- WS `REGENT`, species 41: the increment is not converted to the `YR` basis (no `DDS*SCALE2` step), whereas the other species are. `GRADD` then scales it by `FINT/YR`. This matters only when the cycle length differs from `YR` (about 80 percent that the omission is unintended).
- CS, LS, NE and ON `REGENT`: the averaged increment is given a minimum of 0.1 (`IF(DGGR .LT. .1) DGGR = .1`) and a negative increment becomes 0.1, so trees in the averaging range cannot have an increment below 0.1 on the `YR` basis.
- The comments in CI and TT `REGENT` say the increment is scaled back to a `FINT`-year basis in `UPDATE`; the scaling is in `GRADD`. Comments in BM, EC and other files say "10-YR" where the basis is `YR` (5 years in NC, OC, OP and SN).
- AK `REGENT` uses a local array named `DGMAX` as the diameter threshold; other variants use `DGMAX` for a maximum increment.
- NC `REGENT` tests `IF(DG(K).LT.0.) DG(K)=0.` before `DGSM` is computed; the test appears to be on the wrong variable (no effect expected).
- `DGBND` in ON: the argument `DBH` is reset to 150 when it is larger, which changes the caller's value (not checked for effect).
  - Checked: every caller passes the DBH of the tree record (`canada/on/dgdriv.f:219`, `262-264`, `725`; `canada/on/regent.f:393`; `canada/on/rgntsw.f:411`), so `canada/on/dgbnd.f:12` sets the DBH of a record larger than 150 to 150.

### From section 3: Large-tree diameter and height increment, small-tree height increment (DGF, AUTCOR, DGSCOR, HTGF, REGENT, SMHTGF, SMHGDG)

- WC, PN and OP (species RW): `wc/regent.f` applies the large and small tree weight twice (the weight inside the RW block, and again in the statement after it), so the large-tree weight of RW is XWT squared. `ca/regent.f`, `oc/regent.f` and `ws/regent.f` apply it once for the same species.
- `ws/dgf.f`: the DDSMAX bound is coded after WK2(I) is assigned, so it has no effect.
- IE, CI, EM and UT tripling branches of DGDRIV test DG(I) (the original record) for the 1.33 limit and assign the result to the tripled record.
- `ec/htgf.f`: for the species of the WC case, when HT is above HTMAX and below HTMAX2 the code branches to label 161 with HTG of zero. The source comment says that the normal calculation should follow.
- `cr/gemdg.f`: DFSWPP of the southwest mixed conifer ponderosa pine branch uses DP, not DPP, in the squared logarithm term. The default case of the species select (ln(DDS) of -9.21) is not reachable because all 38 species have a case.
- The DGDRIV comment "covariance is zero in the first cycle" disagrees with AUTCOR, which is called with the previous cycle length and gives a nonzero covariance.
- `hi/blkdat.f` has a species list of 45 entries that starts with the same codes as the PN list.
- In CI the HTGF equation of species MC is computed, but the source comment says that MC and WJ get their height growth from REGENT.

### From section 3: Large-tree diameter increment section (4.2.1.1.1) rewrite: tracker and open points

- **WS: the default equation differs from the equation of the other species.** The default equation has no term DGBAL x BAL, which the equation of the species LP, WB, PM, KP, FP, CP, LM, GP, WE, WJ, UJ and CJ has, and HOAVH has no maximum of 1.5 in it; the equation of the species LP, WB and others caps it (`ws/dgf.f:641-751`). About 60 percent that the omission of the cap is unintended; the effect appears only for trees taller than 1.5 times the average height of the stand.
- **BM: HOAVH is computed and not used.** BM computes HOAVH, caps it at 1.5 and sets it to 1.0 when IPCCF is below 100, and no statement of the file uses it (`bm/dgf.f:406-408`; the only other match of the name is the declaration at line 94). About 90 percent that it is a remnant of an earlier equation.
- **CS and LS: the limit of QMDGE5 is applied in place.** DGF assigns QMDGE5 once for the stand and the limits by species change the variable itself, so after a tree of a species with a limit (for example 12 inches for the species 50 of CS) the smaller value stays for the trees of the species that follow in the loop (`cs/dgf.f:460-478`; `ls/dgf.f:382-399`). The increment of a tree then depends on the order of the species. About 85 percent that a local copy was intended. The text describes the code.
- **CS and LS: RELDBHSQ is D squared divided by QMDGE5.** The name suggests the square of the relative diameter; the code divides by QMDGE5, not by its square (`cs/dgf.f:501`; `ls/dgf.f:407`). The header of LS states the same form (`ls/dgf.f:88`), so about 70 percent that it is as fitted.
- **ON: BARK of the last tree.** DGF computes BARK in the first loop and the final loop that assigns WK2 does not compute it again, so each tree uses the bark ratio of the last tree that the first loop processed (`canada/on/dgf.f:362-363`, `545-568`). About 90 percent that this is unintended. The hybrid correction of the hardwoods (Penner, 2020) is switched off by `LHYBRID = .FALSE.` with the comment "temporarily disable the hybrid model for BlueSource 09-Mar-2022" (`canada/on/dgf.f:393-543`).
- **BC: the zones other than ICH, IDF, SBS and SBPS take the logarithm twice.** With LV2ATV true the equation gives ln(DDS) (`canada/bc/dgf.f:1938-1941`), and the statements that follow take the maximum of it and 0.001 and then the logarithm again (`canada/bc/dgf.f:1992-1995`; the comment says "temporary: during SBS fit"). About 85 percent that the double logarithm is a defect, and any ln(DDS) at or below 0.001 becomes ln(0.001) = -6.91.
- **BC: no DG for the species 11 and 15 outside ICH and IDF.** The branch for the zones with LV2ATV false assigns DDS for the species 11 and 15 only in IDF and in ICH (`canada/bc/dgf.f:1948-1964`); in SBS and SBPS the value of the previous tree stays (about 90 percent that the code reads as described; about 50 percent that a stand of SBS or SBPS with birch or other hardwood occurs in a run).
- **BC: BRATIO with the diameter in centimeters.** The first branch calls BRATIO(species, D, 0) with D in centimeters (`canada/bc/dgf.f:1986-1995`). If BRATIO expects inches, the bark ratio is that of a tree 2.54 times larger (about 70 percent; the effect on ln(DDS) is small).
  - Checked: the BC BRATIO returns the constant of the species for every species (form C of equation {4.2.1.3.1}; `canada/bc/bratio.f:26-30`, `44-61`), so the units of the diameter have no effect on the result. This is not a defect in the compiled BC.

### From section 3: Large-tree height increment section (4.2.1.1.2) rewrite: tracker and open points

- **BC has no 0.1-foot floor before the size cap.** The old text gave a minimum of 0.1 foot "when the limit is applied" for all variants; the BC statements apply the cap without the floor (`canada/bc/htgf.f:1656-1659`). About 85 percent that the omission is unintended, because V3HTG can return 0 for a species with no coefficients in the zone (LTH%FIT false), so HTG is then 0.
- **FINDAG: the flatness test is dead code.** The loop has a third test (a curve that has flattened), but the logical variable INCRNG is set to 0 at the start of each pass of the loop, so the test cannot be true (`wc/findag.f:80`, `107-119`). The old text said that FINDAG stops at 2.0 feet or when the curve height is exceeded; the new text drops the dead test and states that it is dead. About 90 percent that the files of the other variants that use the same loop are the same (not each file was compared).
- **EM: the crown ratio modifier is 1.** HTGF of EM assigns C1MOD = 1.117148 and C2MOD = -4.26558 and then sets CRMOD to 1.0, so the constants are not used (`em/htgf.f:128-131`, `185-218`). About 90 percent that this is a remnant of an earlier equation.
- **GEMHT: the second call for IMODTY = 3 is not used.** For the Black Hills ponderosa pine type GEMHT returns the height after the growth of the age interval, HTGF sets HHE1 to the height of the tree and HHE2 to the value returned by the first call, so the second call does not enter the result (`cr/gemht.f:91-130`, `cr/htgf.f:233-236`). About 80 percent that this is as designed (a type that needs one call).
- **ON: the second height-diameter model is not reachable.** HTONT has a second model (Sharma and Parton) for the species with OSPMAP_SP different from 0; the array is 0 for all the species, and BALMOD of ON sets GM to 1 and returns (`canada/on/htont.f:59-67`, `150-153`; `canada/on/balmod.f:21-22`). About 90 percent that both are stubs for later work.
- **WS default equation: the DG factor.** For DG below 1 and DBH above 30 the increment is multiplied by DG (`ws/htgf.f:868`). The multiplication lowers the increment of large trees with little diameter growth and is not described in the source comments. About 60 percent that it is as fitted; no comment explains it.

### From section 3: Small-tree diameter increment section (4.2.1.2.3) rewrite: tracker and open points

- **DG(K) of the fallback is assigned but the conversion uses a stale variable (NC and AK).** In both files the fallback `0.2 HTG BARK XRDGRO` is assigned to DG(K), and the statements that follow convert DGSM, which keeps the value of the previous tree record (`nc/regent.f:290-297`, `305-317`; `ak/regent.f:414-432`). About 85 percent that the fallback was meant to be converted and weighted as in the main case. The test `IF(DG(K).LT.0.)` of NC is on the wrong variable for the same reason. The documented equation is the case without the fallback; the fallback was not among the cases of the numeric checks of these two files (the stale value depends on the order of the records).
- **The conversion is applied twice for the regression species of SO (15, 19 to 23, 25, 26, 28 to 31 and 33), and for the TT-form species of CI and TT.** The first conversion is inside the statements of the relation and the second in the statements that all the species share (`so/regent.f:630-631`, `687-688`; `ci/regent.f:1138-1143`, `1242-1254`; `tt/regent.f:934-939`, `1035-1046`). The second conversion applies the scale factor to a value that is already on the YR basis; the effect is zero only when SCALE2 is 1. About 80 percent that a single conversion was meant. The equations of the section show both conversions, and the numeric checks reproduce the double conversion.
- **Stale BARK in the CR and UT forms of IE and EM, in the UT cases of TT (4, 11, 12, 14, 15 and 18) and in the CIVAR fallback of CI.** BARK is assigned after the increment of the record (`ie/regent.f:445`, `975`, `1001`; `em/regent.f:422`, `1001`, `1030`; `tt/regent.f:1035`) but the first calculation of G uses it before (`ie/regent.f:961`, `em/regent.f:990`, `tt/regent.f:1022`), so G of a record uses the bark ratio of the previous record. About 90 percent that this is an ordering defect and not intended. With the real BRATIO the port of the section differs from the code in these forms, with the largest difference 9E-3 inch (see the numeric checks); with a constant BARK of 0.85 the difference is 0.
- **EC lines 416 and 417.** `IF(DK .LT. DK) DKK=DK+.01` compares the variable with itself and is never true, and `IF(DKK .LT. 0.0) DK=D` sets DK, not DKK (`ec/regent.f:416-417`). About 90 percent that the first test was meant to compare the diameter at HK with the diameter at H. The records concerned are those for which the relation gives a diameter at HK that is lower than the diameter at H.
- **EM species 5 uses H1 in the NI form.** RELH is calculated with the height H1 of the loop of the periods in place of H (`em/regent.f:868`). About 70 percent unintended.
- **EM species of the EMVAR form use WK3.** HK is the height WK3 of the loop of the periods, and not H + HTG(K) of the cycle (`em/regent.f:878-880`). About 60 percent that this is intended (the periods are the calculation unit of EM).
- **EM TT and EMVAR forms have no lower bound.** A negative difference of the diameters gives a negative argument of the square root, and NaN under `-ffpe-trap` (`em/regent.f:953-957`). About 85 percent that a bound like the one of CI and TT was omitted. The harness does not produce a negative difference.
- **IE TT form: XRDGRO is applied twice.** WK5 of the last period already contains XRDGRO (`ie/regent.f:630`) and the equation multiplies the difference by XRDGRO again (`ie/regent.f:918-933`). The first loop of the periods, in which WK5 is not yet calculated, was not tested. About 75 percent that a single application was meant.
- **WC, OP and HI fallback overwrites DBH(K).** When D is negative or DG(K) is negative, the statements assign `DG(K)=HTG(K)*0.2*BARK*XRDGRO` and `DBH(K)=D+DG(K)` (`wc/regent.f:398-400`, `op/regent.f:418`, `hi/regent.f:401`); DG(K) is then converted, and the floor DIAM and DGBND use the changed DBH(K) (`wc/regent.f:423-435`, `456`). About 75 percent that the assignment of DBH(K) was not intended. The fallback was not among the cases of the numeric checks of WC, PN and OP.
- **The XMAX gate.** A record at or above the array XMAX is skipped by the small-tree model. XMAX is below the threshold diameter only for the species 2 and 5 of BM (2.0 inches) and the species 5 of SO (2.0 inches), so that for these species the large-tree increment is kept from 2.0 inches (`bm/regent.f:129-130`, `so/regent.f:109-114`). The first port of BM without the gate failed on these species; the section states the gate. About 80 percent that the lower XMAX is intended.
- **The fallback of CS, LS, NE and ON is not converted nor weighted.** For D0 or D1 negative, G = 0.2 HTG BARK XRDGRO is used as the increment and `DKK = D + DG` is set (`cs/regent.f:359-361`). About 60 percent that this is intended.

### From section 3: Small-tree height increment section (4.2.1.2.4) rewrite: tracker and open points

- **BC: the SEISTHG branch is never executed.** The old text gave the equation of the species flagged by SEISTHG (constants 0.00101, 0.003254, 0.518176 and 0.62921) as a live form of the V2 zones. Entry SEISTHG of `becset.f` sets its flag to false and returns (`canada/bc/becset.f:1660-1662`), and no other definition exists in the repository, so LSPPOK is always false and every species of the V2 zones has the NI form. The section describes the branch in one sentence and gives no equation or constants for it. About 98 percent that the branch is dead code in the compiled program (the numeric check links a stub with the same body).
- **TT: the end-of-cycle loop does not set XRHGRO and CON.** The loop that applies the random term and the weight takes XRHGRO and CON from the values that the last species of the loop of the periods left in the variables, and the CI-form statement (species 10) and the UT-form statements use them (`tt/regent.f:409-422`, `660-684`, `753`, `768-772`). About 85 percent that this is unintended; the numeric check reads the stale values from a dump.
- **TT: species 10 applies XRHGRO and CON twice.** The period statement is `H2 = H1 + HTGRL SCALE XRHGRO CON` and the end-of-cycle statement multiplies the increment by `XRHGRO CON` again (`tt/regent.f:552`, `753`). About 70 percent unintended.
- **TT: species 6 (AS) has the TT form but is processed in the first period only.** Line 407 skips the species 6 (and the UT and CI forms) for J of 2 or more, and the TT form has SCALE = KPER(1)/REGYR, so that the height at the end of the cycle of a species 6 record is the height after the first period (`tt/regent.f:387-395`, `407`). About 65 percent unintended.
- **SO: the equation of the species 27 (black oak, from CA) uses PCT of the species index.** SMHTGF selects the case with `SELECT CASE(I)` where I is the species, and the basal area in larger trees of the case 27 is `((100 - PCT(I))/100) BA`, so PCT is read at the subscript of the species and not of the record (`so/smhtgf.f:54`, `234`). About 95 percent unintended: CA, OC and WS calculate BAL in REGENT from the PCT of the record and pass it to SMHTGF (`ca/regent.f:179`, `oc/regent.f:203`, `ws/regent.f:302`), and only the copy in SO calculates it inside SMHTGF from the species index. The numeric check sets PCT(27) in the driver and reproduces the equation as coded for the species 27 of SO (28 records, 0 mismatches, largest 1.4E-15); the same port with the PCT of the record fails.
- **Chapman-Richards: the logarithm of the effective age is not guarded.** The effective age is `ALOG((1 - (C1/SI H)**(1/C4))/C2)/C3` without a test of the argument in BM (species WP), EC (WP), and SO (WP and RC) (`bm/smhtgf.f:97`, `ec/smhtgf.f:125`, `so/smhtgf.f:72`, `206`); EC for RC has the test and sets the age to 100 (`ec/smhtgf.f:159-164`). A height above the asymptote gives a negative argument and NaN under `-ffpe-trap`. About 80 percent that the test was omitted.
- **WS: unreachable test.** `NSPC.EQ.4 .OR. NSPC.EQ.23` is inside the CASE for the species 2, 3, 7, 13 and 22 of SMHTGF (`ws/smhtgf.f:124-125`), so it is never true. About 95 percent dead code.
- **BM: SMHTGF cases for the species 12 and 15 are not reached from REGENT.** The species 12 has POTHTG = SI/5 in REGENT, and the cases of SMHTGF for the species 12 and 15 are not called. About 85 percent dead code.
- **CR: POTHTG uses SITEAR unclamped and RELSI from the clamped site index.** SI is limited to SITEHI and, at or below SITELO, set to SITELO + 0.5, RELSI is calculated from this SI, and the numerator of POTHTG is SITEAR of the species (`cr/regent.f:207-217`). About 70 percent unintended; the section states both.
- **AF and SH equations of SO, CA and OC: scale of CR.** The crown ratio in percent is divided by 100 in SO and by 10 in CA and OC "as coded". About 80 percent unintended in CA and OC. The section states each variant as coded.
- **AK and the species 12 of NC average the two increments.** The old text did not say that $(HTGR + HTG_{L})/2$ is formed before the weight for all the species of AK, for the species 12 of NC, 23 and 50 of CA and OC, 4 and 23 of WS, and 17 of HI, OP, PN and WC. About 60 percent that the average was intended for all the species of AK.
- **RW: the weight is applied twice in HI, OP, PN and WC.** The species 17 has the average above, and the weight of the average is then XWT squared in the combination (already recorded in the diameter section for WC, PN and OP; HI has the same statements).

### From section 3: Mortality (MORTS and the distribution subroutines)

- In the SDI-based variants the distribution total is taken from the stand total only when the last tree processed has the density related rate (RIP equals RN); otherwise the sum of the background mortality is used (`SUMTRE`, `ca/morts.f`).
- MSBMRT uses FINT/10 for the end of cycle diameter, while NC uses FINT/5 in MORTS.
- `ak/morts.f` has the header "VWC" and AK calls CLMORTS but links the stub in `base/exclim.f`.
- The Prognosis-type Ra uses SQRT(D) and SQRT(BA); the form in Dixon (2002) section 7.3.1 was not compared.
- `ak/morts.f` multiplies WK2 by the pass number, which can exceed the trees per acre of a record (capped at PROB).

### From section 3: Mortality section (4.2.1.4) rewrite: tracker and open points

- **WC and PN: the rate above 0.999 becomes 0.001.** The old text said that the rate is not more than 0.999. The statement is `IF((1.0-RIP).LT.0.001) RIP=0.001` (`vwc/morts.f:427`), which sets a rate of more than 0.999 to 0.001, so the record almost does not die. OP does not have the statement. About 90 percent that 0.999 was intended; the text describes the code, and the comparison with the compiled routine reproduced the reset 319 times.
- **Stale species index in the size cap of AK, WC, PN and OP.** The bark ratio of the statement of G of the size cap is `BRATIO(IS,D,HT(I))` with IS the species of the last tree record of the list, left by the first loop of MORTS; the other files use ISPC or the species of the record (`ak/morts.f:345`, `vwc/morts.f:432`, `op/morts.f:481`, `ie/morts.f:324`). The effect is small (only the condition D + G of the size cap, for trees near the limit). About 90 percent that it is unintended. The numeric comparison failed on five records of one stand until the quirk was added to the port.
- **TT: SUMTRE and the distribution.** SUMTRE is taken from the last tree record processed (`IF(RIP .EQ. RN)`); in TT the same variable holds the Prognosis-type rate of PP, so SUMTRE is 0 when PP is the last species of the list, and TTMRT then takes the sum of the per-record rates of all the species, which includes the PP records, as the total to distribute (`tt/morts.f:679-684`, `tt/ttmrt.f`). The distribution subroutines (all variants) set WK2 to 0 for every record before they distribute, so the per-record values of the species of the Prognosis-type model are replaced. About 75 percent that this is as intended; the effect depends on the stand.
- **ON: TPHMAX and the exhausted record.** TPHMAX is 35000 x HAtoACR (86,485), and MORTS compares it with trees per acre (`canada/on/morts.f:185`, `413`, `425`), so the limit of 35,000 trees per acre of the other variants is 86,485 in ON (about 70 percent that the conversion was not intended). In VARMRT of ON, a record that is killed completely gets TEMWK2 = PROB, and in the other files PROB - WK2, so the record can receive more than its trees when it was partly killed in an earlier pass (`canada/on/varmrt.f`; about 75 percent unintended; the numeric comparison runs the real routine).

### From section 3: Crown ratio change and crown width (CROWN, GEMCR, CWIDTH, CWCALC)

- UPDATE runs before CROWN, so HT is already the end-of-cycle height in CROWN. CRMAX (HT + HTG in numerator and denominator) and the crown length equations (HF = HT + HTG) add HTG to a height that already includes it. KT backdates with H = H - HTG, which is consistent with the updated height.
- `oc/crown.f` and `op/crown.f`: the minimum of 10 and the replacement by CRMAX are inside IF((.NOT. LORGANON) .AND. (IORG(I) .NE. 1)), which is false for every tree when LORGANON is true, so non-ORGANON trees also lose the minimum of 10 in an ORGANON run.
- `canada/on/crown.f` reads the CRNMULT activity without assigning ISPCC = INT(PRM(1)).
- CRNMLT, DLOW, DHI and ICFLG are local arrays set by DATA statements; they are not reset between stands in a multi-stand run (not tested).
- The Weibull branch comments in several files say 3 inches ("DBH LESS THAN 3.0 IN ARE DUBBED HERE"), but the test is DBH less than 1.0 at the start of the projection only.
- `vie/cwcalc.f`: in the Bechtold model 2 equations with a D squared term (for example 01702), the branch for D below MIND uses D*D, not MIND*MIND.
- `vie/cwcalc.f`: equation 07 (Moeur) is coded but is not assigned to any species.
- `common/CWDCOM.F77`: the comment for the user equation omits the multiplication of the second term.

### From section 3: Record tripling and fertilizer (Chapter 4.3)

- `base/triple.f`: FOLI_BIO, ABVGRD_CARB, MERCH_CARB, CUBSAW_CARB, FOLI_CARB and CARB_FRAC are assigned at index ITRN, not ITFN, so the two new records do not receive them (about 80% a latent bug).
- `fire/base/fmtrip.f` is called for the 0.6 weight with the third record's index and overwrites FMPROB of that record (about 70% harmless because FMMAIN/FMSDIT reset FMPROB).
- `common/CONTRL.F77` lines 277-279 describe tripling as "ICYC 2 or less and ITRN 450 or less" (stale); the header of `base/ffert.f` says it is called by TREGRO (it is called by GRINCR).
- FFERT: the habitat warning (ICL5 not 520 or 530) fires for nearly every stand; the 5-year-cycle warning fires when IFLEN is not 10 even if the whole cycle is covered; the species test (RELDSP(3)+RELDSP(4))/RELDEN is an index test with no RELDEN guard and is DF and GF only in IE; OPDONE is skipped when IACTK < 0.

### From section 3: Stand density, CCF, SDI and relative density (Chapter 4.9)

- `base/dense.f` comments (lines 8, 10, 221) call the CCF sums "relative density".
- Dixon (2002) equation 7.3.2.2.1 gives SDImax = BAmax / 0.54542. `vbase/sdical.f:206-208` computes `XMAX = BAMAX/(0.5454154*TEM)` with `TEM = PMSDIU/100`, so the code also divides by the PMSDIU proportion (0.85 by default). The inverse, `BAMAX = XMAX*0.5454154*PMSDIU`, is at line 204.
- Dixon (2002) section 7.1.2 states that recent mortality records enter the backdated density with PROB scaled by the period ratio. `base/dense.f` sums only records listed in ISCT/IND1 (live records) and loads WK3 for records IREC2 to MAXTRE without summing them. Where recent mortality enters the density sums was not traced.
- `DR016` in `base/dense.f:185,251` sums only records with D at or above DBHSDI in the numerator but divides by TPROB, which includes all records. DBHSDI is set to 0 in every `grinit.f` and no keyword or restart array sets it (grep of `.f` and `.F77`), although `CONTRL.F77` describes it as a user breakpoint.
- LFIXSD is set in `base/sdichk.f:102` and `metric/base/sdichk.f:108` and is otherwise only saved in `pg/putstd.f:391` and restored in `pg/getstd.f:386`; the `VARCOM.F77` description is blank.
- The header of `vbase/sdical.f` lists the DGF callers as CR, EM, IE, TT, UT and WS; `CALL SDICAL` is also in `dgf.f` of AK, CA, HI, NC, OC, OP, PN, WC and (a second call) WS.
- `vbase/sdical.f` uses 0.0054542 for basal area (lines 123, 143) while DENSE and PTBAL use 0.005454154; EC, HI, OP, PN and WC SITSET set BAMAX with 0.54542.
- SITSET sets BAMAX from BAMAXA (CI, EM, IE, KT) or from SDIDEF (EC, HI, OP, PN, WC) while LBAMAX is false; SDICAL then replaces it from SDIMAX each time it is called. In `vbase/sdical.f:204` PMSDIU is still a percent when DGF calls SDICAL before SDICHK converts it (`base/sdichk.f:51-52`); no reader of the variable BAMAX was found between those calls (readers: MORTS files, `ci/crown.f:219`, `tt/crown.f:181`; text search of `.f` and `.F77` only).
- CCFCAL forms without the 0.001 floor at D of 0.1 or less: KT (all species), EM species 5, IE species 1 to 12, 14 and 23, CI species 1 to 10 and 18, EC species 11, 13 to 15, 17 to 30 and 32 (linear form). TT species 10 keeps the power curve at D of 0.1 or less while TT species 15 and 18 return 0.001. `ls/ccfcal.f` ignores MODE; `bm/ccfcal.f` returns CRWDTH = 0 in MODE 2 (code commented out); `ca/ccfcal.f` computes CCFT from the R5 crown width in every forest, including those whose CRWDTH comes from R6CRWD.
- In DENSE the PCT array comes from the first (backdated) pass while PTBAL and WK5 come from the second pass, so during calibration PCT and PTBALT refer to different diameters.
- `base/dense.f` backdating: records with G above D are excluded from BAGR in the first loop (line 105) but are set to G = D in the second loop (line 124).

### From section 4: Volume (items found on 2026-12-17)

- `vbase/initre.f:6457` and `6497`: the FIAVBC echo of the species prints `KARD(2)`, but the species is read from field 3 (`SPDECD(3,...)`); field 2 is disabled.
- `fiavbc/nvb_region_check.f:19-21`: when ECOREG is blank (its value at the start, `ie/grinit.f:71`), SCAN returns 0 and the statement `ECOREG(I:I) = '0'` uses the substring (0:0), which is out of range. SITSET calls the routine whenever FIAVBC is active (for example `ie/sitset.f:126`). The build has no bounds checking flag; in COMMON /PLTCHR/ the character variable before ECOREG is DBCN (`common/PLOT.F77:31`), so the write may change the last character of DBCN. About 90% that the substring is out of range; the effect depends on the compiler.
- `organon/vols.f:352`: `CUBSAW_CARB = 0` has no index, so for every tree in OC and OP with FIAVBC the whole array is set to 0 before CUBSAW_CARB(I) of that tree is set; only the last tree keeps its value (`ie/vols.f:219` has the index). About 90%.
- `organon/vols.f`: with FIAVBC, OC and OP do not store the sawlog cubic volume of NATCRS in SCFV (`ie/vols.f:200-201` has no counterpart), so the sawlog cubic volume is not reported in OC and OP.
- `ie/vols.f:294`, `326-331`: with FIAVBC the cubic foot defect of the tree record, which BASDAM sets from damage codes 25 and 26 (`base/basdam.f:45-50`), still reduces MCFV in the 20 variants that compile `ie/vols.f` (the pulpwood part in CS, LS, NE and SN, `ie/vols.f:319-325`). Dixon (2002, section 5.3.1.3, p. 104) says that defect from damage and severity codes cannot be applied to cubic foot volume when FIAVBC is used, and `organon/vols.f:445` skips it. About 80%.
- `vbase/cuts.f:1669`, `1671`: the cubic volume passed to ECHARV is SCFV(I) or MCFV(I), where I is the loop index and IT = IND2(I) is the record (`cuts.f:1600-1601`); the other statements of the loop use IT. About 85% that this passes the volume of another record to the economics extension.
- BC and ON: `vbase/cuts.f` computes CMCUT, SCCUT, WK5 and WK7 from MCFV and SCFV (`cuts.f:1395`, `1397`, `1689-1690`), which no file in the BC or ON source lists sets; their VOLS store the merchantable volume in WK1 (`canada/bc/vols.f:167`, `canada/on/vols.f:164`). The merchantable and sawlog cubic removals and the MINHARV merchantable cubic minimum in BC and ON therefore do not use the tree volumes. `canada/on/cuts.f`, which uses WK1, is not in the ON source list. About 85%.

### From section 6: Stop and restart and the FVS API (items found on 2026-12-18)

- `base/version.f90`: `fvsGetVersion` and `fvsGetBuildInfo` are module procedures of FVSVERSION without `BIND(C)`, so a gfortran build exports them as `__fvsversion_MOD_fvsgetversion` and `__fvsversion_MOD_fvsgetbuildinfo` (checked with `nm -D` on FVSie.so). The module comments say they can be called from R and C/ctypes, but rFVS 2026.12.04 `fvsGetVersion()` fails with "not available for .Fortran()" (tested). About 90 percent a bug for gfortran builds; an Intel Windows build was not checked. A search of USDAForestService/ForestVegetationSimulator (December 2026) shows that its `base/version.f90` now uses `BIND(C)` so that the routines are exported as `fvsgetversion_` and `fvsgetbuildinfo_`; the fix is not yet in this repository.
- rFVS help (not FVS code): `fvsRun` says `stopPointYear` is ignored for code 7, and `fvsGetTreeAttrs` lists `ptbal`; the code applies the year to code 7 and the API name is `ptbalt`, so `fvsGetTreeAttrs("ptbal")` returns no column without a warning.

### From section 7: ORGANON-FVS variants (Chapter 9)

The items were moved here on 2026-12-18 without changes to their wording, by the subsection they came from; the last two items are new.

From "Chapter 9 (ORGANON-FVS variants) findings":

- `op/orgspc.f` header says "SOUTHWEST OREGON MODEL TYPE" (copied from OC); the mapping is the 11-species one.
- BHAGE is `STAGE - 6` in CRATET but `STAGE - 5` in DGDRIV.

From "ORGANON height calibration (OC and OP, section 3.6.2.3)":

- `common/ORGANON.F77:54` describes ACALIB as "DIAM/HEIGHT/CROWN RECESSION" values; the code uses ACALIB(1,*) for height, ACALIB(2,*) for the crown calibration and ACALIB(3,*) for diameter growth (`organon/execute2.f:232-234`, `oc/grinit.f:356-358`).
- Model type 1 has two HDPAR arrays: A_HD_SWO (`organon/start2.f:259`) is used in PREPARE and in the diameter growth calibration, and HD_SWO (`organon/htgrowth.f:773`) is used in minor-species height growth (`organon/htgrowth.f:223-224`) and in INGRO_FILL (`organon/execute2.f:1202`). Their coefficients differ (for example the first coefficient of group 1, DF, is 7.153156143 in A_HD_SWO and 7.133682298 in HD_SWO, `htgrowth.f:774`), so the same tree gets different heights from the two routines. Whether this is intended was not determined.
- HD40_NWO and HD40_SMC (`organon/start2.f:955-958`, `980-983`) have identical coefficients, and the model type 2 and 3 selection rules in HDCALIB and PRDHT are the same.

From "ORGANON crown ratio dubbing (OC and OP, section 3.6.2.3)":

- In CROWGRO, the crown calibration multiplier CALIB(2, g) is applied only for model type 2 (`organon/crngrow.f:73,100`); for model types 1 and 3 the crown recession ignores the crown calibration (`crngrow.f:69,77,95,105`), whereas PRDCR applies it when it dubs (`organon/start2.f:447`). Whether the omission for types 1 and 3 is intended was not determined.
- Model type 1 uses A_HCB_SWO (`organon/start2.f:454`) for dubbing and calibration and HCB_SWO (`organon/crngrow.f:155`) for crown recession; their coefficients were not compared.

From "ORGANON PREPARE: EDIT checks":

- CRATET sets BHAGE = STAGE - 6 for an even-aged stand (`oc/cratet.f:259-260`), so STAGE of 6 or less gives code 6. Its report treats codes 6, 7, 8, 9 and 11 as "ERROR IGNORED" (`oc/cratet.f:289-311`), but only in the DEBUG report and after EDIT has already returned, so PREPARE still does not run for those codes.

From "ORGANON DGCALIB: open points":

- CRATET sets RADGRO = DG / 2 from the DG field as read (`oc/cratet.f:237`, `op/cratet.f:226`), before it converts the field to a diameter increment when IDG is 1 or 3 (`oc/cratet.f:482-493`; the field holds a diameter for these codes, `base/intree.f:536`). For IDG 1 and 3 PREPARE therefore receives half of a diameter as the radial growth, and RAD is true for any record with a diameter in the field. Reading the code, this is a defect with a probability of about 85 percent; it was not tested by a run.
- DGCALIB does not scale RADGRO to the length of the measurement period and treats it as the growth of 5 years (`organon/diamcal.f:66`, `135`). Whether the DG field is meant to be a 5-year value in the ORGANON-FVS variants was not found in the source.
- The RAP checks of EDIT are documented. The ORGANON .INP file sets IMODTY from the field OVER (column 60) without a check of the value (`vorganon/org_intree.f:136`), so a value of 4 (RAP), or of 5 to 9, is possible with an .INP file; PREPARE is not called for such a stand, and EDIT_RUN of EXECUTE would apply its own check. This was not run.
- In CKAGE_EDIT for RAP, GEAGE is set only for species group 1, but the records of groups 1 to 3 (IB = 3) are tested against IDXAGE = 30 (`organon/prepare.f:647-661`), so the test of a group 2 or 3 record uses a stale or undefined GEAGE. This follows from the code; its effect on SWARNING(7) was not tested, and RAP is not selectable in OC or OP.

From "ORGANON first cycle and restart: open points":

- Restart from stop point 7 aborts with a floating point exception (SIGFPE) in both OC and AK, so the stop point 7 restart is not usable in the two variants tested. Test: `FVSoc --keywordfile=oct01.key --stoppoint=7,1990,o.stop`, then `FVSoc --restart=o.stop`; the same with `FVSak` and `akt01.key`. The backtrace in OC is `dubscr` (ispc=0, d=0, h=0, `ca/dubscr.f:84`, HDR = (H*12)/D), called from `crown.f:484` in the loop over the dead tree records (IREC2 to MAXTRE), called from `CRATET`. The cause was not traced; the empty values suggest the dead tree records are not restored, which was not checked. The floating point exception comes from the trap flags of `bin/makefile`.
- CRATET sets BHAGE = STAGE - 6 (`oc/cratet.f:260`) and DGDRIV sets BHAGE = STAGE - 5 (`oc/dgdriv.f:197`) for the same stand age in the first cycle. No comment explains the difference.

From "ORGANON .INP file: open points":

- The second maximum stand density index of the file is stored in SDIDEF(15) in OP, but SITSET reads SDIDEF(19) for RVARS(5) (`vorganon/org_intree.f:125`, `op/sitset.f:327`). The comment of the file reader names the value "PP MAX SDI". Whether this is intended was not found.
- The comment in SITSET says that an age of 0 sets the stand to even-aged; the code sets INDS(4) to 0 (uneven-aged) (`oc/sitset.f:311-321`).

From "ORGANON FVS-side hooks (batch B1): open points":

- The MORTMULT keyword multiplier is not applied to the ORGANON mortality: the ORGANON branch of MORTS jumps over the statement that applies it (`oc/morts.f:498-505`, `535-543`; the same in `op/morts.f:332-337`, `458-477`). The comment of `op/morts.f` says "apply user adjustments". Whether this is intended was not found.
- The ORGANON mortality WK2 = MORTEXP x FINT/5 is not limited to PROB in MORTS (the variable WKI is, but WK2 is stored); UPDATE limits the deduction to PROB (`base/update.f:72-74`). The size cap loop and the FIXMORT code between MORTS and UPDATE read WK2 unlimited. For FINT of 5 the value is at most the ORGANON mortality; for a longer cycle it can exceed PROB.
- When FVS record tripling is on, the ORGANON branch of DGDRIV (FRM = 1, OLDRN = 0) is skipped (`oc/dgdriv.f:540`), and the tripling error factors of FVS apply to the ORGANON growth of the valid trees. ORGANON's own tripling flag INDS(5) is separate and is never set (see the section on tripling). Whether the FVS tripling of valid ORGANON trees is intended was not found.
- EXECUTE returns DBH2, HT2OR, EXPAN2, SCR2B, CRCHNG and SCRCHNG, and no statement of base, vbase, OC, OP, fire OC, fire OP or volume reads them.

From "ORGANON growth-cycle checks (batch B2): open points":

- An even-aged stand with a stand age of 5 or less aborts in OC with a floating point exception: EDIT_RUN returns the stand error 6 (BHAGE = STAGE - 5 is 0 or less), EXECUTE returns without growth, DGRO is still 0, and `ALOG` of 0 at `oc/dgdriv.f:448` stops the program under the trap flags of `bin/makefile`. Run: the OC test stand with the age field of STDINFO set to 4 (stand age 4). CRATET reports the corresponding PREPARE error as "ERROR IGNORED" and goes on. Without the trap the logarithm of 0 is negative infinity and is set to -9.21. The same code is in `op/dgdriv.f`; OP was not run.
- DGDRIV does not test IERROR after EXECUTE; after any EDIT_RUN error the arrays DGRO, HGRO, MORTEXP and CR2 are stale (the previous cycle's values, or 0 in the first cycle). The error list is printed only with DEBUG, and the warnings only together with an error.
- The EDIT_RUN stand errors 5 (no basal area in the major groups with trees per acre above 0) and 1 (more than 2000 records) can be reached by thinning all the trees of the major groups or by regeneration; they were not run.
- The growth routines use `whphg.f` (SITEF_C with a real h_1) and PREPARE uses SITEF_C_EDIT in `start2.f` (h_1 = INT(1.3 + w psi / 2)), so the Flewelling western hemlock top height differs between the calibration and the growth. The size of the difference was not measured.
- EXECUTE sets SWARNING(7) for an even-aged stand with BHAGE above 500 or 120 (`organon/execute2.f:407-419`), where EDIT_RUN sets SWARNING(8) for the same condition.

From "ORGANON height growth (batch B3): open points":

- CON_RASI is called with SITE_1, and it adds 4.5 to its argument, which is named SI_1 (`organon/execute2.f:306`, `organon/statsorg.f:130-135`). SI_1 is SITE_1 - 4.5 elsewhere (`execute2.f:322`), so the red alder site index RASI = 9.73 + 0.64516 (SITE_1 + 4.5) is 2.9 feet (0.64516 x 4.5) higher than 9.73 + 0.64516 SITE_1. Probability that the 4.5 is counted twice by mistake: about 60 percent; the intent was not found.
- YST (YT in HG_THIN and DG_THIN): the comment of DGDRIV calls it the years that have passed since the last thinning, but DGDRIV assigns 5 (CYCLG - 1), a time of the projection (`oc/dgdriv.f:308-322`, `op/dgdriv.f:302-316`), and DG_THIN and HG_THIN subtract it from 5 CYCLG. In the first cycle after a thinning is detected the exponent has 5 years, not 0. The standalone ORGANON test `YST(1) = 5 CYCLG` (a thinning in the current cycle, `execute2.f:185`, `582`) is never true in OC and OP. Whether the one-cycle offset is intended was not found. The Rmd text of the diameter growth section said "years since the thinning"; it was corrected in this batch.
- In SWO, HS_HG returns GEAGE = 500 exactly, and PHTGRO = 0, when the height of the tree is at or above the maximum of the curve (run: SI = 120, HT = 300), and HTGRO1 and CKAGE count a tree as old only for GEAGE above 500 (`htgrowth.f:283-286`, `171`; `execute2.f:1087`). Those trees are not counted for SWARNING(7) in SWO, whereas B_HG for NWO and SMC has no cap on the age and returns an age above its limit of 120 for such a tree (620 for SITE_1 = 124.5 and HT = 300), which is counted. Probability that the SWO test was meant to be `.GE.`: about 50 percent.
- LIMIT: the source gives no purpose. The branch that changes species 263 to 15 for SWO is not reached, because western hemlock is a minor group in SWO and HTGRO1 is not called for it. The red alder coefficients (A_1 = -1.59138564, A_2 = 0.496705997) are used only in RAP, where red alder is group 1 (`htgrowth.f:694`, `712-715`).
- HG_FERT limits the exponent to -86 (comment dated 7/12/22) and DG_FERT does not (`htgrowth.f:943-950`, `organon/diagro.f:662`). PN is 0 in OC and OP, so neither is reached.
- HG_SMC holds a commented array for western hemlock from Hann, Marshall and Hanus (2003), in which P_2, P_3 and P_5 differ from the compiled array (`htgrowth.f:553-568`). HG_RAP holds a commented array for red alder (weighted central PAI procedure) that differs from the compiled one (weighted summation procedure) (`htgrowth.f:646-665`).

From "ORGANON crown growth and crown closure (batch B4): open points":

- MAXPAR(5, 3) of MAXHCB_SWO, incense-cedar, is -0.002612590 (`organon/crngrow.f:1373`), the same digits as the HCBPAR(5, 3) value of incense-cedar in HCB_SWO (`crngrow.f:197`); every other group has a value between -0.9 and -2.5. With -0.0026 the maximum ratio of the height to the crown base is about 0.75 for any CCFL, whereas a value near -1 gives 0.89 at CCFL = 100 and 0.94 at CCFL = 200. Probability that this is a copy error: about 65 percent. The effect is that the crown ratio of incense-cedar in OC cannot go below about 0.25 through the crown recession limit.
- LCWPAR(g, 3) of Pacific dogwood and willow is 1.161440 in LCW_SWO (`crngrow.f:728-730`) and 1.61440 in LCW_NWO, LCW_SMC and LCW_RAP (`crngrow.f:776`, `822`, `864`), and the comments of all four say that these groups take the values of giant chinquapin, which is 1.161440 (`crngrow.f:691-709`, `751-760`, `797-808`, `845-851`). Probability that the 1.61440 is a typing error: about 50 percent. The difference changes the largest crown width of Pacific dogwood and willow in OP, and so their crown closure, but not the crown recession.
- EXECUTE calculates CCMAX (`organon/execute2.f:341-353`) and no statement reads it. Subroutine CROWN_CLOSURE (`execute2.f:1100-1150`) is called by no statement in the organon, oc, op, vorganon, base or vbase directories (facts orgw-nocall-*).
- The crown closure profile that CROWGRO calculates at the end of the cycle (`crngrow.f:149-150`) is not used by EXECUTE (CC2 is local), and the event monitor values OCC2 and OAHT2 are those of the start of the cycle (`execute2.f:357-363`).

From "ORGANON mortality (batch B5): open points":

- RAMORT sets the logit of all red alder records to 1000 when RATPAN1 or RATPAN2 is 0 or less (`organon/mortality.f:374-382`). RABAN(a) = -26.1467 + 5.31482 a - 0.037466 a^2 is 0 or less only for ages of about 135 years and more, and EXECUTE limits RAAGE to 55 before the call, so the branch is not reached in OC and OP (probability: about 97 percent). If it were reached, EXP(-1000) in single precision would stop the program under the trap flags of `bin/makefile`, which include underflow.
- SQMDM = EXP(A1 - A2 LOG(STN)) is calculated in MORTAL_RUN and no statement uses it (`mortality.f:77`).
- MORTAL_RUN does not limit the proportion of dying trees (the caps of 0.5 and 1.0 are absent), whereas DGCALIB limits the proportion of the previous 5 years to 0.5 (`organon/diamcal.f:151-158`; its MORTAL is at `264-306`).
- In the first cycle, POST and MGEXP add the removed trees to the stand totals (`mortality.f:67-70`), but DGDRIV sets MGEXP to 0 and POST is true only when YST(1) = 5 CYCLG, which is never so in OC and OP (see the section on the checks of the projection cycle).

From "ORGANON RAP routines (batch B6): open points":

- A_HCB_RAP (PREPARE) and HCB_RAP (growth) calculate the site index of western hemlock differently: A_HCB_RAP subtracts 4.5 feet from 0.480 + 1.110 (SI_2 + 4.5), and HCB_RAP does not (`organon/start2.f:598`, `organon/crngrow.f:432`). WHHLB_SI_UC_EDIT (PREPARE) and WHHLB_SI_UC_RUN (growth) have different coefficients, 0.36979789 and 0.00042264 against 0.326480904 and 0.000400268678 (`start2.f:705`, `htgrowth.f:403`); the wood quality copy has the growth values (`woodqual.f:206`). The red alder plantation model was therefore calibrated with a different density correction than the one it grows with, if it were run.
- CKAGE calculates GEAGE for the group 1 of RAP only (`organon/execute2.f:1072-1085`), so for the groups 2 and 3 it uses the value of the previous record, and for a first record of those groups it uses an uninitialized value. The test `GEAGE .GT. IDXAGE` is then true or false for those records by chance. Not reached.
- The search of the additive term KR1 in MORTAL_RUN and RAMORT adds steps of 10 / 10^j, down to 0.000001, to a single precision variable. At KR1 of 32 or more the step 0.000001 is smaller than half the spacing of the numbers (3.8e-6), so KR1 + NK is KR1 and the loop never ends if the condition has not changed. Observed with VERSION = 4, where the power 0.2 flattens the response: 10 of 150 random dense RAP stands never ended (the Python port gave KR1 = 37.75 for one of them) and 25 more needed KR1 of 12 or more. For SWO, NWO and SMC, 700 random stands gave a largest KR1 of 25.96 and no loop that did not end; the same limit applies to them for a stand denser than those.

From "ORGANON OSU volume (batch B7): open points":

- With ORGVOLS active, a run of FVSop (NWO, Douglas-fir record of 4 inches and 30 feet) stops with SIGFPE in SCRIB_VOL, `organon/voleqns.f:844`: NWO_TAPER does not divide A_3 by 100 (`voleqns.f:1063-1087`), SWO_TAPER does (`voleqns.f:1032-1062`), and the Douglas-fir values of the two arrays are the same (-6.13100423). EXP(A_3 (HABH/DOB)^2) is about EXP(-249) and underflows in single precision, which the trap flags of `bin/makefile` stop. Probability that the missing division is a mistake: about 80 percent. OP therefore cannot run the OSU volume equations with those flags for trees with (HT - 4.5)/DBH above about 3.8.
- A run of FVSoc (SWO) with ORGVOLS and a western hemlock record stops with SIGFPE in EDIT_VOL (`organon/orgvol.f:151`): B_0 is set for species 263 only when VERS is 2 or more (`orgvol.f:138-140`), so B_0 is undefined for western hemlock in SWO. A run without the western hemlock record completed. The same variable has the same defect in the warning TWARNING for every call of VOLCAL for western hemlock in SWO.
- VOLS does not set BBFV before VOLCAL, and VOLCAL returns without setting the board foot volume when an error flag is set (a tree of 4.5 feet or less, DBH of 0.09 inch or less, or a species that is not in the list); BFV(I) then takes the value that BBFV had after the previous call (`organon/vols.f:178-190`, `277`; `organon/orgvol.f:35-38`). Probability: about 90 percent; not run.
- RAP_CCFV reads the arrays CCVPAR and CMVPAR (3 rows, Douglas-fir, western hemlock and western redcedar) with SPGRP, the group of RAP (2 to 4), and not with ISPGRP = SPGRP - 1, which it calculates and does not use (`voleqns.f:506-520`). Douglas-fir therefore uses the row of western hemlock, western hemlock the row of western redcedar, and western redcedar a row beyond the arrays. The driver reproduced the shift (the Python port with the same indexing matched the Fortran). RAP_TAPER and the other RAP arrays use ISPGRP. The RAP volume routines run only in OC with IMODTY set to 4 by the .INP field OVER and ORGVOLS.
- The SVTBL array has 80 values, and LOGVOL reads SVTBL(INT(DI)) for the diameter inside bark at the top of a log; a diameter of 81 inches or more, or a diameter below 1 inch, reads outside the array (`voleqns.f:995-1030`). A diameter below 1 inch cannot occur for the logs of LOGTD of 2 inches or more; a diameter of 81 inches or more can occur for a tree of more than 80 inches. Not run.
- VOLS sets the total cubic volume CFV and the merchantable cubic volume MCFV to the same value, the cubic volume to the top diameter CFTD, and SCFV to 0, and skips the FVS adjustments for defect and the merchantability limits of the VOLUME and BFVOLUME keywords (`organon/vols.f:274-285`).

From "ORGANON keywords, output and stored state (batch B8): open points":

- A keyword block without END does not end. ORIN reads the rest of the keyword file (ECHOSUM, PROCESS and STOP in the test) as keywords of the block, and at the end of the file KEYRDR returns code 2; ORIN calls ERRGRO for message 2 and message 6 and branches back to read again (`vorganon/orin.f:77-80`). A run of FVSoc stayed at about 99 percent of a processor for 2 minutes, a second run was stopped by `timeout` after 6 seconds, and a debugger showed the stack in ERRGRO(.TRUE., 6) and in the file closing of FVSSETRTNCODE. INITRE handles the same case with `IF (IRTNCD.NE.0) RETURN` after the message (`vbase/initre.f:145-153`). Probability that the missing return in ORIN is unintended: about 95 percent; not run with FVSop (the ORIN source is the same).
- The two crown statements at `oc/crown.f:385-387` and `429-431` (`op/crown.f:383-385` and `426-428`) have the condition `(.NOT. LORGANON) .AND. (IORG(I) .NE. 1)` and the comment "DON'T DO THIS NEXT STATEMENT FOR ORGANON TREES". ORGANON trees reach them (the branch `GO TO 41` of `oc/crown.f:287` goes to a label before them) but fail the test of IORG(I); trees of species that ORGANON does not handle fail the test of LORGANON when it is true. The statements are therefore executed only when LORGANON is false, and with ORGANON on, the FVS rule that sets a crown ratio below 10 percent is applied to no tree, including the FVS species. Probability that the condition does not do what the comment intends (the comment names only the ORGANON trees): about 50 percent; the logic itself is certain (about 97 percent).
- ORGVOLS can only turn the OSU volume equations on: a value below 1 leaves LORGVOLS as it is (`vorganon/orin.f:265-269`). Because GRINIT sets it to false, `ORGVOLS 0` has no effect in the block. Probability that a reset was intended: about 30 percent.
- ORIN limits CFSH and LOGSH only above (4.49), and CFTDHW, LOGTA, LOGLL and LOGML not at all; a test with LOGSH = -1.0 printed -1.0 in the ORGTAB table. VOLCAL replaces values of 0 or less with its defaults (see the volume specifications table), so ORGTAB can show a value that the volume code does not use.
- ORGTAB writes the ORGANON parameter table whenever the stand has tree records, also with ORGOFF and also for a stand without valid ORGANON trees (`oc/cratet.f:930-952`); a run with ORGOFF printed the full table with calibration ratios. The edition text 9.1 is in the FORMAT statements, and the three GET_ORG*_EDITION routines that return 9.1 are not called, so a change of the edition in one place does not reach the other.
- The comment of `vorganon/orin.f:436` numbers ORGOFF as option 8, while the table (seven entries) and the computed GO TO number it 7 (the label is 700). No effect.
- `base/exorganon.f:16` declares ENTRY ORIN(DEBUG,LKECHO) with two arguments, while `vorganon/orin.f:1` has three (DEBUG, LKECHO, LNOTRE) and INITRE calls it with three. In the variants without ORGANON the call is not reached (SELECT CASE on VARACD in `vbase/initre.f:6199-6215`), so no run is affected; probability of no effect: about 90 percent.
- The values of ORG%CC and ORGAHT lag by one cycle: the value seen in cycle k is the one EXECUTE calculated at the start of cycle k-1, and both are 0 in the first cycle (DEBUG run: 0, 2.06 percent and 2.47 percent, and 0, 54.98 and 62.95 feet, for the cycles of 1990, 1995 and 2000; the summary table top heights were 55 feet in 1990 and 63 feet in 1995). An event condition that tests these variables sees the stand five years earlier. Probability that this is the intended definition: about 60 percent; no documentation of the variables states the timing.
- VARPUT and VARGET store 278,083 integers, 62,150 reals and 3 logicals per stop point. The three wood quality arrays BRHT, BRDIA and JCORE are 240,000 of the integers (86 percent), and they are not used because INDS(10) is never 1 (batch B9). Memory and file size observation only.
- `organon/orgfert.f` is in no source list and has the suffix .f, but it is not Fortran source (it begins with plain text). A build that took every `.f` file of `organon/` would fail on it; no makefile or CMake file in the repository does (the source lists are explicit). Probability that nothing includes it: about 97 percent.

From "Wood quality and pruning code (batch B9): open points":

- `organon/woodqual.f:149-194` (SPGROUP_WOOD), model type 4: the loop `DO J = 1, 11` reads SCODE3, which has 7 elements (`SCODE3(7)`), so a species that is not among the first 7 codes reads past the array. Probability that this is a defect of the source: about 95 percent; it has no effect because the routine is never called.
- The header comment of WQ_CALC says that tree and whorl data of a cut tree are written to a wood quality output file; neither `woodq2.f` nor `woodqual.f` has a WRITE or OPEN statement (`orgx-no-write-woodq`). The output is therefore not part of the FVS-ORGANON port. Observation only.
- WHHLB_SI_UC_WOOD has the coefficients of WHHLB_SI_UC_RUN (0.326480904 and 0.000400268678, `organon/htgrowth.f:403`), and WHHLB_SI_UC_EDIT has other coefficients (0.36979789 and 0.00042264, `organon/start2.f:705`); the difference is recorded under batch B6. The routine is in the unused code.
- The ORGANON common block and the stored state carry the unused arrays (batch B8 table of stored values: 240,000 integers for the wood quality arrays, 30,000 reals and 8,000 integers for the pruning arrays), so every stop point and restart file includes about 0.3 million values that no run uses.

New on 2026-12-18 (found while checking section 7):

- A run that stops and stores (`--stoppoint=code,year,file`, or the same without a file) ends with FVS19 at the first later stand that does not reach the stop point: PRTEXM fails to read the sample tree scratch file (`vbase/prtexm.f:70-144`, message "INCORRECT RECORD TYPE OR END OF DATA FOUND WHILE READING SAMPLE TREE SCRATCH FILE"), the program ends with return code 40, and the stands after it are not run. Reproduced with FVSoc (`tests/FVSoc/oct01.key`, stop points 1 and 2, year 1990; the fourth stand has an inventory year of 1993) and FVSie (the rFVS test stand with the second stand moved to 1993; also with a bare-ground second stand). A run in which every stand stops, or in which the stand that does not stop comes first, ends normally. Probability that this is a defect of the stop logic (the scratch file of the stopped stand is not reset): about 80 percent; the statement at fault was not traced.
- Restart from stop point 7 aborts with SIGFPE in DUBSCR, called from the dead-record loop of CROWN in CRATET, also in IE (reproduced 2026-12-18 with FVSie and the rFVS test stand; the item from "ORGANON first cycle and restart" above records OC and AK). PUTSTD and GETSTD write and read the tree arrays only for the records 1 to ITRN (`pg/putstd.f:282-355`, `pg/getstd.f:277-350`), but store and restore IREC2 (`putstd.f:192`, `getstd.f:194`), so after a restart the dead records IREC2 to MAXTRE would have zero diameters, which matches the D = 0 of the backtrace. Probability that this is the cause: about 75 percent; not traced to the statement. The stop without store of rFVS (`fvsRun(7, 0)`) does not use these files.

### From section 8: Regeneration establishment (Chapter 10)

The items were moved here on 2026-12-18 without changes to their wording, by the subsection they came from.

From "Regeneration record allocation (section 10.11)":

- The keyword PASSALL sets the variable CONFID (`estb/esin.f:556-557`), which is copied to PASMAX; the names do not match the meaning ("maximum number of excess trees passed per plot per species").
- The number of records of excess trees uses the constant 5.0 (`estb/estab.f:1289`), not PASMAX, so PASMAX only limits the trees per acre of those records.
- The shade adjustment of planted trees replaced an earlier formula that is still commented out (`estab.f:1004-1009`).

From "Regeneration chapter: open points":

- **CLAUESTB adds NATURAL activities, not PLANT.** The comment says "ADD PLANT ACTIVITIES, CODE IS 430" and the code calls `OPADD` with the code 431 (`clim/base/clauestb.f:221`, `232`); 430 is PLANT and 431 is NATURAL (`estb/esin.f:208`, `252`). The text of 4.7 said PLANT; the chapter follows the code. About 70 percent that the comment is stale (NATURAL has no planting cost in the Economics extension, which fits a climate-driven regeneration).
- **ESNUTR compresses the tree list before ESTAB only when a tally activity exists.** The test is `ITRN .GT. MAXTRE*.7 .AND. NTODO .GT. 0` (`estb/esnutr.f:391`). For an automatic tally, the next tally of a sequence, ingrowth and a call for PLANT or NATURAL alone, NTODO is 0, so ESNUTR does not compress there; ESTAB compresses by itself when the list is within 99 records of the limit (`estb/estab.f:1183-1188`). The old text said that the list is compressed "if a tally is scheduled". About 60 percent that the difference is not intended.
- **Files of `ca/` that no source list names.** `ca/estump.f` and `ca/esuckr.f` exist in the repository and are in none of the 25 source lists, which take ESTUMP and ESUCKR from `strp/` (about 90 percent that they are old copies). The comment of `estb/estump.f` says that the versions of `estb` and `strp` are identical and that both must be updated together.
- **ESINIT of the full and the partial model differ in the opening of the report file.** The full model opens `<keyword file>_RegenRpt.txt` without testing whether the unit is open and waits `SLEEP(100)` between up to 5 attempts; the partial model opens it only when the unit is not open and waits `SLEEP(1)` (`estb/esinit.f:70-83`, `strp/esinit.f:67-80`). If SLEEP counts seconds, a failed opening takes up to 500 seconds in the full model (about 60 percent unintended; rare).
- **CI has the defaults of the partial model.** `ci/esinit.f` sets STOADJ to 0.0 and LAUTAL and LINGRW to false (`ci/esinit.f:66-95`), so a CI projection has no automatic natural regeneration until STOCKADJ, AUTALLY and INGROW are used. The text of chapter 10 said that the defaults of the full model are on; the section now gives the values by variant. About 70 percent that this is intended for CI (the guide lists CI among the variants with the full model, and the file differs from `estb/esinit.f` only in these three values and in the test of the open unit).
- **NATURAL changes the settings when the record is read.** ESIN sets STOADJ to 0.0 and LAUTAL and LINGRW to false when it reads NATURAL, not at the date of the activity (`estb/esin.f:248-256`), so they hold for the whole run, also before the date. About 75 percent that the message "NATURAL IMPLIES: STOCKADJ = 0.0, NOAUTALY, AND NOINGROW" describes the intended effect for the run.
- **The partial model ignores four keywords.** In `strp/esin.f` INGROW and AUTALLY do nothing, STOCKADJ and THRSHOLD only write a message that says "disabled", and SPECMULT stores the activity and says that it is disabled (`strp/esin.f:296-312`, `460-466`, `564-593`); `strp/estab.f` uses XESMLT only in a debug message (`strp/estab.f:368`). The text of chapter 10 said that AUTALLY turns the automatic tallies on in the partial model.
- **MINPLOTS with a blank field sets 20.** MINREP is IFIX(field 1) with a minimum of 20, so a record without a value gives 20 and not the default 50 (`estb/esin.f:587-588`; about 65 percent unintended; rare).
- **THRSHOLD does not compare the two thresholds.** Field 1 is limited to 0.025 to 0.95 and field 2 to 0.05 to 0.975, and the model does not test THRES1 below THRES2 (`estb/esin.f:625-634`); with THRES1 not below THRES2 no removal gives a single tally (about 80 percent that this follows from the code; not tested).
- **ADDTREES stores nothing for a method other than 1.** The keyword reads the next record only when field 3 is 1 (`estb/esin.f:751-777`); other values give no message (about 60 percent unintended).
- **The 50-year regeneration period of AK is not in the code of ESNUTR.** The header of `ak/esnutr.f` says "MODIFIED FOR ALASKA TO MAKE AUTOESTAB KICK IN EVERY 50 YEARS INSTEAD OF EVERY 20", but the code of the file is the code of `estb/esnutr.f` (the ingrowth test uses 40 years, the limit of a tally is 20 years from the disturbance, and the next tally of a sequence is within 19 years: `ak/esnutr.f:203`, `257`, `329-343`). There is no 50 in the code of ESNUTR, ESTAB, ESTIME, ESDLAY or ESTOCK of `ak/` that sets a period. The old text of chapter 10 said 20 years for all variants except AK, 50 years in AK; the chapter now follows the code (about 85 percent that the comment describes a change that was lost or never made; the AK files are read again in the section on AK).
- **The activity 427 of an automatic tally is deleted at once.** ESNUTR adds it with OPADD and does not mark it done; the same call deletes the tallies of the cycle that were not done (`estb/esnutr.f:287`, `422-425`), and ESTAB marks only the PLANT and NATURAL activities done (`estb/estab.f:1480-1487`). The later cycles find the sequence through NTALLY and IDSDAT, not through the activity (about 70 percent that the OPADD is a remnant of an earlier design).
- **Ingrowth in a projection with LAUTAL false uses a disturbance 1 year old.** XTES is computed only in the block of LAUTAL (`estb/esnutr.f:264-275`), so it stays 0 and SHORTY of ESTAB is 1 (equation {10.5.3.1}). This applies to CI by default (section 10.4). About 60 percent that the intended ingrowth in CI is another one.
- **The partial model calls ESTAB with NTALLY 1 for PLANT and NATURAL alone**, where the full model uses 99 (`strp/esnutr.f:275`, `estb/esnutr.f:355`). A PLANT in a variant with the partial model is therefore a first tally, with site preparation and the 20-year test of ESTAB (`estb/estab.f:236-237` for the full model; the partial ESTAB is read in R9).
- **PUTSTD and GETSTD do not store the plot arrays IPPREP, IPHAB, IPHYS and IPTIDS** (they store PASP and PSLO). Whether a restart rebuilds them from the inventory was not traced (about 50 percent that a restart after a PLOTINFO loses the site preparation of the plots).
- **ONTCUR(7) is recomputed by ESCPRS.** ESCPRS calls PCTILE with ONTCUR(7) (`estb/escprs.f:71`), and COMCUP does the same (`base/comcup.f:170`). When the tree list is compressed in the cycle before the automatic tally test (for the sprouts, or by COMCUP after the thinning), the denominator of XTPA is the number of trees after the removal and not before it, while OCVCUR(7) of XCUF is not recomputed (about 40 percent that XTPA is then too large; I did not trace the order of COMCUP and the thinning).
- **The report of the sprouts divides by zero in the full model.** The full ESUCKR computes `WTAVEHT=WTAVEHT/TPATOT` without a test; the partial ESUCKR tests TPATOT equal to 0 (`estb/esuckr.f:374`, `strp/esuckr.f:369-373`; the facts `reg-r4-estb-noguard` and `reg-r4-esuckr-div`). TPATOT is 0 when a call creates no record: SMULT 0 or less (a SPROUT keyword with the multiplier 0 for the species and diameters cut, `esuckr.f:215`), a factor of ESSPRT of 0 (AK 14 and 15 of 25.9 inches or more) or PREM below 0.001. With IPRINT not 0 (the default) 0.0/0.0 is an invalid operation, which stops a program that is built with `-ffpe-trap=invalid` (`bin/makefile:61`). About 80 percent that the case is reachable in the variants with the full model (AK, CI, EM, IE); not run, because the executables cannot be built here (the NVEL files are missing).
- **The class of the diameter of the stump record is not used.** ESTUMP codes it in ISHOOT, and ESUCKR decodes it and writes it in a debug message only (`estb/esuckr.f:164`, `187`); NDBHCL and DBHMID have no other use in ESUCKR (about 90 percent that it is a remnant).
- **The aspen of BC has an index and no rule.** ESASID gives the species 12 for BC (`vstrp/essprt.f:681`), but NSPREC and ESSPRT have no case of BC; BC takes the default values (2 records, factor 1) and the aspen polynomial of ASSPTN. HI and KT have no aspen (9999) and HI uses a copy of `vstrp/essprt.f` (`hi/essprt.f`, identical except for the line endings; about 95 percent that the copy has no purpose).
- **KT lists a species that does not exist.** ISPSPE of KT is NSPSPE times 12 and KT has 11 species (`kt/blkdat.f:89`, `kt/common/PRGPRM.F77:12`), so KT has no sprouting species, which agrees with the comment of ESSPRT.
- **The cubic factor is negative above 26.2 inches.** The form (57.3 - 0.0032 D^3^)/100 of CS, LS, NE, ON and SN becomes negative for D above 26.2 inches, and ESUCKR then creates no record because PREM is below 0.001 (`esuckr.f:248-251`). It works as a limit of 0 and probably was not written as one (about 60 percent that a test of the diameter was intended).
- **ESNUTR assumes one sprout record for each stump record.** The compression before ESUCKR makes room for ITRNRM records (`estb/esnutr.f:125-132`), and NSPREC can give 3 records for a stump record; ESUCKR compresses again when the list is full (`esuckr.f:255-260`), so the result is right and the first test is only an approximation.
- **ESPLT2 reads the PLOTINFO data by the position of the plot in the tree data, not by the identifier.** After the identifiers are matched, the plot keeps its position J in the tree data and the arrays IPPREP, PSLO, PASP, IPHAB and IPHYS are read at J (`estb/esplt2.f:129-131`, `216-217`); PLOTINFO stores its records in the order of the file (`estb/esin.f:394-396`). The result is right only when the order of the PLOTINFO records is the order in which the plots first appear in the tree data. The real ESPLT2 was compiled and run with tree plots 3 and 5 (in this order) and PLOTINFO records for plot 5 (slope 10 percent, habitat code 300) and plot 3 (slope 20 percent, habitat code 500): plot 3 got the slope 0.10 and the habitat group of the record of plot 5, and plot 5 the values of the record of plot 3. About 90 percent that the matching by identifier was meant to give each plot its own record. The partial model has the same code (`strp/esplt2.f`, no differences in the executable statements).
- **The site preparations of the inventory (LOAD is 1) are stored with a layout that ESTAB does not read.** ESTAB stores the copy i of the plot n at i x NPTIDS + n (`estb/estab.f:349-354`) and reads the copies of the plot NN at the positions (NN - 1) x IDUP + 1 to NN x IDUP (`estab.f:454-459`). The two agree only when IDUP is 1. Lines 342-355 and 454-460 of ESTAB were compiled as they are in a small driver: with 10 plots (the plots 1 to 5 with the code 1 and 6 to 10 with the code 2) and IDUP 5, plots 2, 4, 7 and 9 got the five copies of another plot's preparation. The effect needs different codes in IPPREP and more than one copy of each plot (MINREP is 50 by default, so IDUP is above 1 for fewer than 50 plots). About 85 percent that this is a defect; the partial ESTAB has the same statements (`strp/estab.f:211-224`, `325-329`).
- **The delay of the advance regeneration is always 0.** ESDLAY computes -(w + 3) for IAS 1 and limits the result to 0 to 10, and w is not negative (`esdlay.f:156-157`, `179-183`; equation {10.7.7.2}). The routine was compiled for the copies of KT, IE, EM, CI and AK and called 11,454 times with random species, draws, times, basal areas and budworm years; every call with IAS 1 returned 0. The arrays BADV, CADV, BBW1, CBW1, BBW2 and CBW2 therefore have no effect on the results, and ESADVH gets 0, so TRAGE is 3 and AGE is 3 - GENTIM, at least 1 (`estb/esadvh.f:77-83`). About 85 percent that the sign is a remnant of a version in which the advance regeneration could start before the disturbance; the "N.GT.2" test of ESADVH (line 78) suggests an older range of the delay.
- **ESDLAY has zero scale and shape for the species 12 to 23 of IE.** The arrays BSUB and CSUB are 0 for them (`ie/esdlay.f`, the data `36*0.0`), so the call with IAS 2 divides by 0 in the exponent; the real routine of IE compiled with the flags of the makefile stopped with SIGFPE for the species 12 and IAS 2. The species 11 to 23 of IE have PADV and PSUB equal to 0 (`ie/espadv.f:139-151`, `ie/espsub.f:157-169`), so they are chosen only through the fallback IBEST(NOFSPE) of ESTAB (`estab.f:752`), which needs a draw above the sum of the other probabilities. To be traced in R7; about 5 percent that the case occurs in a run.
- **The inventory calibration counts the budworm years up to the end of the cycle.** At the inventory ESTAB sets TIME to the years until the inventory and calls ESTIME with the last year of the cycle (`estab.f:511-532`), so BWAF includes the budworm years after the inventory and REGT = TIME - BWAF can be negative. The effect needs BUDWORM keyword records and a calibration (INADV not 1); about 55 percent that the inventory year was meant to be the last year.
- **The time of the best trees of the first tally ignores the site preparation.** The heights of the best trees use TIME = KDT - KDTOLD and IEVTYR = KDTOLD + 1 (`estab.f:792-795`). KDTOLD is the year before the disturbance for the first tally (`estab.f:275`) and the last year of the previous call for the later tallies (`estab.f:1654`), while the stocking and the numbers of trees and species use the date of the preparation of the plot (`estab.f:556-565`, `631-640`). About 40 percent that the preparation date was meant for the heights as well.
- **METH and the branches of ESETPR without a parameter are not used.** ESPRIN gives each BURNPREP and MECHPREP activity one parameter (`estb/esprin.f:40`), so the branches that set METH to 2 or 3 (`estb/esetpr.f:33-36`, `67-70`) are not reached by the keywords, and the FFE passes one parameter as well (`fire/ie/fmcons.f:253-254`). METH is read only in a debug line (`estab.f:269-273`; about 95 percent).
- **The test of the third proportion in the assignment of the preparations has no effect.** `IF(SUMUP(3).LT.0.0) I=1` (`estab.f:394`) needs a negative proportion, and the decrement is limited at 0 two lines later (`estab.f:397-398`; about 95 percent that it is a remnant).
- **The code 4 (road) of IPPREP is accepted but never assigned.** ESPLT2 accepts the values 1 to 4 (`esplt2.f:229`), ESTAB never assigns 4, and for the dates the code 4 is treated like 1 (`estab.f:556-565`). The arrays have a row for it (XPREP, CPRE and others); how the rows are used is traced in R6 and R7.
- **The slope and aspect of the tree records are 0 when the field is blank.** ESPLT2 replaces a negative value with the stand value (`esplt2.f:218-228`), but a blank field of the tree record is 0, not negative (`base/intree.f:106`, `esplt1.f:69-70`), so a plot with a blank slope field has the slope 0 and not the stand slope. PLOTINFO flags a blank slope field with -1 (`esin.f:396`) and a blank aspect becomes 0. About 70 percent that the stand value was meant for a blank field.
- **ESPREP uses the stand values.** SLOPE, ASPECT, BA and ELEV of the stand enter equation {10.7.3.1} and not the values of the plots (`estb/esprep.f:32-48`); the three probabilities do not add to 1 (the sums of the test below were from 0.59 to 1.06), and ESTAB divides them by their sum.
- **The number of species is not drawn from the normalized probabilities.** ESTAB tests the i-th of six separate random numbers against the cumulative proportion S_i, for i from 1 to 5, and takes the first i that passes (`estb/estab.f:694-717`, equation {10.8.5.2}). The probability of k species is then (1 - S_1) ... (1 - S_(k-1)) S_k, not PSPE_k divided by the sum. With the real ESNSPE and random inputs (400 cases for each ITPP) the mean number of species of the code and the mean of a single draw against the cumulative proportions were: ITPP 2, 1.36 and 1.36; ITPP 4, 1.57 and 1.67; ITPP 6, 1.68 and 1.82; ITPP 10, 1.79 and 1.95; ITPP 21, 2.09 and 2.28. About 75 percent that one random number was meant for the choice (the species choice that follows uses one number for each species, and the pattern may have been copied from it).
- **A forest code that is not in IFORCD turns the natural regeneration off.** ESTAB sets STOADJ to 0 and IFO to 4 when KODFOR is not one of the 20 codes (`estb/estab.f:210-219`), and writes no message. The last code of IFORCD is 0, so a stand with the forest code 0 does not turn it off. About 50 percent that the user is expected to know this; the keyword STOCKADJ of a later cycle can set STOADJ again (`estb/esnutr.f:87-88`).
- **The equations of ESTOCK have different terms.** The grand fir equation has no budworm terms and uses the square root of TIME and the basal area terms; the subalpine fir equation uses the logarithm of the basal area and the budworm years before the disturbance (BWB4), which the Douglas-fir equation does not have (equations {10.8.2.1} to {10.8.2.4}). Not an error of the code; the chapter lists the terms as they are.
- **PNN of the first tally is the stocking of the inventory, ESA, without the limits of 0.10 and 0.90 that ESB has** (`estab.f:322-326`, `545`). The floor PNN + 0.0001 therefore differs from the stocking that ESB corrects for when the inventory is below 0.10 or above 0.90 (TPACRE below about 33 or above about 5,800 trees per acre). About 60 percent that the limits were meant for both.
- **ESRANN can return exactly 1.0.** The generator gives ESS1/2^31 with ESS1 up to 2^31 - 2 and converts it to REAL (`estb/esrann.f:41-42`); the REAL values above 1 - 2^-25 are 1.0, that is, ESS1 above 2^31 - 64 (about 3e-8 of the draws). ESTPP and ESDLAY then take ALOG(1 - 1.0) = ALOG(0) (`estb/estpp.f:38`, `estb/esdlay.f:156`, `175`), which stops a program built with the flags of the makefile (`-ffpe-trap=zero`). About 1e-4 or less per run; not run.
- **The excess probability of the western hemlock reads the column 7 of FPRE.** ESPXCS gives the species 5 the term FPRE(IPREP, 7) and no habitat term (`estb/espxcs.f:78-79`); the other species read the column of their own number. About 70 percent that it is an index slip (the column 5 was meant); the arrays have 10 columns, so the code runs.
- **The advance height of the grand fir reads the column 3 of THAB.** ESADVH gives the species 4 THAB(IHTSER, 3), the column of the Douglas-fir, while THAB has own values in the column 4 (`estb/esadvh.f:114`, `36-40`). About 65 percent that it is an index slip; the IE, EM and CI copies are the same for these species where they are the same as `estb` (compiled comparison in the numeric checks of section 8).
- **The age of the excess trees uses a stale DELAY.** `AGEXC(N)=FTEMP-DELAY` uses the value that the last call of ESDLAY, ESADVH or ESSUBH left in DELAY, that is, the delay of the last species of the loop that had a best tree (`estb/estab.f:933`; the loop is `estab.f:802-838`), and ABIRTH of the excess records takes it (`estab.f:1324`). About 70 percent that the delay of the species of the excess tree, or 0, was meant.
- **After the first tally all best trees are subsequent regeneration.** PADV is zeroed and ESPADV is called only for NTALLY 1 (`estab.f:769-773`), so the probability of advance in equation {10.9.2.1} is 0 (the draw is above 0 with probability 1). About 85 percent that it is intended (advance regeneration is the trees that were there before the disturbance).
- **ESPSUB is not called for a 1- or 2-year time.** For ingrowth with SHORTY of 1 or 2 years the species probabilities have only PADV and PXCS (`estab.f:616`); about 90 percent that it is intended (the equations have no meaning for such short times).
- **Species without equations.** KT: the species 11 (other species) has no probability. IE: only the species 1 to 10 have probabilities and the species 11 to 23 have 0 (`ie/espadv.f:139-151`, `ie/espsub.f:157-169`). EM: the species 4 (limber pine) and 6 (Rocky Mountain juniper) and 11 to 19 have 0; the species 5 (subalpine larch, LL) has an own advance equation and uses the equations of the species 9 for the subsequent and excess probabilities. CI: the species 11 to 19 have 0. These species can be planted or entered with NATURAL, but they never regenerate by themselves. The height routines of IE, EM and CI have equations for all their species (23, 19, 19), which only PLANT and NATURAL use (R8).
- **ESXCSH mixes units.** CLASS is the height in classes of 0.2 foot less SHIFT, and HTMIN, in feet, is subtracted from it (`estb/esxcsh.f:55-56`). The result is a height that is at least 0.2 (HTMIN + SHIFT) and not HTMIN; ESTAB then limits the height to XMIN (`estab.f:935`). The base of the power is 4 XMIN + 1 - SHIFT at least (TALL is at least XMIN + 0.2, `estab.f:842`); computed for the XMIN and SHIFT of KT, IE, EM and CI it is never negative, so there is no invalid operation. About 60 percent that the unit of HTMIN was not meant.
- **The probability of the species is tied to the time of 10 years, the status to the time of the end of the cycle.** PADV and PSUB are computed at TIME 10 for the choice of the species (`estab.f:604-617`) and again at the end of the cycle for the advance or subsequent status (`estab.f:769-774`); the two can differ strongly for TIME-dependent species (about 50 percent that this is intended).
- **The `estb` copy of ESADDT has the Douglas-fir at the species 5.** The species numbers of the tallies that ESADDT writes for the external program are those of BM, where the Douglas-fir is 3 (`strp/esaddt.f:166`, `bm/blkdat.f:140-143`); `estb/esaddt.f:165` has 5, which is western hemlock in KT, IE and CI, subalpine larch in EM and a spruce in AK, while the Douglas-fir is 3 in KT, IE, EM and CI. About 75 percent that this is an error of the copy. The external program is the Blue Mountains establishment model (`esaddt.f:133`), so the effect is likely nil in practice (about 70 percent that no run of these variants uses ADDTREES).
- **The planted trees of the last 5 years of the cycle do not grow.** HTIMLT is 0 when FINT - DELAY is 5 or less (equation {10.10.2.1}; the slice `estab.f:1055-1064` was compiled as it is for FINT of 10 and 20 and all delays: HTIMLT 0 for the differences up to 5 and at least 0.9999 above), and ESGENT then gives the record no height growth (`esgent.f:57-58`). About 60 percent that the trees were meant to grow for the part of the cycle after planting.
- **The cap of 99 requests depends on the natural trees of the first plot copy.** `IF(ITPP+ITODO.GT.99)` deletes the request for the rest of the call at the first plot copy where it applies (`estab.f:979-984`), so the requests that survive depend on the ITPP of that copy (ITPP is at most 25). The old section said that at most 99 requests are processed. About 85 percent that the old statement was meant (no case with more than 74 requests was traced).
- **The database tables of the regeneration need IPRINT above 0.** The calls of DBSSITEPREP, DBSPLOTHAB, DBSTALLY and DBSINGROW are after `IF(IPRINT.EQ.0) GO TO 260` (`estab.f:1509`, `1545-1548`, `1593-1600`, `1628-1629`), so the keyword OUTPUT with 0 turns the tables off even when REGREPTS asks for them. About 50 percent that this is intended.
- **The road class is counted with the mechanical preparation in the site preparation summary.** `NN=INT(SUMPRE(2) + SUMPRE(4) + 0.5)` (`estab.f:1527`); the road code can come only from the inventory (R5), so the effect is rare (about 90 percent that it is intended).
- **DBSTALLY gets elements beyond the arrays in its call for the totals.** After the loop of the species, I is NOFSPE + 1, and the call with mode 2 passes TOTTPA(I), TOTPCT(I) and the other arrays at that index (`estab.f:1598-1600`); DBSTALLY reads only the totals that come with it in mode 2 (`dbsqlite/dbstally.f:119-130`), so the values are not used (about 90 percent that it is harmless; a run with array bound checks would stop).
- **The comments at the head of ESADVH and ESSUBH of AK describe another method than the code.** The comments say that the original equation with a random number is used for all species except the other softwoods and hardwoods, and the code calls HTCALC for every species and has no random term (`ak/esadvh.f:75-101`, `ak/essubh.f:86-120`). The documentation follows the code (about 95 percent that the code is what runs).
- **PADV, PSUB and PXCS are the same probability in AK.** The arrays of ESPADV, ESPSUB and ESPXCS of AK have the same values, so a species has one probability for advance, subsequent and excess regeneration. The compiled routines gave equal values for 34,500 values (1,500 random plots with consistent inputs, 23 species) and no NaN. About 70 percent that one fitted equation was meant, and about 30 percent that the arrays of subsequent and excess regeneration were meant to differ and were copied.
- **The age of a planted tree is limited to 1 to 2 years in AK.** `IF(TRAGE.LT.0.5) TRAGE=1.0` and `IF(TRAGE.GT.2.0) TRAGE=2.0` (`ak/estab.f:1701-1702`); the other full variants and the partial model set it to 2.0 when it is below 0.5 and to 10.0 when it is above 10.0 (`estab.f:987-990`). An age of 5 in field 4 of PLANT gives 2.0 in AK. About 65 percent that the limit is intended for the age of the seedlings.
- **The growth period of planted trees is not reset in AK.** The full model resets GENTIM from the delay (equation {10.10.2.1}); AK uses the GENTIM of the cycle, FINT - 5 (`ak/estab.f:726-727`, `1756-1758`), so HTIMLT is min(TRAGE, FINT - 5) / (FINT - 5 + 0.0001) with TRAGE = FINT - DELAY. The trees planted late in the cycle keep a share of the growth (0.2 for FINT of 10 and DELAY of 9) where the full model gives 0. About 60 percent that the omission is intended (read, not run).
- **ESGENT of AK has the cap of the diameter commented out.** `C DBH(I)=0.95` after the height limit (`ak/esgent.f:70-73`); a tree above HHTMAX keeps the diameter that it had. About 60 percent that this is deliberate.
- **PROB1 starts at 1.0 in AK.** The full model starts at 0.00001 (`ak/estab.f:809`). About 70 percent that this is intended; the effect on the plots was not traced.
- **The forest type 14 gives no natural regeneration.** All other forest codes are mapped to 14, so a stand of an unlisted forest type, or one whose forest type code is 0, gets no natural trees (the probabilities, ESTPP and the arrays MAXTPP, MAXSPP and MAXING are 0; `ak/estab.f:155-158`, `ak/estpp.f:76-77`, `ak/espadv.f:211-214`). The planted trees are made. About 90 percent that this is intended.
- **ESPREP of AK always gives no site preparation.** PNONE is 1 (the keyword preparations still apply), so the habitat-based percentages of the full model are not used (about 85 percent that this is intended).
- **The partial model does not assign STOADJ.** The two tests of STOADJ in `strp/estab.f` jump over the places where the removed code was (`strp/estab.f:370`, `530`); the value does not change the result (about 95 percent).
- **The table FVS_Regen_SitePrep exists only for BC and ON among the partial variants.** `metric/strp/estab.f:739` calls DBSSITEPREP; `strp/estab.f` does not call it. About 75 percent that the metric copy has a later version of the code and the other copy was not updated. Appendix C has to be compared (R10).
- **The bounds of RAN differ in the partial model.** LS, CS and NE use -2.5 to 2.5 (`ls/estab.f:490`) and the other partial variants 0 to 1.5 (`strp/estab.f:486`). With the mean 0.5 and the standard deviation 0.25 the limits of LS, CS and NE cut fewer than 1 draw in 10^12 (the lower limit is 12 standard deviations below the mean and the upper one 8 above), so the effect is nil (about 95 percent); the limits 0 and 1.5 cut about 2 draws in 100 at the lower end.
- **The cap of 99 requests is above 99 requests in the partial model.** ITPP is 0, so up to 99 requests are processed (`strp/estab.f:426-431`), against 99 minus the natural trees in the full model.
- **ESSUBH of BC and ON is a stub.** The computed GO TO has 11 cases and every case gives 1.0 foot, so a species number above 11 continues at statement 10 and gives the same value (`strp/essubh.f:45-111`); the height of the planted trees is then 1.0 foot plus RAN, whatever the species (about 90 percent that a height of 1.0 for all species is what runs; the species lists of BC and ON were not compared with the cases).

### From section 9: Database extension (Chapter 11 and Appendix C)

The items were moved here on 2026-12-18 without changes to their wording, by the subsection they came from; notes of 2026-12-18 are added under two of them.

From "Chapter 11 mechanisms (Case Management and Run-Time Behavior; column matching and data types)":

- `%FVSCase%` inserts a blank before the CaseID (`' '//CASEID`), so a quoted token gives a value with a leading blank.
- In the `FVSCASE` branch of `DBSPRSSQL`, `KODE` is not set to 1. When `%FVSCase%` is the last token in the statement, `KODE` stays 0 and the statement fails with the parsing error (`WHERE C='%FVSCase%'` fails; `WHERE C='%FVSCase%' AND S='%StandID%'` succeeds).
- In `DBSCASE`, `INDEX(".KEY",KEYFNAME)` has its arguments in the reverse order, so the `.key` extension is not stripped from `KeywordFile` (about 85 percent; not run).
  - Note of 2026-12-18: a run of FVSie wrote KeywordFile = iet01 for the keyword file iet01.key, so the reversed INDEX has no visible effect there; the name in the common block already has no extension.
- `DBSERROR` calls `DBSCASE(1)`, and `ERRGRO` calls `DBSERROR` for warnings and errors. A run with no output switch on that issues a warning therefore appears to create the output database and a FVS_Cases row (about 70 percent; not run).
  - Note of 2026-12-18: a run without database keywords writes FVSOut.db with FVS_Cases and FVS_InvReference anyway (through DBSREFERENCE; see section 9), so the effect described here exists whether or not a warning is issued.
- The FVS_InvReference upgrade in `DBSREFERENCE` adds `LocationCode` but not `SDIType`, so an older table without `SDIType` would fail on insert (about 70 percent; not run).
- Table upgrades exist only for `SCuFt` (tree list, cut list, ATRTList), FVS_Compute variables and `LocationCode`. No other column added in later releases is added to an existing table.

From "Figure 11-2 (Database processing during a run)":

- `fvsLoad()` in `rFVS` calls `dyn.unload` on a previously loaded library without closing the databases first. Unloading the library does not release the SQLite file in the Windows environment (reported by the project owner); the code has no unload hook that closes the connections.
- The `fvsRun()` documentation in `rFVS` describes return code 2 as "finished processing all the stands". The code returns 2 only on the call after the last stand, not on the call that finishes it.

### From section 10: Fire and Fuels Extension (Chapter 12)

The items were moved here on 2026-12-18 without changes to their wording; a note of 2026-12-18 is added under one of them.

From "FFE chapter: open points":

- **Salvage arrays initialized with the wrong subscript.** The loop `DO J=1,MXSNAG` of FMINIT assigns `HTIHSALV(I)`, `HTISSALV(I)`, `SPSSALV(I)`, `DBHSSALV(I)`, `HARDSALV(I)` and `HTDEADSALV(I)` with the subscript I, left at 5 by the preceding loop `DO I=1,4`, so only element 5 is set (`fire/base/fminit.f:59-72`). The routine FMSALV assigns the arrays before FMEVMON reads them, and NSNAGSALV is 0, so the effect is probably none (about 85 percent harmless).
- **TODUFF has no active reader.** TODUFF is assigned in FMVINIT, in FMIN (`fire/base/fmin.f:849`, `861`, `923`, `938`, `1378`) and in the FMCBA of 11 variants, and FMCWD uses PRDUFF instead since April 2013, with the statements that read TODUFF left as comments (`fire/base/fmcwd.f:91-107`). A search of `fire/`, `base/`, `vbase/`, `canada/` and `metric/` finds no other read (about 90 percent that it is a dead variable).
- **DKRDEF is never assigned.** FMCOM declares DKRDEF(4); the only statements that would assign it are comments in `fire/cr/fmvinit.f:71-74` and `fire/so/fmvinit.f:105` (about 95 percent).
- **Comment of FMPARM.F77.** The list of the fuel classes gives litter as 10 and duff as 11, and the note on MXFLCL says "7=LITTER, 8=DUFF" (`fire/base/common/FMPARM.F77:25-37`, `58`). The code uses 10 and 11 (`fire/base/fmdout.f:126`).
- **Comment of FMFCOM.F77.** PRESVL is described as dimension (2,7) and declared (2,8) (`fire/base/common/FMFCOM.F77:119`, `267`).
- **TFALL of so.** FMVINIT of so does not assign TFALL; FMCBA of so assigns it after a return that is taken when LFMON is false (`fire/so/fmcba.f:1008-1051`). The routines that read TFALL belong to the extension, so I expect no use without FFE (about 80 percent).
- **SNGCOE is called for so only.** Each of 19 FMCBA files of the variants has an entry SNGCOE, described as the entry for the snag parameters when FFE is not active (`fire/so/fmcba.f:879-881`); the only call is in SVSTART, and it is made for so when LFMON is false (`vbase/svstart.f:131-135`). The entries of the other 18 variants are empty placeholders (the comment of the IE file says that the entry is used only for so, `fire/ie/fmcba.f:449-455`). The comment above the call in SVSTART names the entry SOSNAG.
- **FMOPCM.F77 is not used.** No routine includes it, so MAXOPT is not used outside the file; only `bin/FVSbc_sourceList.txt` and `bin/FVSon_sourceList.txt` name the file (about 95 percent).
- **ICALL = 2 branches of FMIN are not reached.** 25 branches of FMIN test ICALL and write that the keyword is a stand-level keyword only; INITRE calls FMIN with ICALL equal to 1 (`vbase/initre.f:3732`), and the comment of FMIN says that the value will always be 1 (about 95 percent).
- **Cylinder volume added to a weight in FMCROWE.** For a tree that has no 4-inch top, or that is smaller than DBHMIN, the stem below breast height is a cylinder, `TEMP = MYPI*D*D/4/12/12*MIN(4.5,H)`, and TEMP (cubic feet) is added to UMBTW(k) (pounds) without the factor SG / P2T that every other term has (`fire/vbase/fmcrowe.f:449-461`). A Python implementation of the equations that copied the statement matched the compiled routine on 1500 random trees, so the statement is as the source has it. I judge it an omitted conversion (about 80 percent); the effect is a smaller weight of the sizes 1 to 4 of small trees.
- **ICBHMT is not read.** CANCALC assigns ICBHMT, and FMFCOM describes it as the method of the canopy base height (1 = "???"); no routine other than FMINIT and FMIN refers to it (about 95 percent).
- **Comments of FMPOCR.** The header says that FMBURN calls it, and the call in FMBURN is a comment (`fire/vbase/fmburn.f:258`); FMCFMD3 and FMMAIN call it. The comment above the running means says that the canopy base height uses the 13-foot mean, and the code uses the 3-foot mean (`fire/vbase/fmpocr.f:248-250`, `313-338`). The comment of the Weibull step calls B the shape and C the scale, and the code uses b as the scale (`fmpocr.f:150-163`).
- **Unused file.** `canada/fire/on/fmcrowe.f` is in no source list; FVSon links `fire/vbase/fmcrowe.f` (`bin/FVSon_sourceList.txt:429`). The two files differ in the list of species of the header (about 95 percent that the on file is not used).
- **FUELMOVE target is not validated.** The check of the target class in FMIN tests ARRAY(2), the source class, a second time instead of ARRAY(3) (`fire/base/fmin.f:1567`, `1579`). FMFMOV then deletes a record whose target is outside 0 to 11 without a message (`fire/base/fmtret.f:264-276`, `334`). I judge the test a copy error (about 90 percent); the effect is that a bad target is not reported.
- **Photo series soft values.** FMCBA replaces the nine soft loads of the stand with the soft values of the photo, which are 0 for a class that the photo does not list, while the hard loads of such a class keep the default (`fire/ie/fmcba.f:318-343`, `fire/base/fmphotoval.f:2125-2133`). The soft pool of a default stand is 0, so the effect is none unless FUELSOFT is combined with FUELFOTO; in that case the activity FUELSOFT is applied after the photo values (about 85 percent that this order is as intended).
- **Header of FMCBIO.** The comment says that the routine returns biomass in kilograms; the code multiplies by KGtoTI and returns tons (`fire/base/fmcbio.f:14-19`, `77`, `106-108`). This is in the section on carbon.
- **Debris of snags that became soft.** CWD1 and CWD2 put the material of the snags that fall or break in the hard pool for DIH (initially hard) and in the soft pool for DIS (initially soft) and do not read the flag HARD of the record, so the debris of an initially hard snag that has turned soft is hard (`fire/base/fmcwd.f:152-257`, `fire/vbase/fmsnag.f:227`, `255`). Whether this is intended I put at about 50 percent; the flag HARD is read only by the post-burn rule of FMSNAG and by the reports.
- **Fall rates of the Region 6 files.** The file of IE multiplies the base rate by the density at death, and the files of PN and of SO in Oregon multiply it by the current density (`fire/ie/fmsfall.f:129`, `fire/pn/fmsfall.f:144`, `fire/so/fmsfall.f:205`). The first gives a constant number of snags per year and the second a constant proportion; this is a difference of the models (about 90 percent that it is by design, since the sources are different studies).
- **Messages to the standard output.** FMSADD writes the messages that old snags were overwritten or new snags were discarded with `WRITE (*,...)`, which is the standard output and not the unit JOSTND of the main output file (`fire/base/fmsadd.f:217-222`, `438-441`).
- **Comment of FMSCRO.** The header says that ICALL is 1 after a fire and 2 after a cut; FMSADD passes its own ITYP, which is also 3 (inventory) and 4 (reconciliation of the mortality) (`fire/base/fmscro.f:21-36`, `fire/base/fmsadd.f:306`).
- **Pruning slash is not multiplied by the trees per acre.** For a pruning CUTS stores in CTCRWN the proportion of the crown that was removed, a number from 0 to 1 (`vbase/cuts.f:2017`), and FMPRUN adds `CROWNW(I,j) * CTCRWN(I) * P2T` to the pools of debris without a factor for the trees per acre of the record (`fire/base/fmprun.f:38-47`). In FMSCUT the same variable is a number of trees per acre, and the same expression is correct there (`vbase/cuts.f:241-246`, `fire/base/fmscut.f:79-96`). The pools of tons per acre would then get the weight of one tree and not of the record. I judge it an omitted factor (about 80 percent); the effect is a pruning slash that is smaller than the one that the record stands for by the factor FMPROB.
- **Compression of the crown ratio.** FMCMPR sums the crown ratio of the records of a class with `TXP9 = TXP9 + FMICR(IREC1) * XP`, the crown ratio of the first record for every record (`fire/base/fmcmpr.f:84`); the mean is therefore the crown ratio of the first record, rounded. I judge it an index error (about 90 percent). FMMAIN and FMSDIT set FMICR from ICR again at the start of each cycle (`fire/base/fmmain.f:104-108`, `fire/base/fmsdit.f:81-84`), so the effect should be small.
- **Several PILEBURN records in a cycle.** FMTRET assigns AFFECT, ATREAT, FULCON and TRMORT in a loop over the activities of the cycle and then burns once, so only the last record counts, although all are marked done (`fire/base/fmtret.f:68-84`) (about 90 percent that this is not intended, but it is not an error of the arithmetic).
- **Bounds of the intensity search of FMBURN.** When the user sets the flame length or a multiplier, FMBURN searches the intensity between bounds computed with the constant .21 of the crown relation, while the starting value and the relation inside the loop use .2 (`fire/vbase/fmburn.f:552-560`). The effect is only on the bounds of the search, which stops at 1 percent of the flame length (about 85 percent that .21 is a typing error; noted in verification.md section 12.9.7).
- **Type of the burn is not used by FMTRET.** FMIN stores the type of the burn, pile or jackpot, in the first parameter of PILEBURN and uses it only to select the defaults of the other four; FMTRET reads the parameters 2 to 5 (`fire/base/fmin.f:1182-1215`, `fire/base/fmtret.f:70-76`).
- **FLAG(1) of FMFINT is the flag of the last model of the loop.** FMFINT sets `FLAG(1) = 0` at the start of the pass of each fuel model and `FLAG(1) = 1` when the dead fuels of that model are too moist to spread the fire (`fire/base/fmfint.f:185-187`, `434`); FMBURN tests the flag once after the loop and skips the fire effects when it is 1 (`fire/vbase/fmburn.f:474`; `canada/fire/bc/fmburn.f:493`). With more than one model the test is therefore that of the model with the lowest weight, whatever the weighted result is. I judge it unintended (about 70 percent). FLAG(2) and FLAG(3) are set and never read (the copy `wwpb/bmfint.f` is a separate routine).
- **SN and CS read MOISWT before it is set.** For the forest types 1 to 3 and SMALL not above 6, `MOISWT(9)` is set when the moisture of the 3 inch fuels MOIS(1, 4) is not above 0.15, `MOISWT(8)` when it is above 0.25, and both between; `EQWT(8)` and `EQWT(9)` are then set from both (`fire/sn/fmcfmd.f:133-150`, same lines in `fire/cs/fmcfmd.f`). The element that the first two branches skip is a local array element without a value. The result depends on the content of the stack (about 95 percent that the code reads an element without a value).
- **SN divides by the number of junipers without a test.** For the forest type 7 the mean height is `RCHT/RCTPA` with `RCTPA` the trees per acre of the species 2 (`fire/sn/fmcfmd.f:181`); CS tests `RCTPA .GT. 0` (`fire/cs/fmcfmd.f:181`). A stand of the type 7 without a tree of the species 2 gives 0/0, which stops the run with the flags of the compiler (about 80 percent that the case is reachable, for example after a harvest; probability of occurrence in a run about 30 percent).
- **FMPOFL does not set the type of the crown fire in SN and CS.** For these variants the branch sets CRBURN, OINIT1 and OACT1 and does not assign the local `CFTYPE` (`fire/vbase/fmpofl.f:166-173`), which is then tested for POTTYP, written to the database and printed (`fmpofl.f:209-216`, `300-301`, `427-428`). The type of the potential fire is undefined in the output of SN and CS (about 85 percent).
- **The metric FMPOFL leaves ON out of the list of the second call of FMCFMD.** The list of the shared and the metric FMPOFL has six variants and the Canadian FMBURN has seven, with ON (`metric/fire/vbase/fmpofl.f:157`, `canada/fire/bc/fmburn.f:401`). The rules of ON use the wind and the moisture (`canada/fire/on/fmcfmd.f`), so the potential fire of ON uses the fuel model of the first call (about 60 percent that the omission is unintended).
- **FMPTRH takes the top height from the order of the records.** The mean height of the first records that add up to 40 trees per acre is taken in the order of the arrays, with no sort by height (`fire/vbase/fmpofl.f:518-528`); the comment calls it the top height of the stand. If the records are not in the order of the height, the critical height is not half the height of the tallest trees (about 55 percent that a sort was intended). The same routine uses the raw `ICR` for the canopy base (`fmpofl.f:501`); the section on the flagged crown ratios in section 10 gives the change.
- **FUELMODL passes models that are not defined.** The test excludes the ranges 31 to 100, 110 to 120, 125 to 140, 150 to 160, 166 to 180, 190 to 200 and 205 to 256 (`fire/base/fmusrfm.f:90-109`); the numbers 15 to 24 and 27 to 30 pass and have no parameters, and FMGFMV stops the run with the error code 4 (`fire/base/fmgfmv.f:120-133`) unless DEFULMOD defines the model first (about 85 percent).
- **Details of FMCFIR.** (a) The test of the lower limit of SIRXI(2) is written `.LT. 00001`, an integer 1, so the limit is 1 and not 0.00001 (`fire/base/fmcfir.f:159`; about 60 percent that 10^-5^ was meant; the effect is small because the value is of the order of thousands). (b) FMCFIR sets the loads and the surface area to volume ratios of the model 10 by hand (`fmcfir.f:122-134`), and the call of FMFINT with FTYP equal to 2 replaces them with those of FMINIT or DEFULMOD through FMGFMV (`fmfint.f:126`); the first assignment has no effect (about 80 percent). (c) In that call the heat content is chosen with `FMOD(1)` and not with the model 10, so a stand whose first model is 106 uses 9000 Btu per pound for the model 10 (`fmfint.f:111-120`; about 70 percent unintended; rare). (d) The crowning index uses constants that the source does not explain (2.95, 0.001612, 0.7, 0.4).
- **Moisture of FMCANC.** The equation of the active crown fire has the term `exp(-0.1714 M)` with `M = MOIS(1,1)` as a fraction (`canada/fire/bc/fmcanc.f:89-97`). If the source equation takes M in percent, the moisture has almost no effect (about 50 percent that the units differ; I could not check the equation of the email that the comment names).
- **Origin of the constants.** The source does not state the origin of 0.0775, 1.45, 30.5 and 0.25 of the probability of torching (`fmpofl.f:622-625`), of 7744.8 of the heat of the canopy fuel (`fmburn.f:540`), or of the expression of the moisture of extinction of the model 89 (`fmcfmd2.f:587`).
- **PSBURN picks the same records in every call.** FMEFF draws a random number for each tree record to decide whether the record is in the burned part of the stand, and saves and restores the state of the generator (`fire/vbase/fmeff.f:143-152`, `569`). Each call therefore starts from the same state, and for a given tree list the burned records are the same in the fire and in the potential fire (about 70 percent that this is intended, for the same results of the two reports); the choice depends on the order of the records and not on the year.
- **The volume killed leaves out ON in the list of the merchantable volume.** FMEFF uses MCFV for CS, LS, NE and SN and CFV for the others (`fmeff.f:560-565`); the mortality rules of LS are applied to ON as well (`fmeff.f:278`). About 50 percent that ON should use MCFV.
- **The reduction of the duff of the version of so.** For the moisture classes of the duff below 2 the reduction is written `0.323 + 1.034 + SQRT(XDIA4)` and with the numbers 1.323 and 2.323 (`fire/so/fmcons.f:204-210`), a sum of two constants and a square root. A product of 1.034 and the square root would be the usual form of a relation of the reduction of the duff to the reduction of the diameter (about 65 percent that a product was intended; I could not check the reference).
- **The consumption of the forest floor of the Canadian version.** `FFC = -.216 * .009*CFIM_BD + 0.014*BUI` multiplies -0.216 by 0.009 and BD (`canada/fire/bc/fmcons.f:256`). A sum -0.216 + 0.009 BD + 0.014 BUI is the form of a regression with three terms (about 60 percent that a sum was intended; the reference of the equation is not in the source).
- **FIRE and FIREYEAR after a pile burn.** FMCONS sets the Event Monitor variables FIRE and FIREYEAR for ICALL equal to 0, which FMTRET also uses for a burn of piles (`fire/ie/fmcons.f:86-89`; `fire/base/fmtret.f`). A rule that tests FIRE or FIREYEAR sees a pile burn as a fire (about 75 percent that this is not intended, since the comment names only a fire).
- **Flagged crown ratios.** FMKILL takes `IABS(ICR)` only after FMMAIN has copied ICR to FMICR without the absolute value; the section on the flagged crown ratios in section 10 describes the problem and the changes (`fire/base/fmkill.f:92-98`).
  - Decided by the user on 2026-12-19: document only, with no code change; the Rmd describes the behavior in the section on FMKILL.
- **The comment of FMFCOM describes CDBRK the other way round.** The comment says CDBRK(1) is the hardwood and CDBRK(2) the softwood breakpoint between pulpwood and sawtimber (`fire/base/common/FMFCOM.F77:320-321`). FMIN reads the two values in that order from fields 4 and 5 of CARBCALC (`fire/base/fmin.f:2101-2102`), and the chapter documents the use of CDBRK(1) for the softwoods as it is coded in the carbon routines and in the keyword. About 90 percent that the comment is wrong and the code is as intended.
- **A burn of piles alone writes no fire report lines.** The call of FMFOUT for the case with no fire (ICOND equal to 0) was commented out on 4 February 2020 with the note that it was unnecessary for PILEBURN (`fire/vbase/fmburn.f:100-103`; `canada/fire/bc/fmburn.f:102-105`). The remaining calls are those for the cycles with no fire (`fmburn.f:322`) and the fire itself (`fmburn.f:620`), so a cycle in which only PILEBURN or FUELBURN runs has no line in the fire report. About 60 percent that this is the intended result of the change.
- **FMSOUT processes one SNAGOUT keyword per call.** The loop over the scheduled activities takes the first record, sets the period, the interval and the header flag from it, marks it done and leaves the loop (`fire/base/fmsout.f:70-80`). A second SNAGOUT keyword in the same cycle is not carried out in that call. Low priority; about 50 percent that more than one record was meant to be possible.
- **FMEVSAL does not test the first-year flag.** The other entries of FMEVMON set IRC to 1 when the fire arrays are not initialized (IFMYR1 equal to -1); FMEVSAL does not (`fire/base/fmevmon.f:275-282`). NSNAGSALV is set to 0 in FMINIT and the entry then returns 0 (`fire/base/fminit.f:43`), so the effect is none in practice (about 90 percent).
- **FMHIDE is compiled and never called.** It is in the source lists of all 25 variants, its header names FMMAIN as the caller, and no statement calls it (`fire/base/fmhide.f:1-88`). The keyword MOREOUT only sets JCOUT to 30 (`fire/base/fmin.f:956-961`), and FMHIDE is the only routine that writes to JCOUT, so MOREOUT has no effect (about 90 percent). If the call were restored, FMHIDE would also set CWDNEW to 0 at its end (`fmhide.f:84-88`).
  - Note of 2026-12-18: the Table 3-1 description of unit 30 now says that no output is written to it.
- **The comment of FMCFMD of ca and nc does not match the code.** The comment says that a failure to find a valid entry in the table sets the model 8 (`fire/ca/fmcfmd.f:300-301`, `fire/nc/fmcfmd.f:277-278`); ws sets `EQWT(8) = 1.0` and the return code (`fire/ws/fmcfmd.f:326-328`), ca and nc set only the return code (`fire/ca/fmcfmd.f:306-307`, `fire/nc/fmcfmd.f:283-284`). The weights of the models 10 and 11 that follow give a model 10 with weight 1 when no harvest is within 5 years (about 70 percent that the model 8 was intended). The case needs a forest type IFT of 0 or a structural stage that FINDJSS does not know, which CWHR returns for a density of "-" with a stage 2 to 5 (I did not find whether it can occur; about 25 percent).
- **Stale comment on the models above 13.** The comment "111 -> 14; 25 -> 15; 26 -> 16" is in ca, nc and ws (`fire/ca/fmcfmd.f:339-341`, `fire/nc/fmcfmd.f:316-318`, `fire/ws/fmcfmd.f:360-362`). In ca and nc the list IPTR has the labels 1 to 13 only, and in ws it has 25 and 26 in the positions 14 and 15 and no label 111 (about 90 percent that the comment is from an earlier version). FINDMOD never returns 0, so the test `IMD(1) .EQ. 0 .AND. IMD(2) .EQ. 0` is true only when both weights of CWHR are 0.
- **The header of FMNEFT says 10 categories, the routine has 11** (`fire/ne/fmneft.f:41`, `43-69`; the table FUINI has 31 columns, 3 for each of 10 categories and one for the stand with no stocking, `fire/ne/fmcba.f:51`). The same header is in FMLSFT, where 10 is right (about 95 percent that the header of FMNEFT is a copy).
- **ne takes a column of FUINI beyond the array for the size class 5.** The index is `(IFFEFT - 1)*3 + ISZCL`, and STKVAL sets ISZCL to 5 for a stand with no stocking (TOTSTK below 10), while the category 11 is the only one that has its own column (`fire/ne/fmcba.f:214-217`, `vbase/stkval.f:596-598`). FORTYP sets the type 999 and ISZCL 5 together when TOTSTK divided by PCOND is below 10 (`vbase/fortyp.f:516-520`), but it keeps the type that the user fixed with LFLAGV (`vbase/fortyp.f:1146`), and the test of STKVAL does not divide by PCOND. For ISZCL equal to 5 and a category from 1 to 9 the column is the second one of the next category, and for the category 10 the column 32 is beyond the 31 columns (about 40 percent that the combination occurs; I did not trace PCOND).
- **ECMOIST, CIS9B and CIPVG read their arrays without a test of the index.** FMCBA tests ITYPE and ICINDX against MXVCODE before it uses them for COVINI (`fire/ec/fmcba.f:424`, `fire/ci/fmcba.f:379`); the entries read `MAPDRY(ITYPE)`, `MAPS9B(ICINDX)` and `MAPPVG(ICINDX)` with no test (`fire/ec/fmcba.f:619-621`, `fire/ci/fmcba.f:571-579`). The effect depends on whether the index can be 0 or above 155 when FMCFMD runs, which I did not check (about 30 percent).

### From section 11: Economics Extension (Chapter 13)

The items were moved here on 2026-12-19 without changes to their wording; a note of 2026-12-19 is added under each.

From "Economics Extension chapter: open points":

- **Durations of HRVVRCST.** The record HRVVRCST passes `fixHrvDur(fixHrvCnt, 1:MAX_RATES)` to ratesAndDurations, with the rates in `varHrvRate(varHrvCnt, ...)` (`econ/ecin.f:203-205`); the other keywords pass the duration array that goes with their rate array. The durations of the variable harvest costs are then not stored in `varHrvDur`, which ECINIT sets to 0, so calcAppreAmt finds no duration and does not change the amount. If no HRVFXCST record was read, fixHrvCnt is 0 and the index is outside the array. Probability that this is a defect: about 90 percent.
  - Documented on 2026-12-19 in the Rmd (Thinning costs and harvest revenue), which now describes what the code does; the code is unchanged. Tested in a scratch build of FVSie: the echo of HRVVRCST shows the durations as 0, the variable cost is not appreciated, and the durations of the record replace those of the last HRVFXCST record (0 when the HRVVRCST record has no rate changes, so that fixed cost is not appreciated either). The index-0 case ran without an error. With the test, I put the probability that this is a defect at about 95 percent.
- **Variable cost of a pre-commercial thinning.** In valueHarvest, the loop over the PCTVRCST classes takes the amount, the unit, the rates and the durations from `varHrvAmt`, `varHrvUnits`, `varHrvRate` and `varHrvDur` (`econ/eccalc.f:227-247`), while the SEV function uses the arrays of PCTVRCST (`econ/eccalc.f:1133-1140`) and ECIN stores the keyword in them (`econ/ecin.f:464-473`). A PCTVRCST record then has no effect on the present net value unless an HRVVRCST record with the same index was read. Probability that this is a defect: about 90 percent.
  - Documented on 2026-12-19 in the Rmd (Thinning costs and harvest revenue); the code is unchanged. Tested in a scratch build of FVSie: a PCTVRCST record of 50 dollars per tree did not change a cost of 100 dollars; with an HRVVRCST record of 2 dollars per tree of the same index the cost became 872 dollars (100 plus 2 dollars for 386 trees). With the test, I put the probability that this is a defect at about 95 percent.
- **Time of the annual costs and revenues.** The time that appreciates an annual cost is `beginAnalYear - econStartYear + j - 1` and that of a revenue `beginAnalYear - econStartYear + j` (`econ/eccalc.f:382`, `392`), with j running from beginTime to endTime. Because beginTime already counts the years from startYear (`econ/eccalc.f:101`), the years from the start to the first year of the cycle are counted twice in every cycle after the first. It matters only when the record has rate changes. Probability that this is a defect: about 85 percent.
  - Documented on 2026-12-19 in the Rmd (Appreciation of an amount), which now says that the years are counted twice after the first cycle; the code is unchanged. Tested in a scratch build of FVSie: an ANNUCST record of 10 dollars with 5 percent for 100 years gave 126, 334 and 885 dollars in the cycles 1 to 3, against 126, 205 and 334 dollars with the years counted once. With the test, I put the probability that this is a defect at about 90 percent.
- **No valuation without PCTSPEC.** pctMinUnits is 0 until a PCTSPEC record is read (`econ/ecinit.f:21`), and valueHarvest values neither the costs nor the revenue of a harvest in that case (`econ/eccalc.f:210`). Whether the keyword is meant to be required is not stated in the source; I put the probability that it is intended at about 40 percent.
  - The Rmd (Thinning costs and harvest revenue) already describes this. Tested in a scratch build of FVSie: with PCTFXCST 100 dollars and no PCTSPEC record the costs of the thinning were 0.
- **Timing of the harvest costs.** The comment of valueHarvest says that harvests occur at the end of the first year of the cycle (`econ/eccalc.f:209`), but the costs of year i are discounted as i - 1 and the revenues as i (`econ/eccalc.f:628-629`). The chapter describes the code (cost at the start of the year, revenue at its end). The comment may mean only the year in which the volume is credited.
  - The Rmd describes the code; only the comment of the source differs. No change.
- **Names of the Event Monitor variables.** The indices 30 to 39 and 46 to 50 in `econ/eccalc.f:42-49` match the positions of the names in `base/algkey.f:254-274` and `406-408` that I could follow; the parameter EC_RPRODVAL has a different prefix than the others (EV_), with no consequence for the code.
  - No change to the Rmd; the parameter name has no effect on the code.

### From section 12: Cover Extension (Chapter 14)

The items were moved here on 2026-12-19 without changes to their wording; a note of 2026-12-19 is added under each, except the item on the coefficient of ln(TPA), which was closed on 2026-12-18.

From "Cover Extension chapter: open points":

- **Crown area with no trees.** CVCW returns before it sets CRAREA to 0 when ITRN is 0 (`covr/cvcw.f:64-72`), so CRAREA keeps its earlier value. After a thinning that removes every tree, the test of CVBROW for the reset of the time since disturbance (`vcovr/cvbrow.f:530-535`) would then use the crown area from before the thinning. Probability that CRAREA is stale in that case: about 85 percent. Not run.
  - Tested on 2026-12-19 in a scratch build of FVSie: a thinning of all the trees in 2000 did not reset the time since disturbance (50 years in 2020), and a thinning to 20 square feet of basal area did. The Rmd (Time since disturbance, rule 4) now says so. With the test, I put the probability at about 95 percent.
- **Change in squared diameter.** CVCBMS computes DDS from the diameter DBH and the increment DG as (2 D DG + DG^2) / FINT (`vcovr/cvcbms.f:297`). In the call at the end of the cycle (`base/gradd.f:261`), UPDATE has already added DG / BARK to the diameter (`base/update.f:115`), so the expression is the change in squared diameter that the same increment would add to the new diameter, and not the change of the cycle. For a tree of 10 inches after an increment of 1 inch the two differ by about 10 percent (21 against 19 in square inches), and the foliage biomass by about 3 percent through the exponent 0.308847. In the calls at the start of the projection and after a thinning, D is the start-of-cycle diameter and DG the increment of the previous cycle or of the input data. Probability that the intended quantity is the change of squared diameter of the cycle: about 70 percent.
  - Note of 2026-12-19: the Rmd describes what the code does; its pointer "(see the open points)" now names section 15.
- **Intercept of the group 11 in table 8.** The GTR gives -1.63387 for Other; BINT12(11) is -2.63387 (`vcovr/cvcbms.f:77-79`). The slope BCL12(11), 1.35092, agrees. The GTR table 7 has no row for lodgepole pine, and BINT2 has 2.622505 for it, the value of Other. Probability that BINT12(11) has a typing error: about 70 percent.
  - Note of 2026-12-19: the Rmd gives no coefficient values; the code is the reference, so no change.
- **Coefficient of ln(TPA) with COVOPT of 1.** The equation for trees of 3.5 inches or more has -0.142069 (`vcovr/cvcbms.f:325`) and that of COVOPT of 2 has -0.142096 (`vcovr/cvcbms.f:355`); the GTR (.14210) agrees with the second. Probability that -0.142069 is a transposition: about 85 percent. It matters only with COVOPT of 1.
  - Closed by the user's decision of 2026-12-18 that the code is the reference: the Rmd gives the two as separate coefficients, c_5 of equation {14.4.2.1} and d_3 of equation {14.4.4.1}, and does not say that they are shared; no change.
- **Neiloid crowns.** The volume of the slabs of the shape 3 is that of an upside-down paraboloid, placed in the classes in reverse order, and for a crown that starts and ends at class limits the volumes by class are identical to those of the paraboloid (shape 4); the profile areas differ (CAREA is RAD HC / 3 against 4 RAD HC / 3, `covr/cvsum.f:440-456`). For a crown that does not start and end at class limits, the slabs of the two ends exchange places: for a tree of 95 feet with a crown ratio of 70 percent and a crown width of 20 feet (crown from 28.5 to 95 feet), the class 20 to 30 feet, which holds 1.5 feet of the crown, gets 1,512 cubic feet as a neiloid and 466 as a paraboloid. The total volume and the total profile area are right. Run with the Python implementation of the source, not with FVS. Probability that the class allocation of the neiloid is not as intended: about 80 percent.
  - Note of 2026-12-19: the Rmd describes what the code does; no change.
- **Trees per acre in CVSHAP.** CVSHAP uses OLDTPA after a thinning without testing that it is above 0, and does not use the values before a fire, while CVCBMS tests OLDTPA and ORMSQD for being above 0 and uses them after a fire too (`vcovr/cvshap.f:346-349`, `vcovr/cvcbms.f:279-286`). Probability that the difference is not intended: about 60 percent.
  - Note of 2026-12-19: the Rmd describes what the code does; no change.
- **Resetting the time since disturbance (RESETAGE).** CVBROW looks for the activity 443 and sets `SAGE = A(1)` after `CALL OPGET (I,0,KDT,IACT,NP,A)` (`vcovr/cvbrow.f:501-512`). OPGET copies at most MXPM parameters, and with MXPM of 0 it returns NPRMS as minus the number of parameters and copies none (`base/opfind.f:96-106`); A is a local array of one element that CVBROW never sets. A test with the real OPNEW, OPFIND and OPGET (activity 443 with one parameter, 25.0) gave NP = -1 and left A(1) unchanged, and with MXPM of 1 it gave 25.0. After a RESETAGE request, SAGE therefore takes whatever A(1) holds, plus the length of the cycle. The base routine RESAGE does read the parameter and changes IAGE (`base/resage.f`). Probability that the age of the request never reaches SAGE in a gfortran build: about 95 percent; what A(1) holds depends on the stack and was not observed in a full run. The GTR (p. 15) describes the intended behavior; the row SHRUBS of Table D-14 of Appendix D states what the source does.
  - Tested on 2026-12-19 in a scratch build of FVSie, with the flags of `bin/makefile`, which trap invalid and denormal operations: two runs with SHRUBS and RESETAGE (new ages 5 and 40) stopped with a floating-point exception at `vcovr/cvbrow.f:516`, the statement that adds the cycle length to SAGE (return code 136). The Rmd (Time since disturbance, rule 3) and the SHRUBS row of Table D-14 now say so.
- **Time since disturbance of 3 years and the next cycle.** When SAGE is below 3 at the start, or a thinning resets it, the call uses 3 and then subtracts 3 (`vcovr/cvbrow.f:895-899`), so the next cycle has the cycle length and not 3 plus the cycle length. Tested with the real CVBROW: an initial SAGE of 1 or 2.9 gave 10 at the end of a 10-year cycle, and an initial SAGE of 3 gave 13. Two stands that differ by 0.1 year at the start therefore differ by 3 years in the next cycle. The comment says that the subtraction is "to correspond to next cycle boundary". Probability that the step is intended: about 50 percent.
  - Note of 2026-12-19: the Rmd describes what the code does; no change.
- **Test of the thinning and OCVCUR(7).** CVBROW divides OCVREM(7) by OCVCUR(7) (`vcovr/cvbrow.f:532`). If OCVCUR(7) is 0 (a stand without volume, for example seedlings only), the quotient is 0/0, and the compiler flags of the makefile trap invalid operations. Probability that a thinning in such a stand aborts the run when the SHRUBS option is active: about 40 percent. Not run.
  - Tested on 2026-12-19 in a scratch build of FVSie: a stand of seedlings with 0 total cubic volume, thinned in 1990 with SHRUBS active, stopped with a floating-point exception at `vcovr/cvbrow.f:532` (return code 136). The Rmd (Time since disturbance, rule 4) now says so.
- **Calibration by layer and by species together.** CVIN does not stop a run that has SHRBLAYR and SHRUBHT or SHRUBPC. CVBCAL then computes the factors by species (`covr/cvbcal.f:97`), and CVBROW applies the factors in the loop of the layers and again in the loop of the species, and adds the covers of both loops to TOTLCV (`vcovr/cvbrow.f:851-869`). A test of 299 random stands (about 75 with both methods) gave the values that the source reads, with the covers multiplied by the factor twice, and the display of the calibration by layer prints values that nothing set. The behavior is certain (tested); whether a run with both occurs is not known. The keyword guide says that SHRBLAYR should not be used with SHRUBPC and SHRUBHT.
  - Note of 2026-12-19: the Rmd describes what the code does; no change.
- **Probability of occurrence of the calibrated species.** The comment of CVBCAL says that PB is reset to 1.0 when the observed cover is above 0 and to 0.0 when it is 0 (`covr/cvbcal.f:245-262`). The code never sets PB to 1.0; CVBROW sets PB to 0 for a species with an observed height or cover of 0 (`vcovr/cvbrow.f:861-865`), and for the others PB stays as predicted and the cover is the observed cover through BPCCF. The displayed probability of a calibrated species is therefore the predicted one. Probability that the comment describes the intended behavior: about 60 percent.
  - Note of 2026-12-19: the Rmd describes what the code does; its pointer "(see the open points)" now names section 15.
- **CVBCAL layers without species.** If the cumulative cover does not exceed RELPC before the 31 species are used up, NEXTSP is above 31 and CVBCAL skips to the end without setting IHT for the later layers; IHT is a local array without initial values, and the loops that follow read it (`covr/cvbcal.f:126`, `189-217`). It happened in 1 of 300 random stands in the test (a layer of 91 percent of the cover with three layers). Probability that a real stand with three layers triggers it: about 2 percent; the result of the read is undefined (an out-of-range subscript of HTINDX is possible).
  - Note of 2026-12-19: the Rmd describes what the code does; its pointer "(see the open points)" now names section 15.
- **Undefined DIAM in CVCLAS.** When the three densest height classes have 50 percent or more of the crown area and the densest class has less than 20 percent, the code goes to the label 185, which falls into the tree stages without a value of DIAM (`covr/cvclas.f:319-330`). The comment above says that the stand is all-aged and that DIAM is the diameter of the three densest classes. The constructed stand of the test (classes of 12, 12, 18, 18, 18, 11 and 11 percent) reached the path, and the debug output showed DIAM of 0.000 and the stage 7. Probability that the branch was meant to assign DIAM like the others: about 85 percent. Share of real stands that reach it: not known.
  - Note of 2026-12-19: the Rmd describes what the code does; its pointer "(see the open points)" now names section 15.
- **Twig units.** TWIGS is multiplied by 10.76387, the number of square feet in a square meter (`vcovr/cvbrow.f:813`), and the display says twigs per square foot (`covr/cvout.f:377-388`). The factor 0.8921791 of the biomass is the correct multiplier from kilograms per hectare to pounds per acre. If the equation of Irwin and Peek (1979) gives twigs per square meter, the conversion to square feet divides by 10.76387; the paper is not in the repository and its unit was not checked. Probability that the conversion of the twigs has the wrong direction: about 60 percent.
  - Closed by the user's decision of 2026-12-18 that the code is the reference: equation {14.8.8.2} multiplies by the factor and gives the unit of the display (twigs per square foot), as the code does; no change.
  - Note of 2026-12-19: moved here as a possible error of the code; the Rmd follows the code, and its pointer "(see the open points)" now names section 15.

### From section 13: Keywords

The items were moved here on 2026-12-19 without changes to their wording; a note of 2026-12-19 is added under each.

From "Program Control keywords: open points":

- CYCLEAT with NCYC at MAXCYC: subroutine FVS keeps NCYC at MAXCYC but still shifts the boundaries up by one (`base/fvs.f:124-129`), which overwrites the last boundary, so the end year of the projection would move earlier. The text of "Initialization tasks" that says the last year is not changed holds below MAXCYC. Probability that the end year changes at MAXCYC: about 80 percent; not run.
  - Note of 2026-12-19: tested in a scratch build of FVSie: NUMCYCLE 40 ended in 2390, and NUMCYCLE 40 with CYCLEAT 1995 ended in 2380, so the end year moves earlier; the comment of `base/fvs.f` says that the end is not changed. The Rmd (Initialization tasks) now says so.
- RQSSTG, the entry of ISSTAG that requests the structural class calculation without the keyword, is called by no statement of the repository.
  - Note of 2026-12-19: no change to the Rmd.

From "Stand and Tree Information keywords: open points":

- MODTYPE: the comment of the option says that the CR and ORGANON variants use field 1 as the model type, but the statements store it only when VARACD is CR (`vbase/initre.f:3745-3765`); the ORGANON model type is set by ORGINFO. Probability that the comment is out of date: about 90 percent.
  - Note of 2026-12-19: the Rmd (MODTYPE paragraph) gives the code and the comment; no change.
- **GROWTH sets FINT and FINTH but not IFINT and IFINTH.** The statements that set the integer variables are comments (`vbase/initre.f:855-857`, `861-864`), while the database path sets both (`vdbsqlite/dbsstandin.f:700-710`). The REGENT calibration uses IFINTH (`ne/regent.f:117`, and the same statement in the other variants whose regent.f contains IFINTH), and the same subroutine scales with FINTH (`ne/regent.f:426`), so a GROWTH field 4 other than 5 gives two different periods in the calibration of the small tree height growth. DGDRIV tests IFINT for 0 and stores it in ICL6 (`ne/dgdriv.f:356`, `642`, `702`). Probability that the keyword path is unintended: about 80 percent.
  - Note of 2026-12-19: the Rmd (GROWTH) says that the integer variables are not set; no change.
- **GROWTH and the PARMS format.** The guide says that the PARMS format is allowed. The GROWTH option of INITRE does not test IPRMPT and does not call OPNEWC (`vbase/initre.f:851-882`), as the scheduled keywords do, so a PARMS expression would not be evaluated. Probability that PARMS has no effect for GROWTH: about 85 percent.
  - Note of 2026-12-19: the Rmd (Compiling the PARMS notation) now says that GROWTH is not an activity and that INITRE does not call OPNEWC for it.
- **SITECODE thresholds.** A species group and the all-species form set SITEAR when field 2 is above 5, a single species when it is above 7, and DUNN is called when field 2 is 7 or less (`vbase/initre.f:3345`, `3354`, `3378`, `3397`). For a group or for all species, a field 2 of 6 or 7 sets SITEAR to 6 or 7 and also calls DUNN. Probability that the different thresholds are unintended: about 70 percent.
  - Note of 2026-12-19: the Rmd (SITECODE) gives the thresholds of the code; no change.
- **SETSITE and the site species.** GRINCR sets ISISP and LSITE only when the species of SETSITE is a group (`base/grincr.f:122-126`); SITECODE sets them for a single species also (`vbase/initre.f:3370-3372`). Probability that the difference is intended: about 60 percent.
  - Note of 2026-12-19: the Rmd (SETSITE) follows the code; no change.
- **DESIGN sampling weight of 0.** The DESIGN record sets SAMWT to IPTINV when SAMWT is 0 or less and IPTINV is above 0 (`vbase/initre.f:806`), and PROCESS sets it only when SAMWT is negative (`vbase/initre.f:337`). A SAMWT of 0 with no number of plots keeps 0 and writes 0 to the database. Probability that the 0 case is unintended: about 70 percent.
  - Note of 2026-12-19: the Rmd (DESIGN field 6) gives the code; no change.

From "Growth and Mortality Modifiers keywords: open points":

- **TOPKILL field 6 has no default in the code.** The guide gives a default of 1.0 (Table D, TOPKILL). INITRE sets field 6 to 1.0 for HTGSTOP only (`vbase/initre.f:1369-1371`), so for TOPKILL a blank field is 0, PKIL is 0 and HTGSTP skips every record (`base/htgstp.f:110-111`). Tested: TOPKILL with probability 1.0 and field 6 blank gave a tree list identical to the run without the keyword; field 6 of 0.3 reduced the end-of-cycle height of tree 7 from 50.7 to 39.3 feet, which is 38.0 x 0.7 + 12.7 (the height at the start of the cycle reduced, and then the growth of the cycle added). Probability that the guide default is wrong for this code: about 95 percent.
  - Note of 2026-12-19: the Rmd (Selection of the trees, HTGSTOP and TOPKILL) says that a blank field 6 is 0 for TOPKILL, so no record is affected; no change.
- **HTGSTOP echo says "lost"; the value is the proportion retained.** HTGSTP multiplies HTG by PKIL (`base/htgstp.f:120`), and the guide says field 6 is the proportion retained. The record that INITRE writes to the output file says "AVERAGE PROPORTION OF HEIGHT GROWTH LOST" (`vbase/initre.f:1386-1391`). Tested: field 6 of 0.5 reduced a height growth of 12.7 feet to 6.3 feet. The echo of TOPKILL writes the same "HEIGHT GROWTH LOST" line before its "HEIGHT LOST" line, although TOPKILL does not change HTG. Probability that the labels are wrong: about 95 percent.
  - Note of 2026-12-19: the Rmd (AVEPRB of HTGSTOP) gives the proportion retained and the echo; no change.
- **PRMFROST field 2.** The guide gives a default of 0 for field 2; INITRE writes an error and skips the record when it is blank (`vbase/initre.f:6348-6351`). The echo writes OFF for any value other than 1 (`vbase/initre.f:6358-6359`), but GRINCR leaves LPERM unchanged for a value other than 0 or 1 (`base/grincr.f:205-213`). The keyword is processed by GRINCR in all variants and used only in AK. Read from the source, not run; probability about 90 percent.
  - Note of 2026-12-19: the Appendix D row of PRMFROST now gives the code: field 2 required, 0 and 1 the only values that change the setting, the echo OFF for other values.
- **CUTS uses the CCADJ crown area difference for every stocking thinning.** The statements that calculate CRADIF have no test of the thinning type (`vbase/cuts.f:849-886`). When CCCOEF or CCCOEF2 is not 1, the test SDIC + CRADIF > CSDI (`vbase/cuts.f:869`) is made for THINSDI, THINRDEN, THINRDSL and THINPT as well as for THINCC, although CRADIF is calculated from a target that is a cover only for THINCC. For the other types the residual and the amount to remove are not changed by CRADIF, so the effect is limited to the test: when SDIC is not above CSDI but SDIC + CRADIF is, the request goes through the branch with a zero or negative amount to remove, and then CUTEFF = REMOVE / SDIC (`vbase/cuts.f:888`) divides by SDIC. With CCC below 0.5 and no stocking in the class, SDIC is 0 and CRADIF is above CSDI, so the division is by zero, which the compiler flags of the makefile (`-ffpe-trap=zero`) would stop. CRADIF is 0 when CCC is 1. Read from the source, not run; probability that the use for the other types is unintended: about 70 percent; probability that a run with CCC below 0.5 stops: about 40 percent.
  - Note of 2026-12-19: the Rmd (THINCC and CCADJ) describes CRADIF for THINCC; no change.
- **SDICALC has unreachable statements.** `CALL ERRGRO (.TRUE.,16)` follows an unconditional `GO TO 10` (`vbase/initre.f:6010-6011`). Probability that it is dead code: about 90 percent.
  - Note of 2026-12-19: no change to the Rmd.

From "Thinning keywords: open points":

- **THINQFA target units.** The comment of the INITRE block says that a first character of 0 or less on the supplemental record is a trees per acre target and 1 or less is a basal area target (`vbase/initre.f:6055-6059`); the statements store 0 as the basal area target, 1 as the trees per acre target and more than 1 as the SDI target (`vbase/initre.f:6062-6075`), and CUTS reads them in the same way (`vbase/cuts.f:683-700`). The header of CUTQFA gives the codes 1, 2 and 3 for the basal area, trees per acre and SDI targets (`base/cutqfa.f:17-19`, `30`). Probability that the statements of INITRE and CUTS are right and the comments are out of date: about 90 percent.
  - Note of 2026-12-19: the Rmd (THINQFA) gives the statements and says that the comment has the other order; no change.
- **CONTRL.F77 default of EFF.** The comment of EFF in `common/CONTRL.F77` says that INITRE sets it to 0.98; GRINIT sets it to 1.0 in all the variants (`ne/grinit.f:170`), as the guide says for CUTEFF. Probability that the comment is out of date: about 95 percent.
  - Note of 2026-12-19: no change to the Rmd.
- **THINAUTO and the other thinnings.** CUTS tries the automatic thinning only in a cycle in which no request with a code from 223 to 237 is scheduled (`vbase/cuts.f:397-398`), so a THINPRSC, THINDBH or THINHT request suppresses it for the cycle even if the request is later deleted for some reason. Probability that this is intended: about 70 percent.
  - Note of 2026-12-19: the Rmd (Automatic thinning) gives the test of the codes 223 to 237; no change.

From "Volume keywords: open points":

- **Scheduled BFVOLUME of one species.** When the species field names one species and field 1 is above 0, INITRE assigns BFTOPD at once if field 4 is given, and does not fill field 4 from BFTOPD when it is blank (`vbase/initre.f:2265`); the other fields, and the group and all-species branches, fill a blank field from the current value. A field 4 that is given therefore changes the top diameter at the read time and not at the scheduled time, and a blank field 4 is stored as 0 in the request. In the NE run, a request for cycle 2 with field 4 equal to 8 showed BFTOPD 8.00 in the VOLKEY debug output of cycle 0, and a request with a blank field 4 showed 7.60 (the default) in cycle 0 and 0.00 in the call of cycle 2; VOLS then raises the top diameter to 2.0 inches (`ie/vols.f:106-109`). Probability that this is a coding slip: about 90 percent.
  - Note of 2026-12-19: the Rmd (Merchantability standards) now gives this exception, with the NE run.
- **VOLUME, MCDEFECT, BFVOLUME and BFDEFECT between IF and THEN.** INITRE goes to the immediate form when field 1 is blank or 0, before any test of an open event, so a record without a date in an IF block changes the arrays when it is read. SDEFET tests `LNOTBK(1) .OR. LOPEVN` (`base/sdefet.f`), but INITRE calls SDEFET only when field 1 is above 0, so the LOPEVN test cannot be true there. In the NE run, a VOLUME record and an MCDEFECT record in an IF block with the condition AGE GE 500 changed the volumes of the inventory year. BFVOLUME and BFDEFECT have the same structure and were not run. The event monitor guide may say that these keywords can be conditional; I did not check it. Probability that the behavior is not intended: about 70 percent.
  - Note of 2026-12-19: the Rmd (When a change takes effect) gives the immediate form between IF and THEN; no change.
- **Scheduled VOLUME outside CS, LS, NE and SN.** VOLKEY assigns SCFMIND, SCFTOPD and SCFSTMP from the fields 8 to 10 in every variant (`base/volkey.f:124-126`), and INITRE fills a blank among them only in CS, LS, NE and SN (`vbase/initre.f:1977-1982`), so the other variants get 0 in the three arrays. The arrays are used by NATCRS only for the regions 8 and 9 and with FIAVBC (`vvolume/fvsvol.f:193-197`, `244-259`). Probability that this has no effect on the results: about 90 percent.
  - Note of 2026-12-19: the Rmd (Merchantability standards) gives the code; no change.
- **DEFECT after FIAVBC.** For a DEFECT type of 0 or blank, INITRE sets LCVOLS and LBVOLS to true before it skips the cubic foot part (`vbase/initre.f:4213-4214`), so the labels USER TOTAL, USER MERCH and USER CUBIC SAW appear in the tables after FIAVBC although no cubic foot setting was changed. MCFDLN and MCDEFECT set LCVOLS only after the FIAVBC test. Probability that this is a slip: about 80 percent.
  - Note of 2026-12-19: no change to the Rmd.
- **Log of a zero volume.** In `ie/vols.f`, VOLCOR is computed with ALOG(TEMVOL) before the test of a zero TEMVOL (`ie/vols.f:303-308`; the same order in `canada/on/vols.f:195-201`). TEMVOL is the pulpwood part (MCFV minus SCFV) in CS, LS, NE and SN, so it can be 0 for a record with merchantable volume. With MCFDLN values other than 0 and 1 and the floating point trap of the makefile (`-ffpe-trap=zero`), a zero TEMVOL could stop the run. Not run. Probability that a run stops in practice: about 10 percent.
  - Note of 2026-12-19: no change to the Rmd.

From "Cover keywords: open points":

- **CANOPY field 1 and the age of the trees.** A field 1 of 1 selects the foliage biomass equations with tree age. CVCBMS computes the age as ITRE(i) + IY(ICYC+1) - IY(1) (`vcovr/cvcbms.f:302`), and ITRE is the plot number of the tree (`common/ARRAYS.F77:185`), so the result is not an age. The comments say that the option is not used because the model does not carry tree ages (`covr/cvin.f:16`, `vcovr/cvcbms.f:304-305`). Probability that COVOPT of 1 gives meaningless foliage biomass: about 90 percent.
  - Note of 2026-12-19: the CANOPY row of Table D-14 gives the code; no change.
- **SHRUBHT without the end entry.** When the four supplemental records of SHRUBHT have no -999, the statements continue into the code of SHRUBPC (`covr/cvin.f:334-335`), which reads four more records as cover data, including a SHRUBPC keyword record that follows. Probability that this happens as read: about 85 percent. Not run.
  - Note of 2026-12-19: the SHRUBHT row of Table D-14 gives the code; no change.
- **Fields 3 and 4 of SHRUBS.** CVIN does not check the physiographic and disturbance codes (`covr/cvin.f:216-242`), and they index the arrays PPHYS and PDIST (`covr/cvscon.f:492-493`) and TDTSD, H11DTS and H16DTS (`vcovr/cvbrow.f:289-291`, `572`, `622`, `631`). I did not look for a check in the other routines of the extension. Probability that a value outside 1 to 5 (physiographic) or 1 to 4 (disturbance) is not rejected: about 85 percent.
  - Note of 2026-12-19: the SHRUBS row of Table D-14 says that the fields 3 and 4 are not checked; no change.

From "Appendix D, section Other: open points":

- xSALVAGE (position 30): the name begins with a lower-case x, KEYRDR does not change the case of the keyword (`base/keyrdr.f:132`) and FNDKEY compares exactly, so only a record that begins with xSALVAGE reaches the option (`vbase/initre.f:1281-1283`), which sets ICFLAG to 229 and joins the code of THINPRSC. Whether the x disables the keyword on purpose is not stated in the source.
  - Note of 2026-12-19: the xSALVAGE row of Table D-19 gives the code; no change.
- Only the metric copy of the fire code has the keywords USECFIM and CFIMCALC (`metric/fire/base/fmin.f:55-56`, 56 names against 54 in `fire/base/fmin.f`). The metric copy of the database code has 39 names against 43; it lacks VBCSUMDB, VBCTRLDB, VBCCUTDB and VBCATRDB.
  - Note of 2026-12-19: no change to the Rmd.
- PCTVRCST reads field 4 as the largest diameter (`realFields(4)`, `econ/ecin.f:469`) and passes the same field as text to `ratesAndDurations` (`charFields(4)`, `econ/ecin.f:471`). HRVVRCST, which has the same diameter fields, reads the rates from field 5 (`econ/ecin.f:201-203`), so the use of field 4 in PCTVRCST may be an error. Probability that it is an error: about 60 percent.
  - Note of 2026-12-19: the PCTVRCST row of Table D-13 gives the code; no change.

### From section 14: Appendix B (Stand Visualization)

The items were moved here on 2026-12-19 without changes to their wording; a note of 2026-12-19 is added under each.

From "Appendix B (Stand Visualization) findings":

- Code comment conflict: `svsnage.f` says snags under 1 inch are removed in SVOUT; SVOUT keeps them and drops a snag only when its height reaches 0.
  - Note of 2026-12-19: the Rmd (Appendix B) follows the code (snags are dropped when their height reaches 0); only the comment differs.
- In `fmsvout.f` the blocks that subtract fallen-snag volume from the CWD pools are disabled (`if (i.lt.0)`); the SVCWD header still describes a subtraction of fallen snag volumes.
  - Note of 2026-12-19: the Rmd (Appendix B) does not describe a subtraction; no change.

## Earlier location of each section

Lines are those of `OpenQuestions.md` at commit a905a3a.

| Earlier section | Earlier line | Now in |
|---|---|---|
| Pre-cycle accuracy pass (Chapters 1-3) | 5 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Batch C: variant dependence | 7 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Batch D: needs verification | 11 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| SQLite-first rewrite | 22 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Chapter 11 (Database Input and Output Extension) | 26 | 9. Database extension (Chapter 11 and Appendix C) |
| Batch E: stale references | 40 | 14. Literature Cited (Chapter 15) and Appendices A and B |
| Other open items | 46 | 1. General and process items |
| Cycle phase (Chapter 4) vs code | 52 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Chapter 5 (Projection Summarization Phase) vs code | 61 | 5. Output, option processing and event monitor (Chapters 5 to 7) |
| Chapter 6 (Option Processing Logic) vs code | 67 | 5. Output, option processing and event monitor (Chapters 5 to 7) |
| Chapter 7 (Event monitor logic) vs code | 72 | 5. Output, option processing and event monitor (Chapters 5 to 7) |
| Process notes | 78 | 1. General and process items |
| Chapter 8 (Stop/restart and the FVS API) vs code and rFVS | 82 | 6. Stop and restart and the FVS API (Chapter 8) |
| Chapter 10 (Regeneration establishment in FVS variants) vs code | 90 | 8. Regeneration establishment (Chapter 10) |
| Chapter 9 (ORGANON-FVS variants) findings | 97 | 7. ORGANON-FVS variants (Chapter 9) |
| Chapter 13 (Literature Cited) findings | 106 | 14. Literature Cited (Chapter 15) and Appendices A and B |
| Appendix A (source organization) findings | 112 | 14. Literature Cited (Chapter 15) and Appendices A and B |
| Appendix B (Stand Visualization) findings | 117 | 14. Literature Cited (Chapter 15) and Appendices A and B |
| Upstream sync of October 2026 (merge f05b028): code concerns and open items | 126 | 1. General and process items |
| Chapter 11 Complete List of FVS Database Output Tables (rebuilt as one row per table) | 144 | 9. Database extension (Chapter 11 and Appendix C) |
| Appendix C (database output table reference) findings | 153 | 9. Database extension (Chapter 11 and Appendix C) |
| Chapter 11 mechanisms (Case Management and Run-Time Behavior; column matching and data types) | 182 | 9. Database extension (Chapter 11 and Appendix C) |
| Figure 11-2 (Database processing during a run) | 201 | 9. Database extension (Chapter 11 and Appendix C) |
| Diameter increment sequence (Growth, Update and Stop point 5 sections) | 208 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| National Scale Volume and Biomass (NSVB) section and the volume subroutine description | 244 | 4. Volume |
| Height-diameter calibration and height dubbing (CRATET) | 258 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Crown ratio dubbing (CROWN, DUBSCR, CRATET) | 277 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Growth calibration (DGDRIV, REGENT), randomization and multipliers | 303 | 2. Program structure, initialization and calibration (Chapters 1 to 3) |
| Mortality (MORTS and the distribution subroutines) | 330 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Large-tree diameter and height increment, small-tree height increment (DGF, AUTCOR, DGSCOR, HTGF, REGENT, SMHTGF, SMHGDG) | 358 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Large-tree diameter increment section (4.2.1.1.1) rewrite: tracker and open points | 392 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Large-tree height increment section (4.2.1.1.2) rewrite: tracker and open points | 424 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Mortality section (4.2.1.4) rewrite: tracker and open points | 457 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Small-tree diameter increment section (4.2.1.2.3) rewrite: tracker and open points | 490 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Small-tree height increment section (4.2.1.2.4) rewrite: tracker and open points | 527 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Crown ratio change and crown width (CROWN, GEMCR, CWIDTH, CWCALC) | 563 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Record tripling and fertilizer (Chapter 4.3) | 592 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Stand density, CCF, SDI and relative density (Chapter 4.9) | 605 | 3. Projection cycle: growth, mortality, crowns, tripling and density (Chapter 4) |
| Paragraph "ORGANON height calibration" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 626 | 7. ORGANON-FVS variants (Chapter 9) |
| Paragraph "ORGANON crown ratio dubbing" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 636 | 7. ORGANON-FVS variants (Chapter 9) |
| Paragraph "ORGANON tripling" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 644 | 7. ORGANON-FVS variants (Chapter 9) |
| Paragraph "Regeneration record allocation" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 651 | 8. Regeneration establishment (Chapter 10) |
| Paragraph "Code update ideas" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 659 | 8. Regeneration establishment (Chapter 10) |
| Paragraph "Volume timing" of the section "Stand density, CCF, SDI and relative density (Chapter 4.9)" | 669 | 4. Volume |
| Stop point 8 option | 675 | 6. Stop and restart and the FVS API (Chapter 8) |
| ORGANON PREPARE: EDIT checks | 822 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON DGCALIB: open points | 859 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON first cycle and restart: open points | 870 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON .INP file: open points | 877 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON audit tracker | 885 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON FVS-side hooks (batch B1): open points | 906 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON growth-cycle checks (batch B2): open points | 917 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON height growth (batch B3): open points | 926 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON crown growth and crown closure (batch B4): open points | 938 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON mortality (batch B5): open points | 947 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON RAP routines (batch B6): open points | 958 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON OSU volume (batch B7): open points | 966 | 7. ORGANON-FVS variants (Chapter 9) |
| ORGANON keywords, output and stored state (batch B8): open points | 977 | 7. ORGANON-FVS variants (Chapter 9) |
| Wood quality and pruning code (batch B9): open points | 992 | 7. ORGANON-FVS variants (Chapter 9) |
| Program Control keywords: open points | 1001 | 13. Keywords (keyword sections of the text and Appendix D) |
| Appendix D: Keywords: open points | 1015 | 13. Keywords (keyword sections of the text and Appendix D) |
| Appendix D, section Other: open points | 1026 | 13. Keywords (keyword sections of the text and Appendix D) |
| Stand and Tree Information keywords: open points | 1039 | 13. Keywords (keyword sections of the text and Appendix D) |
| Growth and Mortality Modifiers keywords: open points | 1056 | 13. Keywords (keyword sections of the text and Appendix D) |
| Thinning keywords: open points | 1069 | 13. Keywords (keyword sections of the text and Appendix D) |
| Volume keywords: open points | 1082 | 13. Keywords (keyword sections of the text and Appendix D) |
| Cover keywords: open points | 1097 | 13. Keywords (keyword sections of the text and Appendix D) |
| Cover Extension chapter: open points | 1109 | 12. Cover Extension (Chapter 14) |
| Economics Extension chapter: open points | 1135 | 11. Economics Extension (Chapter 13) |
| Regeneration audit tracker | 1147 | 8. Regeneration establishment (Chapter 10) |
| Regeneration chapter: open points | 1169 | 8. Regeneration establishment (Chapter 10) |
| FFE audit tracker | 1299 | 10. Fire and Fuels Extension (Chapter 12) |
| FFE chapter: open points | 1317 | 10. Fire and Fuels Extension (Chapter 12) |
| FFE overwrites flagged (negative) crown ratios with 1 percent: problem and potential solutions | 1409 | 10. Fire and Fuels Extension (Chapter 12) |

