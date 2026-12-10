"""GITEX / Gulfood exhibitor lists to CSV.

Usage:
    python example.py gitex-global --sectors "Artificial Intelligence" --limit 100
    python example.py gulfood --countries Italy Spain --limit 0
    python example.py --from-json sample.json        # offline, no token needed

Set APIFY_TOKEN in your environment (or edit TOKEN below) for live runs.
"""
import argparse
import csv
import json
import os
from collections import Counter

TOKEN = os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>")
ACTOR = "rel8ble/gitex-gulfood-exhibitors-scraper"


def fetch(shows, countries, sectors, search, limit):
    from apify_client import ApifyClient

    client = ApifyClient(TOKEN)
    run_input = {"shows": shows, "maxResultsPerShow": limit, "includeDetails": True}
    if countries:
        run_input["countries"] = countries
    if sectors:
        run_input["sectors"] = sectors
    if search:
        run_input["searchTerm"] = search
    run = client.actor(ACTOR).call(run_input=run_input)
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("shows", nargs="*", default=["gitex-global"], help="gitex-global, gitex-europe, gulfood ... or a list URL")
    p.add_argument("--countries", nargs="*", default=[])
    p.add_argument("--sectors", nargs="*", default=[])
    p.add_argument("--search", default="")
    p.add_argument("--limit", type=int, default=100, help="max exhibitors per show, 0 = all")
    p.add_argument("--from-json", help="read rows from a saved dataset instead of running the actor")
    p.add_argument("--out", default="exhibitors.csv")
    a = p.parse_args()

    if a.from_json:
        with open(a.from_json, encoding="utf-8") as f:
            rows = json.load(f)
    else:
        rows = fetch(a.shows, a.countries, a.sectors, a.search, a.limit)

    cols = ["show", "companyName", "country", "stand", "hall", "website", "linkedin", "sectors", "products", "brands", "profileUrl"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for e in rows:
            w.writerow(["; ".join(e.get(k) or []) if isinstance(e.get(k), list) else (e.get(k) or "") for k in cols])

    with_site = sum(1 for e in rows if e.get("website"))
    print(f"{len(rows)} exhibitors, {with_site} with a website -> {a.out}")
    print("Top countries:")
    for country, n in Counter(e.get("country") or "?" for e in rows).most_common(5):
        print(f"  {n:4}  {country}")
    sectors = Counter(s for e in rows for s in (e.get("sectors") or []))
    print("Top sectors:", ", ".join(f"{s} ({n})" for s, n in sectors.most_common(3)))


if __name__ == "__main__":
    main()
