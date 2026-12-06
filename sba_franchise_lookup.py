#!/usr/bin/env python3
"""Filter the full US SBA franchise brands directory (stdlib only)."""
import argparse
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "us_franchise_brands_sba_2026.csv"


def main() -> None:
    p = argparse.ArgumentParser(description="Query US SBA franchise brands")
    p.add_argument("--brand", help="Brand name substring")
    p.add_argument("--category", help="Category substring")
    p.add_argument("--code", help="Exact SBA franchise code")
    p.add_argument("--limit", type=int, default=15)
    p.add_argument("--summary", action="store_true")
    args = p.parse_args()

    with open(DATA, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if args.summary:
        for cat, cnt in Counter(r["category"] or "Uncategorized" for r in rows).most_common(15):
            print(f"{cat}\t{cnt}")
        return

    out = []
    for r in rows:
        if args.brand and args.brand.lower() not in r["brand"].lower():
            continue
        if args.category and args.category.lower() not in r["category"].lower():
            continue
        if args.code and r["sba_franchise_code"].upper() != args.code.upper():
            continue
        out.append(r)

    for r in out[: args.limit]:
        print(f"{r['sba_franchise_code']} | {r['brand']} | {r['category']} | {r['code_start_date']}")
    print(f"Matched {len(out)} of {len(rows)} franchise brands")


if __name__ == "__main__":
    main()
