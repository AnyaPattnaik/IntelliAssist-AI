
def split_text(text, chunk_size=100, overlap=20):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]
        chunks.append(chunk)

        start = end - overlap

    return chunks


# Sample text
text = """
Artificial Intelligence is transforming education.
Machine Learning is a branch of Artificial Intelligence.
It enables computers to learn patterns from data.
Deep Learning uses neural networks with multiple layers.
"""

chunks = split_text(text, chunk_size=100, overlap=20)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)
