# dedupe-csv — free mini tool

One CSV in, one tidy CSV out. Standard library only; no pip install; runs offline.

## Run it

```bash
python3 dedupe_csv.py sample/orders.csv --key "Order ID"
```

Output goes to `sample/orders-deduped.csv`.

```
rows in:     8
blank rows:  1 dropped
duplicates:  2 removed (key: Order ID)
rows out:    5
```

## Options

| Flag | Meaning |
|---|---|
| `--key "Column"` | Header name used to spot duplicates. Default: first column. |
| `--out path.csv` | Output file. Default: `<input>-deduped.csv`. |
| `--keep-last` | Keep the last duplicate instead of the first. |

## What it does and does not do

- Trims whitespace on every cell; drops rows that are entirely blank; pads/trims
  rows to the header width; writes UTF-8 with BOM so Excel opens it cleanly.
- Duplicate rule: same value in the key column → first row wins (or last with
  `--keep-last`). The whole row is not compared.
- Does **not** merge multiple files, normalize dates, convert `$1,234.50` text to
  numbers, or write a change log — that is the job of the paid
  [Python CSV Batch Cleanup pack](https://liujimmy4.gumroad.com/l/python-csv-batch-cleanup).
