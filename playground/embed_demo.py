from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "CAT 320 tracked excavator, 2018",
    "Caterpillar crawler digger for sale",
    "Toyota forklift 3 ton",
]

vectors = model.encode(sentences)

print(vectors.shape)
print(vectors[0][:5])  # Print the first 5 dimensions of the first vector

scores = util.cos_sim(vectors, vectors)
print(scores)
