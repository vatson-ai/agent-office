# Office creator comparison

[Shared source](source.json) contains the three briefs and the exact content and data for both comparison arms. The library mapping preserves the sample layout where possible. It exposes the existing 38% materials rate as a workbook input, updates the Q3 KPIs, and retains the original policy and slide sequence. Both arms are scripted fixture builds.

## Public library 0.3.0

| Editable file | Rendered evidence |
| --- | --- |
| [Expense policy](public-0.3.0/expense-policy.docx) | [Page 1](public-0.3.0/expense-policy-1.png) |
| [H1 2027 cash plan](public-0.3.0/cash-plan.xlsx) | [Sheet 1](public-0.3.0/cash-plan-1.png) |
| [Harbor Bikes Q3](public-0.3.0/harbor-bikes.pptx) | [Cover](public-0.3.0/harbor-bikes-1.png), [KPIs](public-0.3.0/harbor-bikes-2.png), [Revenue](public-0.3.0/harbor-bikes-3.png), [Actions](public-0.3.0/harbor-bikes-4.png), [Close](public-0.3.0/harbor-bikes-5.png) |

### Facts and editability

- Word retained all policy text, the five limits and receipt rules, heading styles, and both levels of procedure numbering.
- Excel contains 33 formulas. The baseline workbook's cached values and the six chart points match a separate Decimal calculation. H1 sales total $344,914.72, materials cost $131,067.60, fixed costs total $126,000.00, net cash flow totals $87,847.13, and June closes at $127,847.13. The workbook displays whole dollars.
- The two chart series sum to $131k for bikes and $111k for service. Their sum is $242k and service contributes 45.87%. From July to September, service rises 35% and bike sales fall 19%, rounded. September service revenue is $42k versus $39k for bikes. The 4.8 out of 5 rating comes from the source sample. The prior-period deltas and gross margin were omitted because the sample supplies no comparison or calculation basis. The deck retains five slides, editable text and a native chart with an embedded workbook.

### Visual review

All seven images were inspected at 150 DPI. The policy fits on one page and the native numbering reads clearly. The running header repeats the title at the top, and the gap between the table and claim procedure is larger than the other section gaps. The cash plan fits on one landscape page and all month labels and values are visible. The materials assumption sits immediately above the table header, January sales is an input inside the results grid, and the print page has a broad lower margin. The deck cover and close leave most of the canvas empty, and the KPI panels have unused vertical space below the labels. The six revenue bars and labels are legible, but the stat panels take roughly a third of the content width. The action slide fits every row, although the owner and due-date columns shift between rows.

### Reproduce the baseline

