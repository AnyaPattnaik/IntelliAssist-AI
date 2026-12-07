
from sentence_transformers import SentenceTransformer, util

# Load the model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Three sentences
sentences = [
    "I love programming.",
    "I enjoy writing code.",
    "The weather is very hot today."
]

# Generate embeddings
embeddings = model.encode(sentences)

# Compare sentence A and B
similarity_ab = util.cos_sim(embeddings[0], embeddings[1])

# Compare sentence A and C
similarity_ac = util.cos_sim(embeddings[0], embeddings[2])

print("Similarity between A and B:", similarity_ab.item())
print("Similarity between A and C:", similarity_ac.item())
