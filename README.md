# 🎓 Smart Academic Advisory Chatbot

An AI-powered academic advisory chatbot designed to help students of Dev Bhoomi Uttarakhand University (DBUU) access academic information through natural language questions.

The application uses Retrieval-Augmented Generation (RAG), TF-IDF vectorization, cosine similarity and Google's Gemini AI to retrieve relevant information from academic PDF documents and generate helpful responses.

## 🚀 Features

- **PDF Knowledge Base:** Extracts academic information from PDF documents.
- **Text Chunking:** Divides extracted content into smaller chunks for retrieval.
- **TF-IDF Vectorization:** Converts text into numerical representations.
- **Document Retrieval:** Uses cosine similarity to find relevant information.
- **Gemini AI Integration:** Generates answers using retrieved academic context.
- **Source Citations:** Displays source PDF names and page numbers.
- **Chat History:** Stores conversations using SQLite.
- **Multiple Conversations:** Allows users to create and switch between chats.
- **Conversation Context:** Supports follow-up questions.
- **Feedback System:** Collects Helpful and Not Helpful feedback.
- **PDF Export:** Downloads conversation history as a PDF.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| Google Gemini API | AI-generated responses |
| Scikit-learn | TF-IDF and cosine similarity |
| PyPDF | PDF text extraction |
| SQLite | Conversation storage |
| ReportLab | PDF generation |

## 📂 Project Structure

```text
smart-academic-advisory-chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── database.py
│   ├── embeddings.py
│   ├── gemini_chat.py
│   ├── pdf_reader.py
│   └── text_processing.py
│
└── data/
    └── Add your academic PDF documents here
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Muktapal6213/smart-academic-advisory-chatbot.git
```

### 2. Open the Project Folder

```bash
cd smart-academic-advisory-chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Add Academic Documents

Place your academic PDF documents inside the `data/` folder.

### 8. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔍 How It Works

1. Academic PDF documents are loaded and their text is extracted.
2. Extracted text is divided into smaller chunks.
3. TF-IDF converts chunks into numerical vectors.
4. Cosine similarity retrieves relevant document chunks for a question.
5. Retrieved context is passed to Gemini AI.
6. Gemini generates an answer based on the retrieved academic information.
7. The chatbot displays the answer with available source details.

## 🎯 Project Objective

The objective of this project is to simplify access to university academic information through an AI-powered conversational interface.

It aims to reduce the effort required to search through multiple academic documents and provide students with relevant information in a simple format.

## 👩‍💻 Developer

**Mukta Pal**

B.Tech – Computer Science and Engineering (AI/ML)

Dev Bhoomi Uttarakhand University

## 📌 Future Enhancements

- Improved semantic document retrieval.
- Admin dashboard for managing academic documents.
- More advanced document validation.
- Enhanced analytics and reporting.
- Deployment for wider student access.