The isolated consumer used public npm tarballs and Node 24.24.0 to build and render. npm 11.19.0 generated the lockfile. All five Office packages in [the consumer manifest](../../../scripts/office-quality-relay/public-consumer/package.json) resolve to 0.3.0. [The lockfile](../../../scripts/office-quality-relay/public-consumer/package-lock.json) records every transitive version and tarball integrity. No overrides were applied. The production audit exited 1 with three high-severity entries along the `office-compile → pptxgenjs 4.0.1 → image-size 1.2.1` path. The image parser advisories were [GHSA-5p2g-fcmc-qvqq](https://github.com/advisories/GHSA-5p2g-fcmc-qvqq) and [GHSA-w3rx-r6r6-pgpr](https://github.com/advisories/GHSA-w3rx-r6r6-pgpr). These fixtures supply no images to the compiler. The inherited 0.3.1 integration bundles patched dependencies.

Set `OFFICE_SOFFICE_PATH` and `OFFICE_PDFTOPPM_PATH` to the render executables when needed. This capture used managed LibreOfficeDev 26.8.0.0.alpha0 and Poppler 26.05.0 after the desktop LibreOffice process aborted in the sandbox. The compiler inputs come from the checked-in source and [the public build script](../../../scripts/office-quality-relay/build-public.mjs). No live agent ran for this baseline. npm 11's clean-install check rejected the lock because of missing optional IronCalc musl packages, so the reproduction uses `npm install` and verifies that the lockfile stays byte-identical. From the repository root with Node 24 and Python 3.10 or later:

```sh
consumer=$(mktemp -d)
cp scripts/office-quality-relay/public-consumer/package*.json scripts/office-quality-relay/build-public.mjs "$consumer/"
(cd "$consumer" && npm install --registry=https://registry.npmjs.org --no-audit)
cmp scripts/office-quality-relay/public-consumer/package-lock.json "$consumer/package-lock.json"
node "$consumer/build-public.mjs" docs/assets/office-quality-relay/source.json "$consumer/output"
python3 scripts/office-quality-relay/check-public.py docs/assets/office-quality-relay/source.json "$consumer/output"
```

## Independent references

| Editable file | Rendered evidence |
| --- | --- |
| [Expense policy](independent/expense-policy.docx) | [Page 1](independent/expense-policy-1.png) |
| [H1 2027 cash plan](independent/cash-plan.xlsx) | [Cash flow sheet](independent/cash-plan-1.png) |
| [Harbor Bikes Q3](independent/harbor-bikes.pptx) | [Cover](independent/harbor-bikes-1.png), [KPIs](independent/harbor-bikes-2.png), [Revenue](independent/harbor-bikes-3.png), [Actions](independent/harbor-bikes-4.png), [Close](independent/harbor-bikes-5.png) |

### Facts and editability

- The Word policy retains the same text, native title and headings, five spending limits, receipt rules, both levels of claim numbering, and the internal version footer.
- The Cash flow sheet puts January sales with the other four assumptions and links the January result back to that input. Its 34 formula caches and the six points in its linked line chart agree with the same independent Decimal calculation. Changing growth to 0% in a reopened test copy changed June closing cash from $127,847.13 to $107,440.00.
- The five Harbor Bikes slides retain the same text and figures. The deck finalizer verified package relationships, slide geometry, the Artifact Tool import, and the two chart series against the embedded data workbook. The comparison checker also verified the chart data and recomputed the Q3 figures from the source.
- The repository validator reported zero ECMA-376 Transitional schema or semantic errors and zero warnings across both arms, including the two embedded workbooks.

### Render review

The policy was rendered at 150 DPI with the documents skill and bundled LibreOffice. The exported workbook and presentation were reopened and rendered by Artifact Tool. All seven images were inspected. The Word page shows the table and both list levels with room at the bottom. The cash sheet shows the five inputs, all six months and the complete cash trend. The slide chart shows all six bar labels, and the action slide aligns owners and due dates under common headings. These previews use different renderers for some pairs. The side-by-side gallery and common-renderer review are next. Microsoft Office desktop editing remains unverified.

### Reproduce the references

The local managed bundle `26.905.11957` supplied Node 24.19.0, Python 3.12.14, python-docx 1.2.0 and `@oai/artifact-tool` 2.8.59. `load_workspace_dependencies` was absent from the exposed tools and shell. The spreadsheet skill documents the cache fallback. The Word and presentation references use the same local bundle, with the documents renderer and the presentation finalizer. The three format markers ran once before authoring. No runtime packages were installed or overridden.

Run from the repository root with the managed bundle and installed skills:

```sh
runtime="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies"
skills="$HOME/.codex/plugins/cache/openai-primary-runtime"
word_skill="$skills/documents/26.905.11957/skills/documents"
sheet_skill="$skills/spreadsheets/26.905.11957/skills/spreadsheets"
deck_skill="$skills/presentations/26.905.11957/skills/presentations"
export RUNTIME_NODE="$runtime/node/bin/node" RUNTIME_NODE_MODULES="$runtime/node/node_modules"
export RUNTIME_PYTHON="$runtime/python/bin/python3.12" RUNTIME_BIN_DIR="$runtime/bin/override"
work=$(mktemp -d)
source="$PWD/docs/assets/office-quality-relay/source.json"
mkdir -p "$work/build" "$work/output"
ln -s "$RUNTIME_NODE_MODULES" "$work/build/node_modules"
cp scripts/office-quality-relay/build-reference-* "$work/build/"
(cd "$word_skill" && "$RUNTIME_NODE" container_tools/mark_artifact_operation_started.mjs --operation-kind create --expected-output-count 1 --output-format docx)
"$RUNTIME_PYTHON" "$work/build/build-reference-word.py" "$source" "$work/output/expense-policy.docx"
(cd "$sheet_skill" && "$RUNTIME_NODE" container_tools/mark_artifact_operation_started.mjs --operation-kind create --expected-output-count 1 --output-format xlsx)
"$RUNTIME_NODE" "$work/build/build-reference-workbook.mjs" "$source" "$work/output"
(cd "$deck_skill" && PATH="$runtime/node/bin:$PATH" node container_tools/mark_artifact_operation_started.mjs --operation-kind create --expected-output-count 1 --output-format pptx)
SKILL_DIR="$deck_skill" "$RUNTIME_NODE" "$work/build/build-reference-deck.mjs" "$source" "$work" "$work/output/harbor-bikes.pptx"
"$RUNTIME_PYTHON" "$word_skill/render_docx.py" "$work/output/expense-policy.docx" --output_dir "$work/word-render" --dpi 150
"$RUNTIME_PYTHON" "$deck_skill/container_tools/render_slides.py" "$work/output/harbor-bikes.pptx" --output_dir "$work/deck-render" --width 2000 --height 1125
"$RUNTIME_PYTHON" scripts/office-quality-relay/check-public.py "$source" "$work/output" --reference
```
