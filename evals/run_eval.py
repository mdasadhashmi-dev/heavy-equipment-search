"""Evaluate search methods against the golden set."""

from pathlib import Path

import pandas as pd

from heavy_equipment_search.loader import load_listings
from heavy_equipment_search.search import keyword_search, semantic_search

ROOT = Path(__file__).parent.parent
DATA_FILE = ROOT / "data" / "listings.csv"
GOLDEN_FILE = ROOT / "evals" / "golden_set.csv"


def hit_at_k(results, relevant):
    """Return 1 if any returned listing is relevant, else 0."""
    return int(any(listing_id in relevant for listing_id in results))


def precision_at_k(results, relevant, k=3):
    """Return the share of the top k results that are relevant."""
    matches = sum(1 for listing_id in results[:k] if listing_id in relevant)
    return matches / k


def main():
    listings = load_listings(DATA_FILE)
    golden = pd.read_csv(GOLDEN_FILE, dtype=str)

    methods = {"keyword": keyword_search, "semantic": semantic_search}

    for name, search in methods.items():
        rows = []
        for _, case in golden.iterrows():
            relevant = set(case["relevant_ids"].split(";"))
            results = search(listings, case["query"], top_k=3)
            rows.append(
                {
                    "query": case["query"],
                    "hit": hit_at_k(results, relevant),
                    "precision": precision_at_k(results, relevant),
                }
            )
        report = pd.DataFrame(rows)
        print(
            f"{name}: hit rate {report['hit'].mean():.0%}, precision {report['precision'].mean():.0%}"
        )


if __name__ == "__main__":
    main()
