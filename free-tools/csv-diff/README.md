# csv-diff — free mini tool

Two CSV files in, a diff report out. Matches rows by a key column, not by position.
Standard library only; runs offline.

## Run it

```bash
python3 csv_diff.py sample/orders-old.csv sample/orders-new.csv --key "Order ID" --out sample/diff.csv
```

```
left rows:     5 (sample/orders-old.csv)
right rows:    5 (sample/orders-new.csv)
shared keys:   4
only in left:  1
only in right: 1
changed cells: 2 across 2 key(s)

  1001  Amount: '120.00' -> '125.00'
  1002  Country: 'US' -> 'CA'
written:       sample/diff.csv
```

## What the report contains

`diff.csv` has the columns `key, status, column, left_value, right_value`, with
`status` one of `only_in_left`, `only_in_right`, `changed`.

## Notes

- Rows are matched by key; re-ordered files still align.
- Duplicate keys: first occurrence kept, count printed.
- Cell comparison is exact string compare (after trimming whitespace), so `120.0` and
  `120.00` count as different. Amount/date normalization is the job of the
  [Python CSV Batch Cleanup pack](https://liujimmy4.gumroad.com/l/python-csv-batch-cleanup).
- Free tool is MIT.
