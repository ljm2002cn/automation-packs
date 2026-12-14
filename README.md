# Spreadsheet automation packs — free CSV cleanup demo + ready-to-import workflows

**A free, working CSV dedupe tool you can run in one command — and the paid packs it was trimmed from: n8n workflows, a Google Apps Script report, and a double-click Python cleaner.**

![CSV tool run](docs/screenshots/03-csv-tool-run.png)

## Try the free tool (no install, stdlib only)

```bash
git clone https://github.com/ljm2002cn/automation-packs.git
cd automation-packs/free-tools/dedupe-csv
python3 dedupe_csv.py sample/orders.csv --key "Order ID"
```

It trims stray whitespace, drops blank rows, removes duplicate rows by a key column
(keep first, or `--keep-last`), and writes a cleaned CSV. Sample in → out: 8 rows in,
1 blank dropped, 2 duplicates removed, 5 clean rows out. Works offline; Python 3.8+.

## What the paid packs add

The free tool only cleans **one** file. The packs below are the full jobs — merge many
files, align headers, normalize numbers and dates, flag what needs a human decision:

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
