"""Generate the README notebook index or check it against a Git revision."""

import argparse
import csv
from datetime import datetime
import io
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


START = "<!-- notebook-index:start -->"
END = "<!-- notebook-index:end -->"
METADATA = "notebook_metadata.csv"
FIELDS = ["filename", "type", "description", "mod_time"]
CATEGORIES = ("quickstart", "benchmark", "case", "unkown")


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8")


def read_metadata(text, paths):
    reader = csv.DictReader(io.StringIO(text), strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError(f"Expected CSV columns: {','.join(FIELDS)}")
    entries = {}
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f"Line {reader.line_num}: expected four fields")
        path, category, description, day = (row[key].strip() for key in FIELDS)
        if path not in paths:
            raise ValueError(f"Not a tracked notebook: {path!r}; update or remove its metadata row")
        if path in entries:
            raise ValueError(f"Duplicate notebook: {path!r}")
        if category not in CATEGORIES:
            raise ValueError(f"Invalid type for {path!r}: {category!r}; use {', '.join(CATEGORIES)}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}( \d{2}:\d{2}:\d{2})?", day):
            raise ValueError(f"Invalid mod_time for {path!r}: {day!r}; use YYYY-MM-DD [HH:MM:SS]")
        try:
            timestamp = datetime.fromisoformat(day)
        except ValueError as exc:
            raise ValueError(f"Invalid mod_time for {path!r}: {day!r}") from exc
        entries[path] = (timestamp, path, category, description, day)
    if missing := paths - entries.keys():
        raise ValueError("Missing notebooks; add CSV rows for: " + ", ".join(sorted(missing)))
    return sorted(entries.values(), key=lambda item: (item[0], item[1]), reverse=True)


def escape_cell(text):
    return " ".join(text.splitlines()).replace("|", r"\|")


def render(readme, entries):

    def table(rows):
        lines = ["| Notebook | 类别 | 说明 | 时间 |", "|---|---|---|---|"]
        for _, path, category, description, day in rows:
            lines.append(f"| [{escape_cell(path)}]({quote(path)}) | {escape_cell(category)} | {escape_cell(description)} | {day} |")
        return "\n".join(lines)

    blocks = [
        START, "## Notebook Tables",
        f"共 {len(entries)} 个 Git 跟踪的 notebook。两种视图均按 CSV 中的 mod_time 从新到旧排列。",
        "<details>\n<summary>按时间 · 最新在前</summary>",
        table(entries), "</details>",
        "<details>\n<summary>按类别 · 类内最新在前</summary>",
    ]
    for label in CATEGORIES:
        group = [item for item in entries if item[2] == label]
        if group:
            blocks.extend([f"### {label}（{len(group)}）", table(group)])
    blocks.extend(["</details>", END])
    block = "\n\n".join(blocks)
    if START in readme and END in readme:
        before, _, rest = readme.partition(START)
        _, _, after = rest.partition(END)
        return before + block + after
    # Replace the legacy generated section on the first run.
    before = re.split(r"^## (?:3\. )?Notebook Tables\s*$", readme, maxsplit=1, flags=re.M)[0]
    return before.rstrip() + "\n\n" + block + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the pushed revision (or HEAD)")
    args = parser.parse_args()
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    revision = (os.getenv("PRE_COMMIT_TO_REF") or "HEAD") if args.check else "HEAD"
    readme = Path("README.md")
    original = git("show", f"{revision}:README.md") if args.check else readme.read_text(encoding="utf-8")
    names = git("ls-tree", "-r", "--name-only", "-z", revision) if args.check else git("ls-files", "-z")
    paths = sorted({p for p in names.split("\0") if p.endswith(".ipynb")})
    try:
        metadata = git("show", f"{revision}:{METADATA}") if args.check else Path(METADATA).read_text(encoding="utf-8-sig")
        expected = render(original, read_metadata(metadata.lstrip("\ufeff"), set(paths)))
    except (csv.Error, ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f"{METADATA}: {exc}", file=sys.stderr)
        return 1
    if args.check:
        if original != expected:
            print(
                "Pushed README notebook index is out of sync. Run "
                "python3 scripts/notebook_index.py, then commit README.md and any metadata changes before pushing.",
                file=sys.stderr,
            )
            return 1
        print(f"Notebook index verified: {len(paths)} notebooks in both views.")
    else:
        readme.write_text(expected, encoding="utf-8")
        print(f"Updated README.md: {len(paths)} notebooks in both views.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
