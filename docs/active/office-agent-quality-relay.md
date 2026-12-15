# Office creator quality relay

**Mission.** Build the best editable Office creator we can for agents, especially eve and Vatson Office. Target the quality of carefully authored Word, Excel and PowerPoint documents. The founder rejected the current examples as visually weak and requested an identical-prompt library versus independent-tools comparison.

**Run.** 2026-12-15. Duration 12 hours from launch. Branch `feat/office-agent-quality-relay`, worktree `/private/tmp/voffice-relay-1215`. Started from origin/main `c462b3a`, then fast-forwarded the already prepared integration `6f09d6d` (PRs #48/#49 and render evidence). Draft PR https://github.com/vatson-ai/vOffice/pull/50.

**Scope.** All public office packages, schemas, compilers, style/layout, review/repair, eve tools, examples, evals and documentation. Architecture changes, new languages and local experiments are authorized when a measured benefit warrants them. Prefer a working increment to a speculative rewrite. Preserve native editable text, tables, formulas and charts. Same-prompt comparison is the first deliverable, not an optional sidetrack.

**Ends when.** Twelve-hour time budget, or the relay's safety stop. This is a timed improvement run, not a claim that "best" is a finite executable criterion.

## For the founder

- No routine questions during the run; founder is asleep. Record blockers here and continue independent work.
- npm 0.3.0 was published successfully through OIDC at https://github.com/vatson-ai/vOffice/actions/runs/49413712285. 0.3.1 remains unpublished; PRs #48 and #49 contain pending docs/security fixes. Main pushes were rejected by GitHub rules. No bypass or merge authorized for this relay.
- The public GitHub repository is vOffice; v-office rename remains pending. New office-spec trust grant was created, the other nine new-name grants and rename are not completed. Existing repository grants remain. Do not perform auth/publish/rename work during this quality relay.
- Full original private history and logo approval remain separate. Do not force-push or import private source history.
- The named `load_workspace_dependencies` tool and command were unavailable. All three independent references were built with the verified local managed bundle. The spreadsheet skill documents that cache fallback. Word and PowerPoint also used the bundled authoring or validation tools via local paths. Microsoft Office desktop edit/save behavior remains unverified.
- In-app browser discovery returned no available browser. The local headless Chrome process exited 133 after reporting macOS power notification and DNS configuration errors. Gallery verification covered HTML nesting, navigation targets, six download paths, and all 17 image paths and dimensions. Live browser layout remains unverified.
- No Notion connector was available at launch; the pending record below must not be reported as synced.

## Health

- On 2026-12-15 the founder resumed the supervised relay. The prior supervisor exited after 79 seconds. The STOP marker was archived, and the gpt-6.2-sol preflight passed. This run uses that model with automatic approval review.
- The resumed branch completed all three independent references and passed source parity and OOXML validation for both comparison arms.
- The six-file gallery and both common-render passes are complete. All six Office files are preserved from the original captures.
- Before recovery, the relay stopped at founder request after startup failed: configured CLI model gpt-6.3-astra is not available for this ChatGPT CLI account. No worker implementation commits were produced. The original STOP and CLI failure are historical. Permission bypass was not enabled.

- Inherited integration at 6f09d6d previously passed build/docs build/README typecheck. 0.3.1 packed-consumer tests previously passed and audit was clean; rerun in this worktree before relying on them.
- Fresh relay dependency installation completed with Node 24 and the frozen lockfile; log /private/tmp/voffice-relay-install.log. Initial sandbox network failure was retried with approved network access.
- Existing scorecard rendered 3/3 briefs successfully, but demonstrated only structural validity, not visual parity. Existing images in docs/assets/quality-031/ are baseline evidence, not proof of new work.

## Standing rules

- Read .claude/relay.md. Never merge, push protected branches, publish packages, rename the repo, touch production, provision paid services or send external messages. Branch pushes/draft PR updates are authorized.
- No permission bypass. Automatic approval review rejection is a blocker; record the reason, then choose another in-scope unit. No questions to the sleeping founder.
- Always assert branch in the same commit command, add explicit paths, never discard others' changes. Do not touch the private application checkout or other worktrees.
- No new code comments; keep existing unrelated comments. Frozen API meanings and existing package names/import paths stay compatible. Additive fields/new APIs preferred.
- The current editable OOXML stack is a starting point, not a sacred architecture. Use a short measured spike before replacing a backend. Compare quality, editability, latency, dependencies and migration costs; do not leave multiple half-built engines.
- Every factual claim comes from supplied data or is labelled as an assumption. Service share is 111/242 =45.87%; sample growth/margin baselines are unsupported. Both comparison arms must use the same corrected facts.
- Agent-produced bytes and hand-written specs are different evidence. Do not call a fixture an actual eve/model run. Never print credentials or copy env secrets to docs or outputs.
- Render every final page/slide/sheet and inspect the actual images; no delivery based only on package validity. Separate correctness, editable structure, readability and aesthetic judgments. Do not claim universal superiority.
- Keep an untouched public 0.3.0 baseline, an independent reference, and improved candidate outputs with versions and prompts. Save editable files and paired visual evidence under docs/assets/office-quality-relay/; report as built/proven, with Notion still pending until actually synced.
- If three items are built but not proven, prove one before adding another feature. No idle commits to keep the timer running.
- Run tests with at most two workers, serial expensive builds. Do not weaken gates or benchmarks. Changesets stay patch-scoped for compatible 0.3.x work; do not publish or bump all packages speculatively.
- User desktop LibreOffice exists for the library pipeline; independent artifact skills specify their own managed runtimes and those rules must be respected. Browser runtime previously listed no browsers; do not claim live browser evidence without getting it.

## Backlog

- [x] 1. Freeze shared briefs and numerical source JSON from scripts/samples.mjs for the policy, H1 2027 cash plan and five-slide Harbor Bikes deck. Recalculate 111/242 service share and remove or clearly label unsupported prior-period/margin claims consistently for both methods. Check exact content parity.
- [x] 2. Install public Office packages at 0.3.0 in an isolated consumer. Build the first three editable files with the library. Record installed versions, dependency audit and exact authoring inputs. Do not silently substitute workspace builds.
- [x] 3. Create three independent reference files with the available document, spreadsheet and presentation skills/tools using the identical brief/data. Read their SKILL.md and obey runtime rules. If the managed runtime is unavailable, state that precisely and do not claim a native-tool comparison occurred. Complete the best honestly labelled independent reference possible within available tools.
- [x] 4. Render all six files, inspect every page/sheet/slide, and produce a local side-by-side HTML gallery plus concise findings and downloadable editable files. Keep public baseline, independent reference and improved candidate distinct. Gate facts/formulas/editability separately from visual judgment.
- [x] 5. Fix sample factual inconsistencies in scripts/samples.mjs with independently derived totals and shares; regression-test source facts and regenerate the shown samples.
- [x] 6. Improve scorecard evidence in scripts/scorecard/run.ts to readable resolution, all-page coverage and honest structural-versus-visual reporting. Seed tiny type, whitespace and alignment defects; record which require human judgment.
- [x] 7. Add optional document design controls to office-spec/document.ts and office-compile/docx/compile.ts for typography, margins, heading rhythm and title presentation. Keep existing API/default contracts stable. Render policy and long-report regressions.
- [x] 8. Improve DOCX tables: deliberate widths/padding, readable body, repeated headers and safe page flow. Verify long tables, heading-orphans and preserved text/numbering in actual rendered files.
- [ ] 9. Add document render-review-repair support alongside current deck/workbook review. A seeded page-break defect must produce actionable findings and repair without losing content.
- [ ] 10. Add optional workbook row heights and usable dashboard spacing in spec/workbook.ts and xlsx compiler. Verify custom rows, native charts, formulas and print extents.
- [ ] 11. Fix workbook chart geometry to account for actual column widths and row heights instead of constant pixel assumptions. Test unequal columns and full-chart print bounds.
- [ ] 12. Create an agent-ready financial workbook recipe with input separation, summary, formula-backed outputs and clear cash trend. Changing growth must update dependent values and chart caches without errors.
- [ ] 13. Improve content-sensitive deck layout and chart/stats proportions in pptx compiler/layout. Test long titles, labels, one/two stats and both aspect ratios with real renders.
- [ ] 14. Report unreadable slide density rather than silently shrinking text. Suggest splits, retain every fact, and verify an improved two-slide output with a declared readable type scale.
- [ ] 15. Strengthen native chart clarity for multiple series, negatives, long categories and units. Keep charts editable and verify source values, baselines and labels.
- [ ] 16. Grade actual agent-produced file bytes in examples/fixture-agent/evals/live/quality.eval.ts, not a reconstruction from the last input. A corrupted saved result must fail.
- [ ] 17. Require create-preview-repair-final-file coverage in eve quality evals. Severe findings must fail, final delivered bytes must be the reviewed bytes, and repairs must stop at a bounded round limit.
- [ ] 18. Make office-tools/src/inspect.ts accurately state structural estimates versus visual checks. No "ready to deliver" claim solely because approximate checks found nothing.
- [ ] 19. Expose inspected/omitted preview page coverage and continuation. A nine-slide deck with a defect only on slide nine must not get an unqualified pass after inspecting six.
- [ ] 20. Keep relevant layout findings after LibreOffice workbook recalculation. Test provenance/context handling in preview without suppressing new-file warnings.
- [ ] 21. Ensure all format-specific playbooks reach eve in the published tarball and are discoverable on demand. Prove packed-consumer skill access for all three formats.
- [ ] 22. Improve agent guidance to permit useful derived summaries and calculated conclusions while rejecting invented facts. Verify exact briefs, full coverage and no fabricated baseline numbers.
- [ ] 23. Add bounded document/deck content summaries and first-class layout repair operations where absent. Preserve unrelated OOXML parts, charts and formulas; render seeded fixes.
- [ ] 24. Prove eve create-save-preview-attachment delivery and expose a quality report separating engine baseline, agent-generated result and independent reference. Verify hashes/media types, include English/Hungarian and missing-data cases where time permits.
- [ ] 25. Align deck action-list owner and due-date fields to common columns while preserving long names and dates. The public Harbor Bikes baseline shows the due date starting at three distinct positions.
- [ ] 26. Check exported workbook chart caches and live range bindings separately in the scorecard. An independent draft contained the correct formulas and chart links but had zero cached points, which left the chart area blank in the sheet preview.
- [ ] 27. Check the default print PDF as well as a full-sheet preview in workbook review. The reference fits in the full-sheet capture but its default portrait export splits the table and linked chart before May. Add a regression for the split and report the affected range or drawing.
- [ ] 28. Clarify the expense sample's receipt instructions. The procedure says to keep and attach every receipt while the spending table requires an office-supply receipt only above $25. Verify the revised procedure against all receipt rules in a candidate and retain the original comparison captures.
- [ ] 29. Report workbook print coverage by worksheet. The scorecard cash plan has two PDF pages for Inputs and Plan, while the coverage table gives only a total. Use fixtures with a sheet spanning two pages, a hidden sheet and a restricted print area to verify the reported coverage.
- [x] 30. Reduce the spacer after captionless DOCX tables. The policy gap fell from roughly 28 pt to 16 pt, and two adjacent borderless tables in the register remain distinct.
- [ ] 31. Evaluate a native span for computed Word totals labels across adjacent empty cells. The register's two-line “Total minutes” label has unused neighboring cells. Check totals tables with several numeric columns and intervening populated cells before changing the layout.

## Comparison evidence

- Iteration 1 froze the shared source and verified public 0.3.0 outputs with independent Decimal calculations, native OOXML checks and inspection of all seven 150 DPI images. See [the comparison evidence and reproduction commands](../assets/office-quality-relay/README.md).
- Node 24 workspace build, compiler and renderer typecheck, and 338 compiler plus 117 renderer tests passed with at most two Vitest workers. The initial compiler test run raised nine missing Poppler sibling errors. Using the full local Poppler suite resolved them while keeping managed LibreOffice for the tests.
- Docs generation and typecheck passed. The normal docs build hit a Turbopack worker port restriction even after its font downloads succeeded. The Webpack docs build passed with existing Fumadocs dynamic-import cache warnings. Code, naming, repository and secret checks passed.
- The three public files use original 0.3.0 npm tarballs with no overrides. Capture the reference files with the same shared data and distinguish rendering evidence from end-user application behavior.
- A second isolated install reproduced the exact lockfile and all seven PNGs byte-for-byte. npm 11's clean-install check rejected the missing optional IronCalc musl entries. The documented reproduction verifies that a normal install leaves the lockfile unchanged.
- Iteration 2 captured three independent editable files and inspected all seven reference images. Word used python-docx 1.2.0 and the skill renderer. Excel and PowerPoint used the managed Artifact Tool 2.8.59, with saved files reimported before rendering. The workbook changed June cash to $107,440.00 at 0% growth in a test copy. Both arms passed the shared source check and all 168 XML parts passed schema and semantic validation.
- The first reference workbook chart had empty caches despite valid range links. Seeding its cache from the calculated range preserved both the links and the visible line. The first Word schema pass caught a missing cell shading attribute and the default template's incomplete zoom setting. Both were fixed and the policy was rendered again.
- Reference script syntax checks, code checks, naming checks, repository checks and secret scanning passed. No workspace library package changed.
- Iteration 3 built the [local comparison gallery](../assets/office-quality-relay/gallery.html) with the six editable files and inspected all 17 images from common LibreOfficeDev and Poppler runs. Eight images matched earlier renders pixel-for-pixel. The HTML passed static link, markup, download and image checks.
- Independent formula and source checks passed for both arms. OOXML validation again passed across 168 XML parts with zero errors and warnings. Code, naming, repository and secret checks passed under Node 24. No package implementation changed.
- The reference sheet's grouped assumptions work at full width, but default print puts May, June, H1 totals and the right of the chart on page two. The public workbook fits on one landscape page. Compare the full-sheet view and the default print export when judging layout.
- Iteration 4 regenerated the [repository samples and their previews](../assets/office-quality-relay/README.md#corrected-repository-samples) from the frozen source using workspace 0.3.1. Independent Decimal and native OOXML checks passed for the samples and both comparison arms. The checker rejected an injected gross-margin claim and a hardcoded materials formula whose default cache was still correct.
- LibreOffice recalculation of a test copy at 40% materials changed June cash and the chart cache to $120,948.83. At 38%, the original closes at $127,847.13. All seven source fixture renders and the README strip were visually inspected from 150 DPI source renders. The worksheet fits on one page, and the deck shows $242k revenue and 45.87% service share. The revised KPI panels still have excess vertical space.
- Node 24 serial workspace build, compiler and renderer typechecks, 338 compiler and 117 renderer tests with two workers, docs generation/typecheck/Webpack build, and the code, naming, repository and secret gates passed. OOXML validation passed across 132 XML parts of the saved samples. The shell's older Python rejected the checker's existing match syntax. Managed Python 3.12 passed. The Word output differences were limited to timestamps, so the existing Word files were retained.
- Iteration 5 saved [three editable visual seeds and all five 150 DPI previews](../assets/office-quality-relay/scorecard-seeds/report.md). All nine regular briefs passed the automated gate. All five existing defect seeds failed for their expected reasons, and the three visual seeds passed. PNG and PDF text coverage matched across all 33 pages. A Poppler wrapper that returned only page one of the three-page Word fixture triggered the coverage failure and exit 3.
- Inspected all 33 pages in contact sheets and each new seed at native resolution. The 6 pt workbook approval instruction and the misplaced Word paragraph need visual judgment. The sparse-page advisory found the interrupted procedure on page 2 and its short continuation on page 3. Low text coverage alone cannot determine whether a break is warranted.
- Node 24 serial workspace build, scorecard and renderer typechecks, 117 renderer tests with two workers, docs generation/typecheck/Webpack build, and code, naming, repository, workflow and secret checks passed. ECMA-376 and semantic validation passed for all three saved seeds across 48 XML parts. The Ubuntu scorecard workflow has local equivalent coverage and awaits a hosted run.
- Iteration 6 saved [four editable default and designed DOCX files and eight reviewed 150 DPI renders](../assets/office-quality-relay/document-design/report.md). Both policy versions fit on one page with all facts and list levels preserved. Both reports fit on three pages. In the 12 pt report, the third page starts at a heading instead of continuing the previous page's procedure. Within each pair, editable and rendered text matched. The default policy's body, styles, numbering and header/footer parts matched the previous repository sample byte for byte.
- Node 24 serial workspace build, spec and compiler typechecks, 85 spec and 340 compiler tests with two workers, docs generation/typecheck/Webpack build, code, naming, repository and secret checks passed. ECMA-376 and semantic checks passed across 92 XML parts. Review the rendered pages after changing type size or margins, since the first policy candidate gained a one-word wrap and the first report candidate split a section. Adjusting the margins and line spacing resolved both issues in these fixtures.
- Iteration 7 saved [four editable table fixtures and eight reviewed 150 DPI renders](../assets/office-quality-relay/document-tables/report.md). The policy stays on one page and the 34-record register stays on three with repeated headers, whole records, and the total and caption on the same page. Native content and numbering matched within each pair. The original comparison files are intact.
- Node 24 compiler build/typecheck, 342 compiler tests with two workers, code, naming, repository and secret checks passed. ECMA-376 and semantic validation passed across 80 XML parts. Bigger type and padding initially pushed the long benchmark policy to three pages. Reserving width for the records and setting vertical padding to 2.5 pt restored the existing two-page gate. Oversized-row handling has a native split regression. Desktop Word remains unverified.

## Iteration log

- 2026-12-15, iteration 1, `b4ef032`. Finished backlog 1 and 2. Froze the shared source and verified the three editable public 0.3.0 files and seven reproducible renders.
- Independent reference authoring is next. Use the same source and validate its editable structure and rendered appearance before judging either arm.
- 2026-12-15, iteration 2, `83ded90`. Finished backlog 3. Captured the three editable independent references and seven reviewed previews. Both arms passed source parity and OOXML validation. Backlog 4 is next.
- 2026-12-15, iteration 3, `acf2d8b`. Finished backlog 4. Added the local gallery and verified all six files and 17 common-render images. Backlog 5 is next.
- 2026-12-15, iteration 4, `41c0bfc`. Finished backlog 5. Corrected and regenerated the editable README and docs samples, verified the formulas and figures, and reviewed the rendered files. Backlog 6 is next.
- 2026-12-15, iteration 5, `0ffa92d`. Finished backlog 6. Added full-coverage scorecard evidence and verified three seeded visual defects. Backlog 7 is next.
- 2026-12-15, iteration 6, `bc67d8e`. Finished backlog 7. Added optional Word design controls and verified editable content, default compatibility and all eight rendered pages. Backlog 8 is next.
- 2026-12-15, iteration 7, `c8f2efc`. Finished backlog 8 and 30. Improved editable Word tables and verified both layout pairs and the two-page pagination benchmark. Backlog 9 is next.

## Landed

- Pre-existing integration 6f09d6d includes docs/eve guide, draft logo and 0.3.1 dependency fixes. These are inherited work, not relay achievements and not released on main.

## Notion (pending)

Task: Office agent creator quality — 12-hour relay. Why: founder rejected sample design and wants parity with carefully authored documents, especially for eve and Vatson Office. Work: same-brief six-file comparison, evidence-driven library and agent-loop improvements. Verification: record commands, actual rendered screenshots and editable artifacts per iteration. Links: this ledger, draft PR (added on creation), commits and docs/assets/office-quality-relay/. Status: in progress; not recorded in Notion. Open: release/rename/auth, any inaccessible reference runtime, final founder visual review.
