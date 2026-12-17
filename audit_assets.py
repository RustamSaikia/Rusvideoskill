#!/usr/bin/env python3
"""Check asset-manifest completeness; this does not validate legal rights."""
from pathlib import Path
import argparse, csv, sys

REQUIRED = ["asset_id", "filename", "asset_type", "source_url", "license_name",
            "date_checked", "commercial_use", "status"]
BLOCKED = {"UNKNOWN_BLOCKED", "PERSONAL_ONLY", "EDITORIAL_ONLY", "RESTRICTED",
           "EXPIRED_OR_SUBSCRIPTION_DEPENDENT", "USER_ORIGINAL_PENDING_CONFIRMATION"}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("manifest", help="Path to asset-manifest.csv")
    args = p.parse_args()
    path = Path(args.manifest)
    if not path.exists():
        print(f"ERROR: manifest not found: {path}")
        sys.exit(2)
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        missing_cols = [c for c in REQUIRED if c not in headers]
        if missing_cols:
            print("ERROR: missing columns:", ", ".join(missing_cols))
            sys.exit(2)
        rows = list(reader)
    issues = 0
    for i, row in enumerate(rows, start=2):
        blanks = [c for c in REQUIRED if not (row.get(c) or "").strip()]
        if blanks:
            issues += 1
            print(f"ROW {i}: missing {', '.join(blanks)}")
        status = (row.get("status") or "").strip().upper()
        if status in BLOCKED:
            print(f"BLOCKED ROW {i}: {row.get('asset_id','(no ID)')} status={status}")
            issues += 1
    print(f"Assets: {len(rows)} | Issues/blocked rows: {issues}")
    print("NOTE: This script checks record completeness only; it cannot verify licenses.")
    sys.exit(1 if issues else 0)

if __name__ == "__main__":
    main()
