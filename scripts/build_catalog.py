#!/usr/bin/env python3
"""Merge curated entries with verified arXiv metadata into data/catalog.yml."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

# Allow running from repo root or scripts/
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from entries import ENTRIES  # noqa: E402

META_PATH = ROOT / "data" / "arxiv_meta.json"
OUT_PATH = ROOT / "data" / "catalog.yml"


def arxiv_year(arxiv_id: str) -> int | None:
    m = re.match(r"(\d{2})(\d{2})\.", arxiv_id)
    if not m:
        return None
    yy = int(m.group(1))
    return 1900 + yy if yy >= 90 else 2000 + yy


def tidy_venue(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip(" .;,")
    # drop trailing page counts if we accidentally captured them
    text = re.sub(r",?\s*\d+\s*pages.*$", "", text, flags=re.I)
    return text.strip(" .;,")


def venue_from_meta(rec: dict) -> str:
    jr = (rec.get("journal_ref") or "").strip()
    if jr:
        return tidy_venue(jr)
    c = rec.get("comment") or ""
    c_one = re.sub(r"\s+", " ", c)
    patterns = [
        r"Published in ([^.;]+)",
        r"Accepted to ([^.;]+)",
        r"Accepted at ([^.;]+)",
        r"Accepted by ([^.;]+)",
        r"Accepted in ([^.;]+)",
        r"To appear in ([^.;]+)",
        r"In Findings of the Association for Computational Linguistics:\s*([^.;]+)",
        r"Findings of the Association for Computational Linguistics:\s*([^.;]+)",
    ]
    for pat in patterns:
        m = re.search(pat, c_one, flags=re.I)
        if m:
            v = tidy_venue(m.group(1))
            # stop at "Track" leftovers like "Emerging Applications Track)" already included
            v = re.sub(r"\s*\(\s*$", "", v)
            if 3 <= len(v) <= 80:
                v = v.replace(" as oral presentation", " Oral")
                v = v.replace(" Camera Ready", "")
                return tidy_venue(v)
    # bare venue tokens commonly placed at the start of a comment
    bare = re.match(
        r"((?:ACL|EMNLP|NAACL|EACL|COLING|NeurIPS|ICML|ICLR|IJCAI|AAAI|IAAI|WSDM|KDD|WWW|CHI|UIST|CSCW)(?:\s+\d{4})?(?:[^\.;]{0,40})?)",
        c_one,
    )
    if bare:
        v = tidy_venue(bare.group(1))
        if not re.search(r"\d+\s*pages", v, flags=re.I):
            return v
    return "arXiv preprint"


def build() -> dict:
    meta = {r["id"]: r for r in json.loads(META_PATH.read_text())}
    missing = []
    entries = []
    seen = set()
    for raw in ENTRIES:
        key = raw["key"]
        if key in seen:
            raise SystemExit(f"Duplicate key: {key}")
        seen.add(key)
        rec = meta.get(key)
        is_arxiv = bool(re.match(r"\d{4}\.\d{4,5}$", key))
        if is_arxiv and not rec:
            missing.append(key)
            continue
        urls = dict(raw.get("urls") or {})
        title = raw.get("title")
        year = raw.get("year")
        venue = raw.get("venue")
        authors = raw.get("authors")
        published = None
        if rec:
            title = rec["title"]
            year = arxiv_year(key) or year
            venue = venue_from_meta(rec)
            authors = rec.get("authors") or authors
            published = (rec.get("published") or "")[:10] or None
            urls.setdefault("paper", f"https://arxiv.org/abs/{key}")
        entry = {
            "id": key,
            "title": title,
            "year": int(year) if year else None,
            "venue": venue,
            "type": raw["type"],
            "section": raw["section"],
            "tags": list(raw.get("tags") or []),
            "summary": raw["summary"],
            "urls": {k: v for k, v in urls.items() if v},
            "added_date": "2026-12-03",
            "source": "arxiv" if is_arxiv else raw.get("source") or "official",
        }
        if authors:
            entry["authors"] = authors
        if published:
            entry["published"] = published
        if is_arxiv:
            entry["arxiv"] = key
        if raw.get("notes"):
            entry["notes"] = raw["notes"]
        entries.append(entry)
    if missing:
        raise SystemExit(f"Missing arXiv metadata for: {missing}")
    catalog = {
        "schema_version": 1,
        "last_updated": "2026-12-03",
        "timezone": "Asia/Shanghai",
        "description": "Curated catalog for Awesome Personal Agent. Edit this file (or scripts/entries.py + rebuild) and render the README.",
        "entries": entries,
    }
    return catalog


def main() -> None:
    catalog = build()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w") as f:
        yaml.safe_dump(
            catalog,
            f,
            sort_keys=False,
            allow_unicode=True,
            width=100,
        )
    print(f"Wrote {OUT_PATH} with {len(catalog['entries'])} entries")


if __name__ == "__main__":
    main()
