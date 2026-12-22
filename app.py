
import streamlit as st
import hashlib

from backend.chatbot import get_ai_response
from backend.document_loader import load_pdf, split_text
from backend.vector_store import store_chunks


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Campus Placement AI",
    page_icon="🎓",
    layout="wide"
)


# =====================================
# CUSTOM CSS DESIGN
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #173b67;
    font-weight: 800;
}

h2, h3 {
    color: #24558a;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background-color: #e8f0fa;
}

[data-testid="stSidebar"] h1 {
    color: #173b67;
}

.stButton > button {
    background-color: #24558a;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #173b67;
    color: white;
    border: none;
}

.stDownloadButton > button {
    background-color: #16845b;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background-color: #106b49;
    color: white;
}

[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()

if "selected_question" not in st.session_state:
    st.session_state.selected_question = ""


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.title("🎓 Campus Placement AI")

    st.write(
        "Your personal AI assistant for campus placements."
    )

    st.divider()

    st.subheader("🛠️ Technologies Used")

    st.write("🐍 Python")
    st.write("🌐 Streamlit")
    st.write("🤖 Groq AI")
    st.write("🔗 LangChain")
    st.write("🗄️ ChromaDB")
    st.write("📄 PyPDF")

    st.divider()

    st.subheader("📌 How to Use")

    st.write("1. Upload placement PDF documents.")
    st.write("2. Wait for PDF processing.")
    st.write("3. Select a sample question or type your own.")
    st.write("4. Read the AI-generated answer.")
    st.write("5. Download your chat history.")

    st.divider()

    st.subheader("✨ Project Features")

    st.write("• Multiple PDF upload")
    st.write("• AI-powered chatbot")
    st.write("• PDF information retrieval")
    st.write("• Source document tracking")
    st.write("• Chat history")
    st.write("• Clear Chat")
    st.write("• Sample questions")
    st.write("• Download chat history")

    st.divider()

    st.caption(
        "Developed as an AI-powered campus placement assistant."
    )


# =====================================
# MAIN HEADING
# =====================================

st.title("🎓 Campus Placement AI Assistant")

st.write(
    "Your Smart AI Companion for Campus Placements"
)

st.info(
    "Ask me anything about placements, interviews, resumes, and skills."
)


# =====================================
# PDF UPLOAD SECTION
# =====================================

st.subheader("📄 Upload Placement Documents")

uploaded_files = st.file_uploader(
    "Choose your placement PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# =====================================
# PROCESS PDF FILES
# =====================================

if uploaded_files:

    st.subheader("📚 Uploaded PDF Files")

    for uploaded_file in uploaded_files:

        st.write("📄", uploaded_file.name)

        file_bytes = uploaded_file.getvalue()

        file_hash = hashlib.sha256(
            file_bytes
        ).hexdigest()

        if file_hash in st.session_state.processed_files:

            st.success(
                f"{uploaded_file.name} is already processed."
            )

            continue

        try:

            with st.spinner(
                f"Processing {uploaded_file.name}..."
            ):

                pdf_text = load_pdf(uploaded_file)

                if not pdf_text.strip():

                    st.warning(
                        f"No readable text found in {uploaded_file.name}"
                    )

                    continue

                chunks = split_text(pdf_text)

                result = store_chunks(
                    chunks,
                    uploaded_file.name
                )

                st.session_state.processed_files.add(
                    file_hash
                )

            st.success(
                f"{uploaded_file.name} processed successfully!"
            )

            st.write(
                "Total text chunks:",
                len(chunks)
            )

            st.write(result)

        except Exception as e:

            st.error(
                f"Error processing {uploaded_file.name}"
            )

            st.exception(e)


# =====================================
# SAMPLE QUESTIONS
# =====================================

st.subheader("💡 Sample Questions")

sample_questions = [
    "What are the interview dates and times?",
    "What companies are mentioned in the uploaded PDFs?",
    "What is the interview venue?",
    "What skills are required for placement?",
    "How can I prepare for a technical interview?",
    "How can I improve my resume?"
]

for question in sample_questions:

    if st.button(question, key=question):

        st.session_state.selected_question = question


# =====================================
# CHAT SECTION
# =====================================

st.subheader("💬 Chat with AI")


# Clear Chat Button
if st.button("🗑️ Clear Chat"):

    st.session_state.messages = []
    st.session_state.selected_question = ""

    st.rerun()


# Display Previous Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =====================================
# CHAT INPUT
# =====================================

user_question = st.chat_input(
    "Ask your placement question..."
)


# Use Selected Sample Question
if st.session_state.selected_question:

    user_question = st.session_state.selected_question

    st.session_state.selected_question = ""


# =====================================
# GENERATE AI RESPONSE
# =====================================

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):

        st.markdown(user_question)

    with st.spinner("🤖 AI is thinking..."):

        try:

            answer = get_ai_response(user_question)

        except Exception as e:

            answer = f"Sorry, an error occurred: {e}"

    with st.chat_message("assistant"):

        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# =====================================
# DOWNLOAD CHAT HISTORY
# =====================================

st.divider()

st.subheader("📥 Download Your Chat History")

if st.session_state.messages:

    chat_text = "CAMPUS PLACEMENT AI - CHAT HISTORY\n"

    chat_text += "=" * 50 + "\n\n"

    for message in st.session_state.messages:

        if message["role"] == "user":

            chat_text += "STUDENT:\n"

        else:

            chat_text += "AI ASSISTANT:\n"

        chat_text += message["content"]
        chat_text += "\n\n"
        chat_text += "-" * 50 + "\n\n"

    st.download_button(
        label="📥 Download Chat History",
        data=chat_text,
        file_name="Campus_Placement_Chat_History.txt",
        mime="text/plain",
        key="download_chat_history",
        use_container_width=True
    )

else:

    st.info(
        "Start a conversation to download your chat history."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "🎓 Campus Placement AI Assistant | "
    "Powered by Python, Streamlit, Groq AI and ChromaDB"
)
