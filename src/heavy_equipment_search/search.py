from sentence_transformers import SentenceTransformer, util
import re


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


# %%
def listing_text(row):
    parts = [
        row["title"],
        row["brand"],
        row["model"],
        row["location"],
        row["description"],
    ]
    return " ".join(part for part in parts if isinstance(part, str))


# %%
def keyword_score(query, text):
    query_words = set(tokenize(query))
    text_words = set(tokenize(text))
    return len(query_words & text_words)


# %%
def keyword_search(df, query, top_k=3):
    scores = [keyword_score(query, listing_text(row)) for _, row in df.iterrows()]
    results = df.assign(score=scores)
    results = results[results["score"] > 0]
    results = results.sort_values("score", ascending=False, kind="stable")
    return results["listing_id"].head(top_k).tolist()


MODEL = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_search(listings, query, top_k=3):
    """Return the IDs of the listings closest in meaning to the query."""
    texts = listings.apply(listing_text, axis=1).tolist()
    listing_vectors = MODEL.encode(texts)
    query_vector = MODEL.encode(query)
    scores = util.cos_sim(query_vector, listing_vectors)[0]
    top = scores.argsort(descending=True)[:top_k]
    return [listings.iloc[int(i)]["listing_id"] for i in top]
