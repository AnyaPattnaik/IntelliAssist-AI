import os
import chromadb
from sentence_transformers import SentenceTransformer

from document_processor import extract_text
from text_chunker import split_text


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="intelliassist_documents"
)


def store_document(file_path):
    # Extract document text
    text = extract_text(file_path)

    if not text.strip():
        print("No text found in the document.")
        return

    # Divide text into chunks
    chunks = split_text(text, chunk_size=500, overlap=50)

    # Generate embeddings
    embeddings = model.encode(chunks).tolist()

    # Get document filename
    filename = os.path.basename(file_path)

    # Generate unique IDs
    ids = [
        f"{filename}_chunk_{i}"
        for i in range(len(chunks))
    ]

    # Store chunks, embeddings and metadata
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[
            {"source": filename}
            for _ in chunks
        ]
    )

    print(f"Successfully stored {len(chunks)} chunks from {filename}!")

def delete_document(filename):
    collection.delete(
        where={"source": filename}
    )

    print(f"Deleted {filename} from ChromaDB.")


if __name__ == "__main__":
    store_document("sample_documents/sample.pdf")

