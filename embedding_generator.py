
from sentence_transformers import SentenceTransformer

# Load a pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample sentences
sentences = [
    "I love programming.",
    "I enjoy writing code.",
    "The weather is very hot today."
]

# Convert sentences into embeddings
embeddings = model.encode(sentences)

# Display the embeddings
for i, embedding in enumerate(embeddings):
    print(f"\nSentence: {sentences[i]}")
    print(f"Embedding: {embedding}")
    print(f"Number of dimensions: {len(embedding)}")
