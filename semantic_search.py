
import chromadb
from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to the existing database
client = chromadb.PersistentClient(path="./chroma_db")

# Access our collection
collection = client.get_collection(
    name="intelliassist_documents"
)


def search_documents(question):
    # Convert question into an embedding
    question_embedding = model.encode(question).tolist()

    # Search the database
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    # Display the matching chunks
    print("\nRelevant information:\n")

    for document in results["documents"][0]:
        print(document)
        print("-" * 50)


# Ask the user for a question
question = input("Ask a question about your document: ")

search_documents(question)
