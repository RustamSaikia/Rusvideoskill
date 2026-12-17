#!/usr/bin/env python3
"""Check the expected project folders and key records."""
from pathlib import Path
import argparse

EXPECTED = ["brief/project-brief.md", "storyboard/shot-list.csv",
            "rights/asset-manifest.csv", "rights/license-report.md",
            "reports/qa-report.md", "assets", "exports"]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("project")
    args = p.parse_args()
    root = Path(args.project).expanduser().resolve()
    if not root.is_dir():
        print(f"Project folder not found: {root}")
        raise SystemExit(2)
    missing = []
    for item in EXPECTED:
        if not (root / item).exists():
            missing.append(item)
    if missing:
        print("Missing:")
        for item in missing:
            print(" -", item)
        raise SystemExit(1)
    print("Project structure looks complete.")
    print("This check does not verify media, factual accuracy, or legal rights.")

if __name__ == "__main__":
    main()
