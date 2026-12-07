
import os
from urllib import response
import chromadb
from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv

# Load the API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# Connect to Gemini
gemini_client = genai.Client(api_key=api_key)

# Load the embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to the existing ChromaDB database
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_collection(
    name="intelliassist_documents"
)

def answer_question(question, filename=None):

    # Step 1: Convert the question into an embedding
    question_embedding = embedding_model.encode(question).tolist()

    # Step 2: Prepare the ChromaDB search
    query_parameters = {
        "query_embeddings": [question_embedding],
        "n_results": 3
    }

    # If a specific document is selected, filter by filename
    if filename:
        query_parameters["where"] = {
            "source": filename
        }

    # Retrieve relevant chunks
    results = collection.query(**query_parameters)

    documents = results["documents"][0] or []
    sources = results["metadatas"][0] or []

    # Step 3: Handle cases where no relevant information is found
    if not documents:
        return {
            "answer": "I couldn't find relevant information in the selected document(s).",
            "sources": []
        }

    # Step 4: Combine retrieved chunks into context
    context = "\n\n".join(documents)

    # Step 5: Ask Gemini to answer using only retrieved context
    prompt = f"""
    You are IntelliAssist AI, a document question-answering assistant.

    Answer the user's question using ONLY the information in the
    provided document context.

    Do not use outside knowledge or information from other documents.

    If the answer is not available in the context, say:
    "I couldn't find this information in the uploaded documents."

    Document context:
    {context}

    User question:
    {question}
    """

    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    # Step 6: Collect source filenames
    source_names = []

    for source in sources:
        if source and "source" in source:
            filename_from_source = source["source"]

            if filename_from_source not in source_names:
                source_names.append(filename_from_source)

    return {
        "answer": response.text,
        "sources": source_names
    }



# Run terminal chatbot only when this file is executed directly
if __name__ == "__main__":

    print("IntelliAssist AI is ready!")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = answer_question(question)
        print("\nIntelliAssist AI:", answer)
        print("-" * 50)
