"""Evaluate search methods against the golden set."""

from pathlib import Path

import pandas as pd

from heavy_equipment_search.loader import load_listings
from heavy_equipment_search.search import keyword_search

ROOT = Path(__file__).parent.parent
DATA_FILE = ROOT / "data" / "listings.csv"
GOLDEN_FILE = ROOT / "evals" / "golden_set.csv"


def hit_at_k(results, relevant):
    """Return 1 if any returned listing is relevant, else 0."""
    return int(any(listing_id in relevant for listing_id in results))


def main():
    listings = load_listings(DATA_FILE)
    golden = pd.read_csv(GOLDEN_FILE, dtype=str)

    rows = []
    for _, case in golden.iterrows():
        relevant = set(case["relevant_ids"].split(";"))
        results = keyword_search(listings, case["query"], top_k=3)
        rows.append(
            {
                "query": case["query"],
                "situation": case["situation"],
                "hit": hit_at_k(results, relevant),
                "results": results,
            }
        )

    report = pd.DataFrame(rows)
    print(report[["query", "hit", "results"]].to_string(index=False))
    print()
    print(report.groupby("situation")["hit"].mean().round(2).to_string())
    print()
    print(f"Hit rate @ 3: {report['hit'].mean():.0%}")


if __name__ == "__main__":
    main()
