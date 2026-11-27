from pathlib import Path

from sentence_transformers import SentenceTransformer, util

from heavy_equipment_search.loader import load_listings
from heavy_equipment_search.search import listing_text

listings = load_listings(Path("data/listings.csv"))
texts = listings.apply(listing_text, axis=1).tolist()

model = SentenceTransformer("all-MiniLM-L6-v2")
listing_vectors = model.encode(texts)

print(len(texts))
print(texts[0])
print(listing_vectors.shape)


query = "excavator in saudi"
query_vector = model.encode(query)

scores = util.cos_sim(query_vector, listing_vectors)[0]
top = scores.argsort(descending=True)[:3]

for i in top:
    print(
        listings.iloc[int(i)]["listing_id"],
        round(float(scores[i]), 3),
        texts[int(i)][:60],
    )
