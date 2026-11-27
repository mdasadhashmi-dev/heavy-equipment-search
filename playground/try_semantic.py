from heavy_equipment_search.loader import load_listings
from heavy_equipment_search.search import semantic_search
from pathlib import Path

listings = load_listings(Path("data/listings.csv"))
print(semantic_search(listings, "Caterpillar digger"))
