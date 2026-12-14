#!/usr/bin/env python3
"""Free mini tool: diff two CSV files by a key column.

Standard library only; Python 3.8+; runs offline. Companion to dedupe-csv and
csv-merge.

What it does
  1. reads two CSV files and matches rows by a key column (e.g. Order ID)
  2. reports rows only in the left file and rows only in the right file
  3. compares shared columns cell by cell and lists every changed value
  4. writes a diff report CSV and prints a count summary

Rows are matched by key, not by position, so files with different row order
line up correctly. Fully blank rows are ignored.

Usage
  python3 csv_diff.py a.csv b.csv --key "Order ID"
  python3 csv_diff.py old.csv new.csv --key Email --out diff.csv

Options
  --key "Column"    column used to match rows (default: first header column)
  --out path.csv    diff report path (default: diff.csv)
  --quiet           do not print the per-change detail
"""
import argparse
import csv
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
    body = [r for r in rows[1:] if any(c.strip() for c in r)]
    return header, body


def index(header, body, key):
    if key not in header:
        raise SystemExit("Key column %r not in header: %s" % (key, ", ".join(header)))
    ki = header.index(key)
    out = {}
    dups = []
    for r in body:
        r = [c.strip() for c in r]
        r = (r + [""] * len(header))[:len(header)]
        k = r[ki]
        if k in out:
            dups.append(k)
        else:
            out[k] = dict(zip(header, r))
    return out, dups


def main():
    ap = argparse.ArgumentParser(description="Diff two CSV files by a key column.")
    ap.add_argument("left")
    ap.add_argument("right")
    ap.add_argument("--key", default=None)
    ap.add_argument("--out", default="diff.csv")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    lh, lb = read_csv(args.left)
    rh, rb = read_csv(args.right)
    if not lh or not rh:
        raise SystemExit("One of the files is empty.")
    key = args.key or lh[0]

    L, ldup = index(lh, lb, key)
    R, rdup = index(rh, rb, key)

    only_left = sorted(set(L) - set(R))
    only_right = sorted(set(R) - set(L))
    shared = sorted(set(L) & set(R))
    changed = []                         # (key, column, left, right)
    for k in shared:
        cols = [c for c in lh if c in rh and c != key]
        for c in cols:
            if L[k].get(c) != R[k].get(c):
                changed.append((k, c, L[k].get(c, ""), R[k].get(c, "")))

    rows = []
    for k in only_left:
        rows.append([k, "only_in_left", "", "", ""])
    for k in only_right:
        rows.append([k, "only_in_right", "", "", ""])
    for k, c, lv, rv in changed:
        rows.append([k, "changed", c, lv, rv])

    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow([key, "status", "column", "left_value", "right_value"])
        w.writerows(rows)

    print("left rows:     %d (%s)" % (len(L), args.left))
    print("right rows:    %d (%s)" % (len(R), args.right))
    print("shared keys:   %d" % len(shared))
    print("only in left:  %d" % len(only_left))
    print("only in right: %d" % len(only_right))
    print("changed cells: %d across %d key(s)" % (len(changed), len({c[0] for c in changed})))
    if ldup or rdup:
        print("duplicate keys (first kept): left %d, right %d" % (len(ldup), len(rdup)))
    if not args.quiet and changed:
        print("")
        for k, c, lv, rv in changed:
            print("  %s  %s: %r -> %r" % (k, c, lv, rv))
    print("written:       %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
