#!/usr/bin/env python3
"""Fold the "Add ·" items (_data/cv_new/*.yml) into the main CV lists (_data/cv/).

Usage, from the repository's top folder:
  python3 _tools/fold_in.py            # show what would change, change nothing
  python3 _tools/fold_in.py --write    # do it

What it does, file by file:
  publications.yml  each new item gets number = highest number of its type + 1,
                    in the order the items were added, and joins the list.
  press.yml         the same, by kind.
  service.yml       new rows go to the top of the list (newest first), which is
                    where the site already shows them.
  theses.yml        the same.
  grants.yml        new grants go to the top of grants: in funding.yml.
                    The funding summary totals are NOT recalculated.
Each Add file is then reset to [] with its comment header.

Do this on a branch and look at the result (git diff, the check build)
before it reaches main. Rewriting a YAML file drops comments inside it and
may change its quoting; the data itself is unchanged.
"""
import sys
from pathlib import Path
import yaml

DATA = Path("_data")
HEADER = """# New items added through the "Add ·" forms in Pages CMS. The site shows them
# above the numbered entries of the matching CV list. Fold them into the main
# list in _data/cv/ now and then with _tools/fold_in.py (see docs/GUIDE.md).
# An empty list is correct: [] means nothing new.
[]
"""

def load(path, default):
    if not path.exists():
        return default
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return default if data is None else data

def dump(path, data):
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")

def tidy(items):
    """Pages CMS may save a year as a number in one item and text in another;
    mixed types break Jekyll's sort, so store years as text."""
    for item in items:
        for k in ("year", "years"):
            if isinstance(item.get(k), (int, float)):
                item[k] = str(item[k])
    return items

def numbered(master, new, key):
    """Give each new item the next number within its group (type or kind)."""
    for item in new:
        group = item.get(key)
        nums = [int(m["number"]) for m in master
                if m.get(key) == group and str(m.get("number", "")).strip().isdigit()]
        item["number"] = (max(nums) + 1) if nums else 1
        master.append(item)
    return master

def main(write):
    if not (DATA / "cv").is_dir():
        sys.exit("Run this from the repository's top folder (where _data/ is).")
    jobs = [
        ("publications", "cv/publications.yml", lambda m, n: numbered(m, n, "type")),
        ("press", "cv/press.yml", lambda m, n: numbered(m, n, "kind")),
        ("service", "cv/service.yml", lambda m, n: list(reversed(n)) + m),
        ("theses", "cv/theses.yml", lambda m, n: list(reversed(n)) + m),
    ]
    total = 0
    for name, master_rel, merge in jobs:
        new_path = DATA / "cv_new" / f"{name}.yml"
        new = tidy([i for i in load(new_path, []) if isinstance(i, dict)])
        if not new:
            continue
        master_path = DATA / master_rel
        master = load(master_path, [])
        print(f"{name}: {len(new)} new item(s) -> {master_rel}")
        total += len(new)
        if write:
            dump(master_path, merge(master, new))
            new_path.write_text(HEADER, encoding="utf-8")
    # Grants live inside funding.yml.
    new_path = DATA / "cv_new" / "grants.yml"
    new = tidy([i for i in load(new_path, []) if isinstance(i, dict)])
    if new:
        funding_path = DATA / "cv" / "funding.yml"
        funding = load(funding_path, {})
        print(f"grants: {len(new)} new item(s) -> cv/funding.yml (summary totals not recalculated)")
        total += len(new)
        if write:
            funding["grants"] = list(reversed(new)) + (funding.get("grants") or [])
            dump(funding_path, funding)
            new_path.write_text(HEADER, encoding="utf-8")
    if total == 0:
        print("Nothing to fold in.")
    elif not write:
        print("Nothing changed. Run again with --write to do it.")

if __name__ == "__main__":
    main("--write" in sys.argv[1:])
