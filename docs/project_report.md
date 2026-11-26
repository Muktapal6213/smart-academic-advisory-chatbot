# SMART ACADEMIC ADVISORY CHATBOT

## 1. ABSTRACT

The Smart Academic Advisory Chatbot is an AI-powered application developed to help students access academic information easily through natural language conversations. Students often need to search through multiple academic documents to find information about attendance requirements, examination rules, academic calendars and placement guidelines.

The proposed system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from academic PDF documents and generate responses using Google's Gemini AI.

The system extracts text from PDF documents using PyPDF and divides it into smaller chunks. TF-IDF vectorization converts these chunks into numerical representations, while cosine similarity identifies relevant information based on the student's query. The retrieved information is then provided to Gemini AI to generate a response.

The application is developed using Python and Streamlit. SQLite is used to store conversation history, while additional features include source document references, multiple conversations, user feedback and PDF export of chat history.

The main objective is to provide students with a simple and accessible interface for finding academic information efficiently.

## 2. KEYWORDS

Artificial Intelligence, Retrieval-Augmented Generation, Gemini AI, Natural Language Processing, TF-IDF, Cosine Similarity, Streamlit, Python, SQLite, Academic Chatbot.

## 3. PROJECT OBJECTIVES

1. To develop an AI-powered academic chatbot for university students.
2. To extract and process information from academic PDF documents.
3. To implement document retrieval using TF-IDF vectorization and cosine similarity.
4. To integrate Google's Gemini AI for generating context-based responses.
5. To provide source document names and page references with relevant answers.
6. To maintain conversation history using an SQLite database.
7. To support multiple conversations and follow-up questions.
8. To implement a feedback mechanism for evaluating chatbot responses.
9. To provide an option to download conversation history in PDF format.

## 4. SCOPE OF THE PROJECT

The system focuses on providing academic information using a collection of university-related PDF documents. It can help students locate relevant information without manually searching through multiple files.

The current implementation uses TF-IDF-based retrieval and Gemini AI for response generation. Its accuracy depends on the quality of the uploaded documents and the relevance of retrieved information.
## 5. INTRODUCTION

Artificial Intelligence (AI) is transforming the way people access and process information. AI-powered chatbots allow users to interact with computer systems through natural language instead of searching manually through documents.

In universities, students frequently need information related to attendance policies, examination regulations, academic schedules, course structures and placement guidelines. This information is generally available in multiple PDF documents, making manual searching time-consuming.

The Smart Academic Advisory Chatbot is designed to simplify this process by providing a conversational interface for accessing academic information.

The application uses Retrieval-Augmented Generation (RAG), where relevant information is retrieved from academic documents before being passed to a Generative AI model. Google's Gemini AI generates responses using the retrieved context.

The system provides an easy-to-use interface through Streamlit and maintains conversation history using SQLite.

## 6. PROBLEM STATEMENT

University students often face difficulties finding specific academic information from multiple documents. Manually searching through lengthy PDF files can consume time and may make it difficult to locate the exact information required.

Traditional keyword-based searching also has limitations because students may not know the exact words or phrases used in official documents.

Therefore, there is a need for an AI-powered academic advisory system that allows students to ask questions in natural language and receive relevant responses based on available university documents.

The proposed project addresses this problem by combining document retrieval techniques with Generative AI.

## 7. EXISTING SYSTEM

In the existing approach, students generally obtain academic information through:

1. Manually reading university PDF documents.
2. Searching through official notices and academic guidelines.
3. Contacting faculty members or administrative departments.
4. Using basic keyword-based document searching.

### Limitations of the Existing System

- Manual searching takes time.
- Information may be spread across multiple documents.
- Students may find it difficult to identify relevant sections.
- Basic keyword searches do not provide conversational responses.
- Students may need to repeatedly search for related information.

## 8. PROPOSED SYSTEM

The proposed system is a Smart Academic Advisory Chatbot that provides academic information through a natural language conversational interface.

It processes academic PDF documents, extracts their text, divides the text into smaller chunks and creates TF-IDF vectors.

When a student asks a question, the system uses cosine similarity to identify relevant document chunks. These retrieved chunks are passed to Google's Gemini AI, which generates a response based on the supplied academic context.

The system also provides source references, conversation history, feedback collection and PDF export functionality.

### Advantages of the Proposed System

1. Easy access to academic information.
2. Natural language interaction.
3. Retrieval of relevant document content.
4. AI-generated context-based responses.
5. Source document and page references.
6. Persistent conversation history.
7. Multiple conversation support.
8. Downloadable PDF chat history.
## 9. SYSTEM REQUIREMENTS

