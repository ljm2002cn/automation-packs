# Spreadsheet automation packs — free CSV tools + ready-to-import workflows

**Three free, working command-line CSV tools (diff, merge, dedupe) you run in one command — and the paid packs they were trimmed from: n8n workflows, a Google Apps Script report, and a double-click Python cleaner.**

| Free tool | What it does |
|---|---|
| [csv-diff](free-tools/csv-diff) | Diff two CSV files by a key column: rows on one side only + every changed cell, matched by key not position. |
| [csv-merge](free-tools/csv-merge) | Merge several CSV files into one table, aligning columns by header name and tagging each row with its source file. |
| [dedupe-csv](free-tools/dedupe-csv) | Trim, drop blank rows and remove duplicate rows by a key column in one CSV file. |

All three are standard-library Python, no install, run offline.

Tool pages: [excel-tool (browser-based CSV merge)](https://ljm2002cn.github.io/ocl12-pages/excel-tool.html) · [dedupe-csv](https://ljm2002cn.github.io/automation-packs/dedupe-csv.html) · [csv-merge](https://ljm2002cn.github.io/automation-packs/csv-merge.html) · [csv-diff](https://ljm2002cn.github.io/automation-packs/csv-diff.html).

![csv-merge run](docs/screenshots/04-csv-merge-run.png)

## Try a free tool (no install, stdlib only)

```bash
git clone https://github.com/ljm2002cn/automation-packs.git
cd automation-packs/free-tools/csv-merge
python3 csv_merge.py sample/inbox/ --key "Order ID" --out sample/merged.csv
```

Sample: 3 files with different column order and an extra column → one table with 5
aligned columns, 1 duplicate Order ID removed, 7 rows out, each tagged with its source file.
Works offline; Python 3.8+.

## What the paid packs add

The free tools cover one clean, one merge, or one diff. The packs are the full jobs —
normalize numbers and dates, write a change log, send a schedule, flag what needs a
human decision:

| Pack | What it is | Price |
|---|---|---|
| [Google Sheets Auto-Report Script](https://liujimmy4.gumroad.com/l/google-sheets-auto-report) | Apps Script: dedupe, summary tab, daily HTML email — runs in your own Google account | $19 |
| [Form-to-Sheet Recipes](https://liujimmy4.gumroad.com/l/form-to-sheet-recipes) | Importable n8n workflows + Make/Zapier steps: form → sheet → daily digest | $29 |
| [Python CSV Batch Cleanup](https://liujimmy4.gumroad.com/l/python-csv-batch-cleanup) | Double-click cleaner (Windows & Mac): many CSVs → one table + change log | $29 |
| [All three — bundle](https://liujimmy4.gumroad.com/l/spreadsheet-automation-bundle) | The three packs above in one download | $59 |

You import the files, pick your own credentials, and click allow once per platform.
The files then run in your own accounts — nothing is hosted for you, and nothing is
promised to run unattended until you activate it. No subscription; the files are yours.

## What the output looks like

Daily digest emailed from a real run of the n8n recipes:

![Digest email](docs/screenshots/01-digest-email.png)

Summary email emailed from a real run of the Apps Script pack:

![Sheets summary email](docs/screenshots/02-sheets-email.png)

## Repo layout

```
free-tools/dedupe-csv/   the free tool + sample data + run guide
docs/                    landing page (GitHub Pages) and screenshots
```

## License

Free tool: MIT — see [LICENSE](LICENSE). The paid packs are separate products.
