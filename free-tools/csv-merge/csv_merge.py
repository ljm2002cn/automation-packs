#!/usr/bin/env python3
"""Free mini tool: merge several CSV files into one table.

Standard library only; Python 3.8+; runs offline. Companion to dedupe-csv.

What it does
  1. reads every CSV in a folder (or an explicit list of files)
  2. aligns columns by header name (union of columns, in first-seen order)
  3. adds a `source_file` column so you can trace each row back
  4. optionally removes duplicate rows by a key column (keep first)
  5. writes one merged CSV and prints a per-file row count

Usage
  python3 csv_merge.py inbox/ --out merged.csv
  python3 csv_merge.py a.csv b.csv --key "Order ID" --out merged.csv
  python3 csv_merge.py inbox/ --sort "Order Date"

Options
  --key "Column"      drop duplicate rows by this column (keep first)
  --sort "Column"     sort the merged rows by this column (string order)
  --no-source         do not add the source_file column
"""
import argparse
import csv
import glob
import os
import sys


def read_csv(path):
    for enc in ("utf-8-sig", "gb18030", "utf-16"):
        try:
            with open(path, newline="", encoding=enc) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            continue
    else:
        raise SystemExit("Could not decode " + path)
    try:
        dialect = csv.Sniffer().sniff(content[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    rows = list(csv.reader(content.splitlines(), dialect))
    if not rows:
        return [], []
    header = [h.strip() for h in rows[0]]
    return header, rows[1:]


def collect_inputs(inputs):
    paths = []
    for a in inputs:
        if os.path.isdir(a):
            paths.extend(sorted(glob.glob(os.path.join(a, "*.csv"))))
        else:
            paths.append(a)
    return paths


def main():
    ap = argparse.ArgumentParser(description="Merge several CSV files into one table.")
    ap.add_argument("inputs", nargs="+", help="files or a folder of .csv files")
    ap.add_argument("--out", default="merged.csv")
    ap.add_argument("--key", default=None)
    ap.add_argument("--sort", default=None)
    ap.add_argument("--no-source", action="store_true")
    args = ap.parse_args()

    paths = collect_inputs(args.inputs)
    if not paths:
        raise SystemExit("No .csv files found.")

    columns = []          # union of headers, first-seen order
    per_file = []
    merged = []           # list of (row list, source name)
    for p in paths:
        header, rows = read_csv(p)
        for h in header:
            if h not in columns:
                columns.append(h)
        idx = {h: i for i, h in enumerate(header)}
        kept = 0
        for row in rows:
            if not any(c.strip() for c in row):
                continue
            row = [c.strip() for c in row]
            out = [row[idx[h]] if h in idx and idx[h] < len(row) else "" for h in columns]
            merged.append((out, os.path.basename(p)))
            kept += 1
        per_file.append((os.path.basename(p), kept))

    dups = 0
    if args.key:
        if args.key not in columns:
            raise SystemExit("Key column %r not found. Columns seen: %s"
                             % (args.key, ", ".join(columns)))
        ki = columns.index(args.key)
        seen = set()
        kept = []
        for row, src in merged:
            if row[ki] in seen:
                dups += 1
                continue
            seen.add(row[ki])
            kept.append((row, src))
        merged = kept

    if args.sort:
        if args.sort not in columns:
            raise SystemExit("Sort column %r not found." % args.sort)
        si = columns.index(args.sort)
        merged.sort(key=lambda item: item[0][si])

    out_header = list(columns) + ([] if args.no_source else ["source_file"])
    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(out_header)
        for row, src in merged:
            w.writerow(row + ([] if args.no_source else [src]))

    print("files:        %d" % len(paths))
    for name, n in per_file:
        print("  %-26s %d rows" % (name, n))
    if args.key:
        print("duplicates:   %d removed (key: %s)" % (dups, args.key))
    print("total rows:   %d" % len(merged))
    print("columns:      %d (%s)" % (len(columns), ", ".join(columns)))
    print("written:      %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
