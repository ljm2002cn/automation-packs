#!/usr/bin/env python3
"""Free mini tool: dedupe and tidy one CSV file.

A deliberately small, standalone demo of the CSV cleanup work shipped in the
paid packs. Standard library only; Python 3.8+; runs offline.

What it does
  1. trims leading/trailing whitespace on every cell
  2. drops fully empty rows
  3. removes duplicate rows by one key column, keeping the first occurrence
  4. writes a cleaned CSV and prints before/after counts

Usage
  python3 dedupe_csv.py sample/orders.csv --key "Order ID"
  python3 dedupe_csv.py input.csv --key Email --out cleaned.csv

Options
  --key    column used to detect duplicates (header name; default: 1st column)
  --out    output path (default: <input>-deduped.csv)
  --keep-last   keep the last occurrence of a duplicate instead of the first
"""
import argparse
import csv
import os
import sys


def read_rows(path):
    # utf-8-sig handles BOM exports from Excel; fall back for legacy encodings
    for enc in ("utf-8-sig", "gb18030", "utf-16"):
        try:
            with open(path, newline="", encoding=enc) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            continue
    else:
        raise SystemExit("Could not decode " + path + " as UTF-8 / GB18030 / UTF-16")

    try:
        dialect = csv.Sniffer().sniff(content[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    return list(csv.reader(content.splitlines(), dialect))


def clean(rows, key, keep_last):
    if not rows:
        return [], [], 0
    header = [h.strip() for h in rows[0]]
    if key is None:
        key = header[0]
    if key not in header:
        raise SystemExit("Key column %r not found. Columns: %s" % (key, ", ".join(header)))
    ki = header.index(key)

    seen = {}
    order = []
    body = []
    blanks = 0
    for row in rows[1:]:
        row = [c.strip() for c in row]
        if not any(row):
            blanks += 1
            continue
        row += [""] * (len(header) - len(row))       # pad short rows
        row = row[:len(header)]                       # trim long rows
        k = row[ki]
        if k in seen:
            if keep_last:
                body[seen[k]] = row                  # overwrite earlier copy
            continue
        seen[k] = len(body)
        body.append(row)
    return header, body, blanks


def main():
    ap = argparse.ArgumentParser(description="Dedupe and tidy one CSV file.")
    ap.add_argument("input")
    ap.add_argument("--key", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--keep-last", action="store_true")
    args = ap.parse_args()

    rows = read_rows(args.input)
    header, body, blanks = clean(rows, args.key, args.keep_last)
    removed = max(0, len(rows) - 1 - blanks - len(body))
    out = args.out or (os.path.splitext(args.input)[0] + "-deduped.csv")

    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(body)

    print("rows in:     %d" % (len(rows) - 1))
    print("blank rows:  %d dropped" % blanks)
    print("duplicates:  %d removed (key: %s)" % (removed, args.key or header[0]))
    print("rows out:    %d" % len(body))
    print("written:     %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