System requirements define the hardware and software resources needed to develop and run the Smart Academic Advisory Chatbot.

### 9.1 Hardware Requirements

The following hardware configuration is recommended for running the application:

| Component | Minimum Requirement |
|---|---|
| Processor | Intel Core i3 or equivalent |
| RAM | 4 GB |
| Storage | 2 GB free space |
| System Type | 64-bit computer |
| Internet | Required for Gemini API communication |

### 9.2 Software Requirements

| Software | Purpose |
|---|---|
| Windows 10/11 | Operating System |
| Python 3.13 | Programming Language |
| Visual Studio Code | Code Editor |
| Streamlit | Web Application Interface |
| Google Gemini API | AI Response Generation |
| SQLite | Database Management |
| Git | Version Control |
| GitHub | Source Code Hosting |

### 9.3 Python Libraries

| Library | Purpose |
|---|---|
| streamlit | Creating the chatbot interface |
| pypdf | Extracting text from PDF documents |
| scikit-learn | TF-IDF vectorization and cosine similarity |
| google-genai | Connecting with Google's Gemini AI |
| python-dotenv | Loading API keys from environment variables |
| numpy | Numerical operations |
| reportlab | Generating downloadable PDF files |

### 9.4 Functional Requirements

Functional requirements describe the operations that the chatbot must perform.

1. The system must load academic PDF documents.
2. The system must extract text from PDF files.
3. The system must divide extracted text into smaller chunks.
4. The system must convert document chunks into TF-IDF vectors.
5. The system must retrieve relevant information using cosine similarity.
6. The system must generate responses using the Gemini API.
7. The system must display relevant source document information.
8. The system must save conversations in an SQLite database.
9. The system must support creating and switching between conversations.
10. The system must allow users to clear their current conversation.
11. The system must collect user feedback.
12. The system must allow users to download conversation history as a PDF.

### 9.5 Non-Functional Requirements

Non-functional requirements describe the quality and performance expected from the system.

**1. Usability:** The interface should be simple and easy to understand.

**2. Reliability:** The application should handle common errors without unexpectedly terminating.

**3. Performance:** Document retrieval should provide relevant results within a reasonable time.

**4. Security:** API keys should be stored in environment variables and should not be exposed publicly.

**5. Maintainability:** The application should use separate modules for different functionalities.

**6. Scalability:** The system architecture should allow future improvements and additional academic documents.

**7. Accuracy:** Responses should be based
## 10. SYSTEM DESIGN

System design describes the overall architecture and internal working of the Smart Academic Advisory Chatbot. It explains how different components interact to process student queries and generate academic responses.

### 10.1 System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture. It combines document retrieval techniques with a Generative AI model.

The system consists of the following components:

1. **Student Interface:** Streamlit provides the interface through which students enter academic questions.
2. **PDF Processing Module:** PyPDF extracts text from academic PDF documents.
3. **Text Processing Module:** Extracted text is divided into smaller chunks.
4. **Vectorization Module:** TF-IDF converts document chunks into numerical vectors.
5. **Retrieval Module:** Cosine similarity identifies the most relevant document chunks.
6. **AI Generation Module:** Google's Gemini AI generates responses using retrieved academic context.
7. **Database Module:** SQLite stores conversations and feedback.
8. **PDF Export Module:** ReportLab generates downloadable conversation PDFs.

### 10.2 System Architecture Diagram

```mermaid
flowchart TD
    A[Academic PDF Documents] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[TF-IDF Vectorization]
    D --> E[Document Vector Store]

    F[Student] --> G[Streamlit Interface]
    G --> H[Student Question]
    H --> I[Query Vectorization]
    I --> J[Cosine Similarity]
    E --> J

    J --> K[Top Relevant Document Chunks]
    K --> L[Gemini AI]
    L --> M[Generated Answer]
    M --> N[Source References]
    N --> G

    G <--> O[SQLite Database]
    G --> P[Feedback System]
    G --> Q[PDF Export]
```

### 10.3 Data Flow Diagram (DFD – Level 0)

The Level 0 Data Flow Diagram represents the interaction between the student and the academic chatbot.
## 11. UML DESIGN

Unified Modeling Language (UML) is used to represent the structure and behavior of a software system. UML diagrams help understand system functionalities, interactions and workflows.

### 11.1 Use Case Diagram

The Use Case Diagram represents the interaction between the student and the Smart Academic Advisory Chatbot.

**Actor:** Student

