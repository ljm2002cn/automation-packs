# csv-merge — free mini tool

Several CSV files in, one aligned table out. Standard library only; runs offline.

## Run it

```bash
python3 csv_merge.py sample/inbox/ --key "Order ID" --out sample/merged.csv
```

```
files:        3
  01-january.csv             3 rows
  02-february.csv            3 rows
  03-march.csv               2 rows
duplicates:   1 removed (key: Order ID)
total rows:   7
columns:      5 (Order ID, Customer, Amount, Country, Tax)
written:      sample/merged.csv
```

## What it does

- Reads a folder of `.csv` files (or an explicit list).
- Aligns columns by header name: the output header is the union of columns in first-seen
  order; a missing cell becomes blank. Column order in the input files does not matter.
- Adds `source_file` so every row can be traced back (`--no-source` to skip).
- `--key "Column"` removes duplicate rows by that column, keeping the first.
- `--sort "Column"` sorts the merged output by that column (plain string order).

## What it does not do

Does not convert `$1,234.50` to numbers, normalize mixed date formats, or write a change
log. The [Python CSV Batch Cleanup pack](https://liujimmy4.gumroad.com/l/python-csv-batch-cleanup)
does that. Free tool is MIT.
