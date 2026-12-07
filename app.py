import streamlit as st
import os

from rag_pipeline import answer_question
from vector_store import store_document, delete_document
from summarizer import summarize_document
from text_analyzer import analyze_text
from chat_history import load_conversations, save_conversations

st.set_page_config(
    page_title="IntelliAssist AI",
    page_icon="📚",
    layout="wide"
)

# Custom UI Styling
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #151923;
    color: #E8EAF0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1D2330;
    border-right: 1px solid #30394A;
}

/* Main content spacing */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Headings */
h1, h2, h3 {
    color: #F1F2F7 !important;
    font-weight: 650 !important;
}

/* Regular text */
p, label, .stMarkdown {
    color: #D5D9E3;
}

/* Buttons */
.stButton > button {
    background-color: #292F40;
    color: #E8EAF0;
    border: 1px solid #414A60;
    border-radius: 10px;
    padding: 0.55rem 1rem;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #8B83F6;
    color: white;
    border-color: #8B83F6;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #222A39;
    border: 1px dashed #59647C;
    border-radius: 12px;
    padding: 12px;
}

/* Select boxes */
[data-testid="stSelectbox"] > div > div {
    background-color: #222A39;
    border-radius: 9px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 14px;
}

/* Success messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #343D50;
}

/* Remove excessive top decoration */
header[data-testid="stHeader"] {
    background-color: transparent;
}

/* Chat input area */
[data-testid="stBottom"] {
    background-color: #151923 !important;
    border-top: 1px solid #30394A;
}

[data-testid="stBottomBlockContainer"] {
    background-color: #151923 !important;
}

/* Chat input box */
[data-testid="stChatInput"] {
    background-color: #222A39 !important;
    border: 1px solid #414A60 !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    color: #E8EAF0 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #202838;
    border: 1px solid #30394A;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Match chat input to the application theme */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] [data-baseweb="textarea"] {
    background-color: #222A39 !important;
    border: 1px solid #414A60 !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    background-color: transparent !important;
    color: #E8EAF0 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #A0A8B8 !important;
}

