#!/usr/bin/env python3
"""Create a lightweight project folder from this skill's templates."""
from pathlib import Path
import argparse, csv, shutil

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project", help="Project folder name or path")
    args = parser.parse_args()
    project = Path(args.project).expanduser().resolve()
    dirs = ["brief", "research", "script", "storyboard", "assets/images", "assets/video",
            "assets/audio", "assets/fonts", "assets/models", "project", "previews",
            "exports", "captions", "rights", "reports"]
    for d in dirs:
        (project / d).mkdir(parents=True, exist_ok=True)
    for name in ["project-brief.md", "shot-list.csv", "asset-manifest.csv",
                 "license-report.md", "qa-report.md"]:
        src = TEMPLATES / name
        dst = project / ("brief/" + name if name == "project-brief.md" else
                         "storyboard/" + name if name == "shot-list.csv" else
                         "rights/" + name if name in ("asset-manifest.csv", "license-report.md") else
                         "reports/" + name)
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
    (project / "README.txt").write_text(
        "Project created from Universal Video Production Super-Skill.\\n"
        "Fill in brief/project-brief.md and maintain rights/asset-manifest.csv.\\n",
        encoding="utf-8")
    print(f"Project created: {project}")

if __name__ == "__main__":
    main()
