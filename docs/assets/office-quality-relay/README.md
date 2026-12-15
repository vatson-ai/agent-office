# Office creator comparison

[Shared source](source.json) contains the three briefs and the exact content and data for both comparison arms. The library mapping preserves the sample layout where possible. It exposes the existing 38% materials rate as a workbook input, updates the Q3 KPIs, and retains the original policy and slide sequence. The independent reference files are pending.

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