</style>
""", unsafe_allow_html=True)

# Track processed documents during the session
if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()

# Load saved conversations
if "conversations" not in st.session_state:
    st.session_state.conversations = load_conversations()

# Start with a fresh conversation when the app session begins
if "current_conversation" not in st.session_state:

    existing_ids = [
        int(key.split("_")[1])
        for key in st.session_state.conversations
        if key.startswith("conversation_") and key.split("_")[1].isdigit()
    ]

    new_id = f"conversation_{max(existing_ids, default=0) + 1}"

    st.session_state.current_conversation = new_id
    st.session_state.conversations[new_id] = []
    save_conversations(st.session_state.conversations)

    st.session_state.messages = []

st.title("📚 IntelliAssist AI")

st.write(
    "Your smart document assistant. Upload documents "
    "and ask questions about their content."
)

# Sidebar
with st.sidebar:

    st.header("📚 IntelliAssist AI")
    st.caption("Your personal document assistant")

    # New Chat button
    if st.button("➕ New Chat", use_container_width=True):

        # Save the current conversation
        st.session_state.conversations[
            st.session_state.current_conversation
        ] = st.session_state.messages

        # Save conversations to JSON
        save_conversations(st.session_state.conversations)

        # Generate a unique conversation ID
        existing_ids = [
            int(key.split("_")[1])
            for key in st.session_state.conversations
            if key.startswith("conversation_") and key.split("_")[1].isdigit()
        ]

        new_id = f"conversation_{max(existing_ids, default=0) + 1}"

        # Create a new, empty conversation
        st.session_state.conversations[new_id] = []

        st.session_state.current_conversation = new_id
        st.session_state.messages = []

        # Save the new empty conversation
        save_conversations(st.session_state.conversations)

        st.rerun()

    # Chat History
    st.subheader("Chat History")

    conversation_ids = list(st.session_state.conversations.keys())

    if conversation_ids:

        selected_chat = st.selectbox(
            "Previous Conversations",
            conversation_ids,
            index=(
                conversation_ids.index(st.session_state.current_conversation)
                if st.session_state.current_conversation in conversation_ids
                else 0
            )
        )

        if selected_chat != st.session_state.current_conversation:
            st.session_state.current_conversation = selected_chat
            st.session_state.messages = st.session_state.conversations[selected_chat]
            st.rerun()

    # Delete current conversation
    if st.button(
        "🗑️ Delete Current Chat",
        use_container_width=True
    ):
        st.session_state.confirm_delete_chat = True

    # Ask for confirmation
    if st.session_state.get("confirm_delete_chat", False):

        st.warning("Are you sure you want to delete this conversation?")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Yes, Delete", use_container_width=True):

                current_id = st.session_state.current_conversation

                # Delete selected conversation
                st.session_state.conversations.pop(current_id, None)

                # Check remaining conversations
                if st.session_state.conversations:

                    # Open the most recent existing conversation
                    remaining_ids = sorted(
                        st.session_state.conversations.keys(),
                        key=lambda key: int(key.split("_")[1])
                    )

                    next_id = remaining_ids[-1]

                else:
                    # Create a blank conversation only if none remain
                    next_id = "conversation_1"
                    st.session_state.conversations[next_id] = []

                st.session_state.current_conversation = next_id
                st.session_state.messages = st.session_state.conversations[next_id]

                st.session_state.confirm_delete_chat = False

                save_conversations(st.session_state.conversations)

                st.rerun()

        with col2:
            if st.button("Cancel", use_container_width=True):
                st.session_state.confirm_delete_chat = False
                st.rerun()

    # Document uploader
    st.divider()

    st.subheader("📁 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose your documents",
        type=["pdf", "txt", "docx"],
        accept_multiple_files=True
    )

    if uploaded_files:

        for uploaded_file in uploaded_files:

            if uploaded_file.name in st.session_state.processed_files:
                st.info(f"{uploaded_file.name} is already processed.")
                continue

            if st.button(
                "⚙️ Process Document",
                key=f"process_{uploaded_file.name}",
                use_container_width=True,
                help=f"Process {uploaded_file.name}"
            ):

                os.makedirs("sample_documents", exist_ok=True)

                file_path = os.path.join(
                    "sample_documents",
                    uploaded_file.name
                )

                with open(file_path, "wb") as file:
                    file.write(uploaded_file.getbuffer())

                with st.spinner("Processing document..."):
                    store_document(file_path)

                st.session_state.processed_files.add(uploaded_file.name)

                st.toast(
                    f"{uploaded_file.name} processed successfully!",
                    icon="✅"
                )


st.divider()

st.subheader("📁 Your Documents")
st.caption("Manage, summarise and analyse your uploaded documents.")

if st.session_state.processed_files:

    for filename in sorted(st.session_state.processed_files):

        with st.container(border=True):

            col1, col2, col3, col4 = st.columns([3, 1.3, 1, 1])

            with col1:
                st.markdown(f"📄 **{filename}**")
                st.caption("Processed successfully")

            with col2:
                if st.button("📝 Summary", key=f"summary_{filename}", use_container_width=True):
                    file_path = os.path.join("sample_documents", filename)

                    with st.spinner("Generating summary..."):
                        summary = summarize_document(file_path)

                    st.session_state[f"document_summary_{filename}"] = summary

            with col3:
                if st.button("🔍 Analyze", key=f"analysis_{filename}", use_container_width=True):
                    file_path = os.path.join("sample_documents", filename)

                    from document_processor import extract_text

                    with st.spinner("Analyzing document..."):
                        text = extract_text(file_path)
                        analysis = analyze_text(text)

                    st.session_state[f"document_analysis_{filename}"] = analysis

            with col4:
                if st.button("🗑️ Remove", key=f"delete_{filename}", use_container_width=True):
                    delete_document(filename)

                    st.session_state.processed_files.remove(filename)

                    file_path = os.path.join("sample_documents", filename)

                    if os.path.exists(file_path):
                        os.remove(file_path)

                    st.rerun()

        # Display summary in an expandable section
        summary_key = f"document_summary_{filename}"

        if summary_key in st.session_state:
            with st.expander(f"📝 Summary — {filename}"):
                st.markdown(st.session_state[summary_key])

        # Display analysis in an expandable section
        analysis_key = f"document_analysis_{filename}"

        if analysis_key in st.session_state:
            with st.expander(f"🔍 Analysis — {filename}"):
                st.markdown(st.session_state[analysis_key])

else:
    st.info("No documents processed yet. Upload a document from the sidebar to get started.")

# Select which documents the chatbot should search
available_documents = sorted(st.session_state.processed_files)

st.divider()

st.header("💬 Chat with IntelliAssist")
st.caption(
    "Ask questions, explore your documents and get AI-powered answers."
)

if available_documents:

    document_options = ["All Documents"] + available_documents

    selected_document = st.selectbox(
        "Search within:",
        document_options,
        key="document_scope"
    )

else:
    selected_document = None
    st.info("Upload and process a document to start chatting.")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message["role"] == "assistant" and message.get("sources"):
            st.caption("📄 Sources: " + ", ".join(message["sources"]))

# Accept a new question
question = st.chat_input("Ask something about your documents...")

if question:
    # Display user's question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            if selected_document == "All Documents" or selected_document is None:
                result = answer_question(question)
            else:
                result = answer_question(
                    question,
                    filename=selected_document
                )

            st.write(result["answer"])

            if result["sources"]:
                st.caption("📄 Sources: " + ", ".join(result["sources"]))

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"],
        "sources": result["sources"]
    })


    # Update the active conversation
    st.session_state.conversations[
        st.session_state.current_conversation
    ] = st.session_state.messages

    # Save all conversations to JSON
    save_conversations(st.session_state.conversations)
