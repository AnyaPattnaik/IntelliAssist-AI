# 📚 IntelliAssist AI – Smart Document AI Assistant

IntelliAssist AI is an AI-powered document assistant designed to make document interaction easier and more efficient. It allows users to upload documents, ask questions, generate summaries, perform semantic searches, and analyse text through an interactive web application.

The project uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate context-aware responses using Google's Gemini API.

## ✨ Features

- **Document Upload:** Supports PDF, TXT, and DOCX file formats.
- **AI-Powered Chatbot:** Ask questions about uploaded documents and receive relevant answers.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document content to generate context-aware responses.
- **Semantic Search:** Finds relevant information based on meaning rather than just keyword matching.
- **Document Summarisation:** Generates concise summaries of uploaded documents.
- **Sentiment and Intent Analysis:** Analyses text to identify its sentiment and intended purpose.
- **Source Citations:** Displays the source documents used to generate chatbot responses.
- **Conversation History:** Saves previous conversations and allows users to switch between chats.
- **Document Management:** View, analyse, summarise, and remove processed documents.
- **Interactive Interface:** Provides a user-friendly interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered responses and text generation |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| python-dotenv | Environment variable management |

## ⚙️ System Architecture and Workflow

IntelliAssist AI follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Processing Workflow

1. **Document Upload:** Users upload PDF, TXT, or DOCX files.
2. **Text Extraction:** Text is extracted from the uploaded documents.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts the text chunks into numerical vector representations.
5. **Vector Storage:** The embeddings and corresponding text chunks are stored in ChromaDB.

### Question Answering Workflow

1. The user enters a question through the Streamlit interface.
2. The question is converted into an embedding.
3. ChromaDB retrieves the most relevant document chunks using semantic similarity.
4. The retrieved context is passed to Google's Gemini API.
5. Gemini generates a response based on the retrieved document information.
6. The answer and source document references are displayed to the user.

## 📁 Project Structure

```text
IntelliAssist-AI/
│
├── app.py
├── rag_pipeline.py
├── vector_store.py
├── document_processor.py
├── text_chunker.py
├── embedding_generator.py
├── semantic_search.py
├── similarity_checker.py
├── summarizer.py
├── text_analyzer.py
├── chat_history.py
│
├── requirements.txt
├── .gitignore
└── sample_documents/
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AnyaPattnaik/IntelliAssist-AI.git
cd IntelliAssist-AI
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment:

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual API key.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser, usually at:

```text
http://localhost:8501
```

## 📌 Module Description

| File | Description |
|---|---|
| `app.py` | Main Streamlit application and user interface |
| `document_processor.py` | Extracts text from supported document formats |
| `text_chunker.py` | Divides extracted text into smaller chunks |
| `embedding_generator.py` | Generates text embeddings |
| `vector_store.py` | Stores and manages document embeddings using ChromaDB |
| `semantic_search.py` | Performs semantic retrieval |
| `similarity_checker.py` | Calculates similarity between text embeddings |
| `rag_pipeline.py` | Handles retrieval and Gemini-powered question answering |
| `summarizer.py` | Generates document summaries |
| `text_analyzer.py` | Performs sentiment and intent analysis |
| `chat_history.py` | Manages conversation history |

## 🎯 Learning Outcomes

Developing IntelliAssist AI provided practical experience in:

- Python programming and modular application development.
- Understanding Retrieval-Augmented Generation (RAG).
- Working with Large Language Models and API integration.
- Generating and using text embeddings.
- Implementing semantic search and vector databases.
- Processing and analysing different document formats.
- Building interactive web applications using Streamlit.
- Managing project development using Git and GitHub.

## 🔮 Future Scope

Potential enhancements include:

- Support for additional document formats.
- Multilingual document processing.
- Improved retrieval and response accuracy.
- Advanced document comparison and analysis.
- Enhanced conversational capabilities.

---

## 👩‍💻 Project Information

**Project Title:** IntelliAssist AI – Smart Document AI Assistant

**Project Type:** Capstone Project

**Internship Program:** LaunchED

**Domain:** Artificial Intelligence and Machine Learning

**Developed using:** Python, Streamlit, Google Gemini API, Sentence Transformers and ChromaDB.
