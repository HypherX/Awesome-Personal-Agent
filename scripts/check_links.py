#!/usr/bin/env python3
"""Fetch every HTTP(S) URL in data/catalog.yml and report failures."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def collect_urls(catalog: dict) -> list[tuple[str, str, str]]:
    rows = []
    for e in catalog["entries"]:
        for kind, url in (e.get("urls") or {}).items():
            if isinstance(url, str) and url.startswith(("http://", "https://")):
                rows.append((e["id"], kind, url))
    return rows


def fetch(url: str, timeout: int = 25) -> tuple[int, str, int]:
    cmd = [
        "curl", "-sS", "-o", "/dev/null",
        "-w", "%{http_code} %{url_effective} %{size_download}",
        "-L", "--max-time", str(timeout),
        "-A", "Mozilla/5.0 (compatible; awesome-personal-agent-linkcheck/1.0)",
        url,
    ]
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
    except subprocess.CalledProcessError as exc:
        return 0, (exc.output or str(exc)).strip(), 0
    parts = out.strip().split()
    try:
        code = int(parts[0])
    except (IndexError, ValueError):
        return 0, out.strip(), 0
    final = parts[1] if len(parts) > 1 else url
    size = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else 0
    return code, final, size


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=ROOT / "data" / "catalog.yml")
    args = parser.parse_args()
    catalog = yaml.safe_load(args.catalog.read_text())
    rows = collect_urls(catalog)
    # unique urls, but report all owners on failure
    by_url: dict[str, list[tuple[str, str]]] = {}
    for i, k, u in rows:
        by_url.setdefault(u, []).append((i, k))
    print(f"Checking {len(by_url)} unique URLs from {len(rows)} references...")
    bad = []
    for url in sorted(by_url):
        code, final, size = fetch(url)
        ok = code == 200 and size >= 0
        # some official sites return 403 to datacenter crawlers but the URL is valid
        status = "OK" if code == 200 else ("BLOCKED" if code in {401, 403, 429} else "FAIL")
        if status != "OK":
            owners = ", ".join(f"{i}:{k}" for i, k in by_url[url])
            print(f"  {status} {code}  {url}  -> {final}  ({owners})")
            if status == "FAIL":
                bad.append((url, code, final, by_url[url]))
        else:
            print(f"  OK   {code}  {url}")
    print(f"Done. {len(bad)} hard failures, {len(by_url) - len(bad)} fetched or soft-blocked.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
