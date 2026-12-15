# Office creator quality relay

**Mission.** Build the best editable Office creator we can for agents, especially eve and Vatson Office. Target the quality of carefully authored Word, Excel and PowerPoint documents. The founder rejected the current examples as visually weak and requested an identical-prompt library versus independent-tools comparison.

**Run.** 2026-12-15. Duration 12 hours from launch. Branch `feat/office-agent-quality-relay`, worktree `/private/tmp/voffice-relay-1215`. Started from origin/main `c462b3a`, then fast-forwarded the already prepared integration `6f09d6d` (PRs #48/#49 and render evidence). Draft PR https://github.com/vatson-ai/vOffice/pull/50.

**Scope.** All public office packages, schemas, compilers, style/layout, review/repair, eve tools, examples, evals and documentation. Architecture changes, new languages and local experiments are authorized when a measured benefit warrants them. Prefer a working increment to a speculative rewrite. Preserve native editable text, tables, formulas and charts. The first deliverable was the same-prompt fixture comparison, complete in [the six-file gallery](../assets/office-quality-relay/gallery.html). It uses the [same briefs and data](../assets/office-quality-relay/source.json) for public 0.3.0 and three independent tools.

**Ends when.** Twelve-hour time budget, or the relay's safety stop. This is a timed improvement run, not a claim that "best" is a finite executable criterion.

## For the founder

- No routine questions during the run; founder is asleep. Record blockers here and continue independent work.
- npm 0.3.0 was published successfully through OIDC at https://github.com/vatson-ai/vOffice/actions/runs/49413712285. 0.3.1 remains unpublished; PRs #48 and #49 contain pending docs/security fixes. Main pushes were rejected by GitHub rules. No bypass or merge authorized for this relay.
- The public GitHub repository is vOffice; v-office rename remains pending. New office-spec trust grant was created, the other nine new-name grants and rename are not completed. Existing repository grants remain. Do not perform auth/publish/rename work during this quality relay.
- Full original private history and logo approval remain separate. Do not force-push or import private source history.
- The named `load_workspace_dependencies` tool and command were unavailable. All three independent references were built with the verified local managed bundle. The spreadsheet skill documents that cache fallback. Word and PowerPoint also used the bundled authoring or validation tools via local paths. Microsoft Office desktop edit/save behavior remains unverified.
- In-app browser discovery returned no available browser. The local headless Chrome process exited 133 after reporting macOS power notification and DNS configuration errors. Gallery verification covered HTML nesting, navigation targets, six download paths, and all 17 image paths and dimensions. Live browser layout remains unverified.
- No Notion connector was available at launch; the pending record below must not be reported as synced.
- Iteration 9 rechecked the environment. Binding to `127.0.0.1` still returns `EPERM` and npm registry DNS returns `ENOTFOUND`. P0 still needs an authorized environment with both capabilities.

## Health

2026-12-15 at `0d8512f`. Node 24.19.0, pnpm 9.12.3, serial package runs, `VITEST_MAX_WORKERS=2`. Rendered with managed LibreOfficeDev 26.8.0.0.alpha0 and Poppler 26.06.0. [Local gate logs](/private/tmp/voffice-relay-iter8/status.tsv).

- **Exit 0.** Workspace `build`, `typecheck`, `lint`; `registry:check`, `readme:check`, `check:code`, `name:check`, `repo:check`, `workflow:check`, `secret:check`. Filtered typechecks passed for README examples, fixture agent, scenarios, scorecard, OOXML and docs. Scenarios passed 11/11. `licences:check` exited 1 on a missing pnpm store index, then exited 0 with the install's store (44 packages).
- **Scorecard.** Regular exit 0, 9/9 briefs. Seeded exit 1 as expected, five automated defect detections and three expected automated passes. All 33 150 DPI PNGs matched PDF page coverage. Thirty were pixel-identical to iteration 5. The three changed Word pages were inspected and remain legible on one page each. The English expense benchmark repeats the ambiguity about when receipts are required. [Regular report](/private/tmp/voffice-relay-iter8/briefs.md) · [Seeded report](/private/tmp/voffice-relay-iter8/seeded.md)
- **Docs.** Generation check and typecheck exited 0. Default Turbopack build exited 1 on sandbox port binding (`EPERM`); the Webpack build exited 0.
- **Production audit.** Exit 1. The first call used unsupported CLI fetch flags. The corrected `pnpm audit --prod` failed with `ENOTFOUND registry.npmjs.org`. Current advisory status is unverified.
- **Workspace tests.** Initial `pnpm test` exited 1 with three eve failures. The serial no-bail run exited 1 with 821 passed, one skipped and five failed across all ten packages. Both eve preview tests passed after setting `OFFICE_SOFFICE` to the managed renderer. The scripted fixture-agent eval and four MCP HTTP tests failed to listen on `127.0.0.1` (`EPERM`).
- **OOXML.** `validate:ooxml --tests` exited 1 when the initial eve tests failed, before combined validation. Standalone validation exited 0 on 38 files (25 example specs, 933 XML parts) and separately on 19 relay files (388 parts), both with zero errors and warnings. OOXML regression suite passed 15/15. Validating 767 saved test outputs from the interrupted combined run also exited 0 (16,962 parts, zero errors and warnings).
- **Source checks.** All three checks exited 0. Public, independent and sample packages preserved the policy and editable chart, with 33/34/33 matched formula caches respectively, $127,847.13 in June cash and 45.87% service share. The six gallery downloads match their original commits byte-for-byte, and all 17 image links resolve.
- **Packed consumers.** `pack:check` exited 1 when npm could not write its default cache (`EPERM`). The writable-cache retry was interrupted during DNS retries. Its reported exit 0 has no completion output. The bounded direct retry exited 1 with `ENOTFOUND registry.npmjs.org` during the MCP client install.

2026-12-15 at `0b97468`. Workspace build, compiler/eve/scorecard typechecks, 70 compiler tests, 13 eve example tests, code/name/repo/secret checks, and docs generation and typecheck passed. Default docs build still fails to bind a port (`EPERM`), and the Webpack build passes. The EUR scorecard passed 1/1 with complete render coverage. Three candidate DOCX files passed schema and semantic validation across 61 XML parts. The sample framing retry used the managed Python with Pillow after the first interpreter lacked it. [Local gate logs](/private/tmp/voffice-relay-iter9/status.tsv).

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
- Run tests with at most two workers, serial expensive builds. Use a full Poppler suite. Set both `OFFICE_SOFFICE_PATH` and `OFFICE_SOFFICE` for the managed renderer and check PNG coverage against PDF text pages. Do not weaken gates or benchmarks. Changesets stay patch-scoped for compatible 0.3.x work; do not publish or bump all packages speculatively.
- User desktop LibreOffice exists for the library pipeline; independent artifact skills specify their own managed runtimes and those rules must be respected. Browser runtime previously listed no browsers; do not claim live browser evidence without getting it.

## Backlog

- [ ] **P0.** Re-run the blocked gates in an authorized environment with npm registry and loopback access. Verify the fixture-agent eval, MCP HTTP tests, full OOXML test-output gate, default docs build, packed consumers and production audit.
- [ ] 16. Grade actual saved agent bytes in the fixture-agent quality eval. A corrupted saved result must fail.
- [ ] 9, 23. Add Word render-review-repair for a seeded pagination defect and bounded Word/deck summaries and repair operations. Render the repair and preserve text, numbering, charts, formulas and unrelated OOXML.
- [ ] 17, 24. Prove eve create-save-preview-repair-attachment delivery. Bound repairs, fail on severe findings and match reviewed and attached bytes by hash and media type. Compare actual agent results with the engine and independent fixtures. Cover English/Hungarian and missing data as time permits.
- [ ] 18, 19. Tell agents which findings are structural estimates and which pages were visually checked or omitted. Provide continuation and ensure a defect on slide nine cannot pass after only six inspected slides.
- [ ] 26, 27, 29. Verify workbook chart caches separately from live bindings and show default print coverage per worksheet alongside the full-sheet view. Catch a chart split before May and test hidden sheets, multi-page sheets and print areas.
- [ ] 10, 11. Add optional workbook row heights and use actual dimensions for chart placement. Render unequal columns and custom rows with native formulas and charts inside print bounds.
- [ ] 12, 20. Build a financial workbook recipe with separate inputs and formula-backed outputs. Changing growth must update outputs and chart caches without losing layout findings during recalculation.
- [ ] 13, 14, 25. Improve deck chart and stat proportions and align action owners/dates. Flag unreadable density and verify a two-slide repair that retains every fact. Render long titles and labels, one/two stats and both aspect ratios.
- [ ] 15. Verify editability, source values, baselines, units and label clarity in native charts with multiple series, negatives and long categories.
- [ ] 21, 22. Verify all three format playbooks load on demand from the packed eve extension. Guide agents to calculate supported conclusions and reject invented facts across the exact briefs.
- [ ] 31. Evaluate spanning empty adjacent cells for Word totals labels. Cover several numeric columns and intervening populated cells before changing the layout.
- [ ] 32. Make the EUR fixture's first two approval bands disjoint where the supplied rules authorize tiering. Check the treatment of exactly 500 EUR, 500.01 EUR, 5,000 EUR and 5,000.01 EUR in the editable table and render. The current “Up to” wording overlaps.
- [ ] BLOCKED: live gallery layout needs a working browser. Desktop Office edit/save and Word pagination need Microsoft Office. Static links and LibreOffice captures are available.

## Landed

- **First deliverable.** Iteration 1 froze the [shared source](../assets/office-quality-relay/source.json) and captured three editable public 0.3.0 files and seven reproducible renders from unchanged npm tarballs (`b4ef032`, ledger `f3e36aa`). The [baseline methods](../assets/office-quality-relay/README.md#public-library-030) record the lockfile, optional musl install issue and baseline advisory.
- Iteration 2 authored three [independent editable references](../assets/office-quality-relay/README.md#independent-references) with seven reviewed renders (`83ded90`, ledger `b028396`). Decimal/OOXML checks covered 168 XML parts across both arms. With growth at 0% a reopened reference copy closed June at $107,440.00. The linked chart has six cached points.
- Iteration 3 added a [local six-file gallery](../assets/office-quality-relay/gallery.html) with 17 inspected common-render images (`acf2d8b`, ledger `db5c6a1`). The independent workbook groups assumptions but splits before May in its default print layout. The [full-sheet and print evidence](../assets/office-quality-relay/README.md#common-renderer-review) captures both views. Both arms are scripted fixtures.
- **Relay setup.** `18a7e21` added the [gates](../../.claude/relay.md) and ledger, `cbc91a3` recorded the draft PR and frozen install ([local log](/private/tmp/voffice-relay-install.log)), and `ce967bb` recorded the initial STOP after the gpt-6.3-astra CLI model was unavailable. The founder resumed on Dec 15 using gpt-6.2-sol with automatic approval review. Recovery and the first substantive comparison were recorded in `b4ef032`.
- **Inherited, unpublished 0.3.1 integration.** `9d6dac6` integrated `613207e` and `7a320a9` (patched image parser, packed-consumer checks and repo metadata). `e213baa` integrated `110d2ca`, `644d6a9` and `6cb8131` ([README](../../README.md), [eve guide](../../apps/docs/content/docs/eve-use-case.mdx), [logo concepts](../assets/logo/voffice-concepts/), repo links). `6f09d6d` added [earlier render evidence](../assets/quality-031/).

## Iteration log

- Iteration 4, `41c0bfc`, ledger `10a99fd`. Corrected the [editable samples and renders](../assets/office-quality-relay/README.md#corrected-repository-samples). Deck shows $242k revenue and 45.87% service share. Excel links six materials formulas to 38%; a 40% test copy recalculated ending cash and chart to $120,948.83. Seven source renders were reviewed and 132 OOXML parts passed.
- Iteration 5, `0ffa92d`, ledger `0af1f05`. [Scorecard seed files and renders](../assets/office-quality-relay/scorecard-seeds/report.md) captured tiny type, sparse pages and alignment. Reviewed 33 pages across regular and seeded runs. A truncated three-page fixture failed coverage with exit 3. Hosted Ubuntu scorecard remains unverified in this ledger.
- Iteration 6, `bc67d8e`, ledger `1a71f7a`. [Word design controls](../assets/office-quality-relay/document-design/report.md) verified in four editable files and eight reviewed renders. Default policy XML parts matched the previous sample and the designed report starts page 3 at a heading. Validated 92 OOXML parts.
- Iteration 7, `c8f2efc`, ledger `0d8512f`. [Word table improvements](../assets/office-quality-relay/document-tables/report.md) verified in four editable files and eight reviewed renders. All 34 records stay whole across three pages with repeated headers. The captionless gap fell from about 28 to 16 pt, the longer policy stayed within its two-page benchmark, and 80 OOXML parts passed.
- Iteration 8. Reconciled and compacted the ledger and reran the serial gates at `0d8512f`. See Health for the results.
- Iteration 9, `0b97468`. Completed item 28 in the [receipt rule review](../assets/office-quality-relay/expense-receipts/report.md). Three editable policies and six inspected pages confirm five receipt edits and preserve the other rules. The frozen comparison is byte-identical. Use the same receipt condition in each place an employee acts on it. Item 16 is next while P0 is blocked.

## Notion (pending)

Office agent creator quality, 12-hour relay. Track the six-file comparison, rendered and editable quality improvements, verification commands, [evidence](../assets/office-quality-relay/README.md) and [draft PR](https://github.com/vatson-ai/vOffice/pull/50). Notion entry remains pending. Release, rename, auth and founder visual review remain open.