**Use Cases:**
- Ask Academic Questions
- View AI Responses
- View Source Documents
- Create New Conversation
- Switch Conversations
- Clear Conversation
- Provide Feedback
- Download Chat History as PDF

```mermaid
flowchart LR
    Student((Student))

    UC1[Ask Academic Questions]
    UC2[View AI Responses]
    UC3[View Source Documents]
    UC4[Create New Conversation]
    UC5[Switch Conversations]
    UC6[Clear Conversation]
    UC7[Provide Feedback]
    UC8[Download Chat History as PDF]

    Student --- UC1
    Student --- UC2
    Student --- UC3
    Student --- UC4
    Student --- UC5
    Student --- UC6
    Student --- UC7
    Student --- UC8
```

### 11.2 Activity Diagram

The Activity Diagram represents the workflow of the chatbot from receiving a question to generating a response.

```mermaid
flowchart TD
    A([Start]) --> B[Student Enters Question]
    B --> C[Retrieve Academic Documents]
    C --> D[Convert Query into TF-IDF Vector]
    D --> E[Calculate Cosine Similarity]
    E --> F{Relevant Results Found?}

    F -->|Yes| G[Select Relevant Chunks]
    G --> H[Send Context to Gemini AI]
    H --> I[Generate Answer]
    I --> J[Display Answer and Sources]

    F -->|No| K[Display Information Not Found]
    K --> L[Save Conversation]

    J --> L
    L --> M{Student Feedback?}
    M -->|Yes| N[Save Feedback]
    M -->|No| O([End])
    N --> O
```

### 11.3 Sequence Diagram

The Sequence Diagram represents communication between the student, interface, retrieval module, Gemini AI and database.

```mermaid
sequenceDiagram
    actor Student
    participant UI as Streamlit Interface
    participant R as Retrieval Module
    participant AI as Gemini AI
    participant DB as SQLite Database

    Student->>UI: Enter academic question
    UI->>DB: Save user message
    UI->>R: Search relevant documents
    R-->>UI: Return relevant chunks
    UI->>AI: Send question and context
    AI-->>UI: Generate answer
    UI->>DB: Save answer and sources
    UI-->>Student: Display answer and citations
```

### 11.4 Component Diagram

The Component Diagram represents the modular structure of the application.

```mermaid
flowchart TD
    A[Streamlit Application]

    A --> B[PDF Reader Module]
    A --> C[Text Processing Module]
    A --> D[Chatbot Retrieval Module]
    A --> E[Gemini Chat Module]
    A --> F[Database Module]
    A --> G[PDF Export Module]

    B --> H[Academic PDF Documents]
    D --> I[TF-IDF and Cosine Similarity]
    E --> J[Gemini API]
    F --> K[SQLite Database]
    G --> L[Generated PDF]
```
## 12. METHODOLOGY

The Smart Academic Advisory Chatbot follows a Retrieval-Augmented Generation (RAG) approach. The methodology combines document processing, information retrieval and Generative AI to answer academic questions.

### 12.1 PDF Text Extraction

The system uses the PyPDF library to extract text from academic PDF documents.

Each PDF page is processed individually so that the system can maintain source document names and page numbers.

### 12.2 Text Chunking

The extracted text is divided into smaller text segments called chunks.

The project uses the following configuration:

- Chunk Size: 500 characters
- Chunk Overlap: 50 characters

Overlap helps preserve some contextual information between consecutive chunks.

### 12.3 TF-IDF Vectorization

TF-IDF stands for Term Frequency-Inverse Document Frequency.

It converts text into numerical vectors based on the importance of words in a collection of documents.

**Term Frequency (TF):**

TF measures how frequently a term appears in a document.

TF(t,d) = Number of occurrences of term t in document d / Total number of terms in document d

**Inverse Document Frequency (IDF):**

IDF measures how important a term is across the document collection.

IDF(t) = log(N / (1 + df(t)))

Where:

- N = Total number of documents or text chunks.
- df(t) = Number of documents containing term t.

**TF-IDF Formula:**

TF-IDF(t,d) = TF(t,d) × IDF(t)

The project uses Scikit-learn's TfidfVectorizer implementation.

### 12.4 Cosine Similarity

Cosine similarity is used to measure the similarity between the student's question and the available document chunks.

Formula:

Cosine Similarity(A,B) = (A · B) / (||A|| × ||B||)

Where:

- A = Query vector.
- B = Document vector.
- A · B = Dot product of the vectors.
- ||A|| and ||B|| = Magnitudes of the vectors.

The similarity score generally ranges from 0 to 1 for the non-negative TF-IDF vectors used in this project.

