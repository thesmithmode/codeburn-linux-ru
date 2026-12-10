"""Show which public UI strings need translation on upgrade."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from collections import Counter

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def compare(old, new, ru):
    items = {}
    for key in sorted(old.keys() | new.keys()):
        if key not in new:
            state = "removed"
        elif key not in old:
            state = "new"
        elif old[key] != new[key]:
            state = "changed"
        elif not ru.get(key) or ru[key] == new[key]:
            state = "unchanged_without_distinct_translation"
        else:
            continue
        items[key] = {"status": state, "old_en": old.get(key),
                      "new_en": new.get(key), "previous_ru": ru.get(key)}
    reusable = {key: ru[key] for key in new if key in ru and new[key] == old.get(key)}
    return {"summary": dict(Counter(x["status"] for x in items.values())),
            "review": items, "reusable_ru": reusable}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("new_en", type=Path)
    p.add_argument("--baseline-dir", type=Path, default=Path(__file__).resolve().parent)
    args = p.parse_args()
    baseline = args.baseline_dir
    stored = baseline / "ru-effective.json"
    ru = read(stored) if stored.is_file() else json.loads(subprocess.check_output(
        [sys.executable, str(baseline / "build.py"), "--catalog"], text=True))
    result = compare(read(baseline / "en.json"), read(args.new_en), ru)
    print(json.dumps(result, ensure_ascii=False, indent=2))
