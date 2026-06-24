"""CLI:  python -m content.cli B1000   (generate + validate one brief)"""
import argparse
import csv
import json
import os

from .core import generate, validate, make_variants

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def _load_brand() -> dict:
    with open(os.path.join(ROOT, "data", "brand_guide.json"), encoding="utf-8") as f:
        return json.load(f)


def _load_brief(brief_id: str) -> dict:
    with open(os.path.join(ROOT, "data", "content_briefs.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["brief_id"] == brief_id:
                return row
    raise SystemExit(f"brief {brief_id} not found")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate + validate on-brand content for a brief.")
    ap.add_argument("brief_id", help="Brief id, e.g. B1000")
    ap.add_argument("-n", "--variants", type=int, default=3, help="How many variants")
    args = ap.parse_args()

    brand = _load_brand()
    brief = _load_brief(args.brief_id)
    print(f"Brief {brief['brief_id']}: {brief['channel']} — {brief['topic']}")

    variants = make_variants(brief, brand, n=args.variants)
    for i, text in enumerate(variants, 1):
        violations = validate(text, brand)
        status = "OK" if not violations else f"FLAGGED: {', '.join(violations)}"
        print(f"\n[{i}] ({status})\n{text}")


if __name__ == "__main__":
    main()