A higher score indicates greater similarity between the query and a document chunk.

The system selects up to three relevant chunks with positive similarity scores.

### 12.5 Gemini AI Integration

The retrieved document chunks are combined into a context and passed to Google's Gemini AI model.

The model receives:

1. Student's current question.
2. Retrieved academic context.
3. Recent conversation history.

The prompt instructs the model to answer using the retrieved academic information and clearly indicate when information is unavailable.

### 12.6 Conversation Management

SQLite is used to store conversations and messages.

Each conversation has a unique identifier. Messages are associated with their respective conversations.

This allows students to revisit previous conversations and continue asking related questions.

###
## 15. IMPLEMENTATION

The Smart Academic Advisory Chatbot has been implemented using Python and Streamlit. The application follows a modular architecture in which different functionalities are implemented in separate Python files.

### 15.1 User Interface Implementation

Streamlit is used to develop the interactive web interface.

The interface provides:
- Academic question input.
- AI-generated responses.
- Conversation history.
- Previous conversation selection.
- Source document display.
- Feedback buttons.
- PDF download functionality.

### 15.2 Document Processing Implementation

The PyPDF library extracts text from academic PDF documents. The extracted text is divided into smaller chunks using a custom text-processing module.

### 15.3 Information Retrieval Implementation

Scikit-learn's TfidfVectorizer converts text chunks into numerical vectors.

Cosine similarity is used to calculate the relevance between the student's question and available document chunks.

The system selects the most relevant chunks for response generation.

### 15.4 AI Integration Implementation

Google's Gemini API is integrated through the google-genai library.

Retrieved academic context is provided to Gemini to generate responses to student questions.

### 15.5 Database Implementation

SQLite stores:
- Conversation identifiers.
- Student messages.
- Assistant responses.
- Source information.
- User feedback.

### 15.6 PDF Export Implementation

ReportLab is used to generate downloadable PDF files containing conversation history and available source references.

## 16. SOFTWARE TESTING

Software testing is performed to verify that the application functions correctly under different conditions.

### 16.1 Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Load academic PDF documents | Documents load successfully |
| TC02 | Ask an academic question | Relevant response is generated |
| TC03 | Ask an unrelated question | Information unavailable message appears |
| TC04 | Create a new conversation | New empty conversation is created |
| TC05 | Switch conversations | Selected conversation is displayed |
| TC06 | Clear current conversation | Current messages are deleted |
| TC07 | Display source references | PDF name and page number appear |
| TC08 | Submit feedback | Feedback is saved |
| TC09 | Download chat history | PDF file is generated |
| TC10 | Restart application | Previous conversations remain available |

### 16.2 Testing Approach

The application is tested manually through its Streamlit interface.

Each feature is checked using different input conditions to verify its expected behavior.

The tests cover document loading, information retrieval, AI response generation, conversation management, feedback storage and PDF export.

## 17. RESULTS AND DISCUSSION

The Smart Academic Advisory Chatbot successfully integrates document retrieval with Generative AI to provide a conversational method of accessing academic information.

The application demonstrates the following capabilities:

1. Extracting information from academic PDF documents.
2. Retrieving relevant text chunks using TF-IDF and cosine similarity.
3. Generating responses through Gemini AI.
4. Displaying available document names and page references.
5. Maintaining multiple conversations using SQLite.
6. Collecting user feedback.
7. Exporting conversation history as

## 19. LIMITATIONS

Although the Smart Academic Advisory Chatbot provides useful academic assistance, it has certain limitations:

1. **Document Dependency:** The chatbot can provide academic information only from the documents available in its knowledge base.

2. **Retrieval Limitations:** The current system uses TF-IDF and cosine similarity, which primarily identify keyword-based similarities. It may not retrieve the best information when a question uses very different wording.

3. **Internet Dependency:** Gemini API requires an active internet connection to generate responses.

4. **AI Response Accuracy:** Generated responses may occasionally contain incorrect or incomplete information.

5. **Document Quality:** Poorly formatted or scanned PDF documents may affect text extraction.

6. **Limited Knowledge Base:** The accuracy and usefulness of the chatbot depend on the availability and quality of uploaded academic documents.

7. **API Availability:** The chatbot may experience errors due to API limits, network problems or service unavailability.

## 20. FUTURE SCOPE

The project can be improved further by introducing the following features:

1. **Semantic Search:** Integrating advanced embedding models and vector databases to improve document retrieval.

2. **Expanded Knowledge Base:** Adding more university documents, course materials, notices and academic regulations.
