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
