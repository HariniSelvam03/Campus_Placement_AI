
# 🎓 Campus Placement AI Assistant

An AI-powered chatbot that helps students prepare for campus placements by answering questions using uploaded placement documents.

## 📌 Project Overview

Campus Placement AI Assistant is a smart chatbot developed using Python and Streamlit.

Students can upload placement-related PDF documents and ask questions about company details, interview schedules, eligibility criteria, and placement preparation.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded PDFs and generate answers using Groq AI.

## ✨ Features

- Upload multiple placement PDF documents.
- Extract text from PDF files.
- Split documents into smaller text chunks.
- Store document information in ChromaDB.
- Retrieve relevant information using semantic search.
- Generate AI responses using Groq.
- Display source PDF filenames.
- Interactive chatbot with chat history.
- Clear chat functionality.
- Sample questions for students.
- Download chat history.
- Professional Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Groq AI | AI response generation |
| LangChain | Text splitting |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Campus_Placement_AI/
│
├── backend/
│   ├── chatbot.py
│   ├── document_loader.py
│   └── vector_store.py
│
├── data/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Campus_Placement_AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API key

Create a `.env` file in the project folder.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

### 7. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

1. Student uploads placement PDF documents.
2. PyPDF extracts text from the documents.
3. LangChain splits the extracted text into chunks.
4. ChromaDB stores the text chunks as searchable vectors.
5. Student asks a question.
6. ChromaDB retrieves relevant information.
7. Groq AI generates an answer using the retrieved context.
8. The chatbot displays the answer with source PDF names.

## 🚀 Future Enhancements

- Resume analysis.
- AI-based interview preparation.
- Mock interview system.
- Student skill assessment.
- Job recommendation system.
- Cloud deployment.

## 👩‍💻 Author

**Harini S**

BE Computer Science and Engineering

## 📄 License

This project is developed for educational and learning purposes.
```
