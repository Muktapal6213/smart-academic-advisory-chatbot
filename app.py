import streamlit as st
import os
import uuid
import io

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from modules.gemini_chat import generate_answer
from modules.pdf_reader import read_pdf_with_pages
from modules.text_processing import create_chunks
from modules.chatbot import create_vector_store, search_documents

from modules.database import (
    initialize_db,
    create_conversation,
    get_conversations,
    save_message,
    get_messages,
    clear_conversation,
    save_feedback,
    get_feedback
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DBUU Academic Assistant",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# CUSTOM CSS - LIGHT AND DARK MODE SUPPORT
# ==========================================

st.markdown("""
<style>

/* Main page spacing */

.block-container {
    padding-top: 2rem;
}


/* Sidebar theme compatibility */

section[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}


/* Text visibility */

.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stCaption,
[data-testid="stCaptionContainer"],
[data-testid="stWidgetLabel"],
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"],
[data-testid="stHeader"],
[data-testid="stSubheader"],
[data-testid="stMarkdownContainer"] {
    color: var(--text-color);
}


/* Buttons and Download buttons */

.stButton > button,
.stDownloadButton > button {

    width: 100%;
    min-height: 42px;

    border-radius: 8px;

    font-weight: 600;

    color: var(--text-color) !important;

    background-color:
        var(--secondary-background-color) !important;

    border: 1px solid
        var(--secondary-border-color, var(--text-color)) !important;
}


/* Button hover effect */

.stButton > button:hover,
.stDownloadButton > button:hover {

    border: 1px solid var(--primary-color) !important;

    color: var(--primary-color) !important;
}


/* Button focus */

.stButton > button:focus,
.stDownloadButton > button:focus {

    outline: 2px solid var(--primary-color) !important;

    outline-offset: 2px;
}


/* Input fields */

.stTextInput input,
.stTextArea textarea,
.stSelectbox [data-baseweb="select"] > div,
.stChatInput textarea {

    color: var(--text-color) !important;

    background-color:
        var(--secondary-background-color) !important;

    border-color:
        var(--secondary-border-color, var(--text-color)) !important;
}


/* Chat messages and expanders */

[data-testid="stChatMessage"],
[data-testid="stExpander"] {

    color: var(--text-color);

    border-color:
        var(--secondary-border-color, var(--text-color));
}


/* Source document expander text */

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {

    color: var(--text-color) !important;
}


/* Disabled buttons */

.stButton > button:disabled,
.stDownloadButton > button:disabled {

    opacity: 0.55;

    color: var(--text-color) !important;
}


/* Links */

.stMarkdown a {

    color: var(--primary-color);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PDF CHAT EXPORT FUNCTION
# ==========================================

def create_chat_pdf(messages, conversation_id):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=18,
        spaceAfter=10
    )

    heading_style = ParagraphStyle(
        "MessageHeading",
        parent=styles["Heading3"],
        fontSize=11,
        spaceBefore=12,
        spaceAfter=5
    )

    message_style = ParagraphStyle(
        "MessageBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=15,
        spaceAfter=8
    )

    source_style = ParagraphStyle(
        "SourceStyle",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        leftIndent=10
    )

    story = []

    story.append(
        Paragraph("DBUU Academic Assistant", title_style)
    )

    story.append(
        Paragraph(
            "Chat Conversation History",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"Conversation ID: {escape(str(conversation_id))}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    if not messages:

        story.append(
            Paragraph(
                "No messages available in this conversation.",
                message_style
            )
        )

    for index, message in enumerate(messages, start=1):

        role = message["role"]

        if role == "user":

            heading = f"Student - Message {index}"

        else:

            heading = f"DBUU Assistant - Message {index}"

        story.append(
            Paragraph(
                escape(heading),
                heading_style
            )
        )

        content = escape(str(message["content"]))

        content = content.replace("\n", "<br/>")

        story.append(
            Paragraph(
                content,
                message_style
            )
        )

        # ADD SOURCE INFORMATION

        sources = message.get("sources", [])

        if sources:

            story.append(
                Paragraph(
                    "Source Documents:",
                    heading_style
                )
            )

            for source_number, source in enumerate(
                sources,
                start=1
            ):

                source_info = source.get("source", "")

                if isinstance(source_info, dict):

                    filename = source_info.get(
                        "filename",
                        "Unknown document"
                    )

                    page = source_info.get(
                        "page",
                        "Unknown"
                    )

                    source_text = (
                        f"Source {source_number}: "
                        f"{filename} | Page: {page}"
                    )

                else:

                    source_text = (
                        f"Source {source_number}: {source_info}"
                    )

                story.append(
                    Paragraph(
                        escape(source_text),
                        source_style
                    )
                )

                if source.get("text"):

                    source_content = escape(
                        str(source["text"])
                    ).replace("\n", "<br/>")

                    story.append(
                        Paragraph(
                            source_content,
                            source_style
                        )
                    )

                story.append(Spacer(1, 5))

        story.append(Spacer(1, 10))

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

initialize_db()


# ==========================================
# LOAD KNOWLEDGE BASE
# ==========================================

@st.cache_resource
def load_knowledge_base():

    project_folder = Path(__file__).parent

    data_folder = project_folder / "data"

    all_chunks = []

    document_names = []

    chunk_sources = []

    for filename in os.listdir(data_folder):

        if filename.lower().endswith(".pdf"):

            pdf_path = data_folder / filename

            pages = read_pdf_with_pages(str(pdf_path))

            if pages:

                document_names.append(filename)

                for page_data in pages:

                    chunks = create_chunks(page_data["text"])

                    all_chunks.extend(chunks)

                    for _ in chunks:

                        chunk_sources.append({
                            "filename": filename,
                            "page": page_data["page"]
                        })

    if not all_chunks:

        raise ValueError(
            "No readable text found in PDF documents."
        )

    embeddings, vectorizer = create_vector_store(all_chunks)

    return (
        all_chunks,
        embeddings,
        vectorizer,
        document_names,
        chunk_sources
    )


# ==========================================
# CONVERSATION INITIALIZATION
# ==========================================

if "current_conversation_id" not in st.session_state:

    conversations = get_conversations()

    if conversations:

        st.session_state.current_conversation_id = (
            conversations[0][0]
        )

    else:

        new_id = str(uuid.uuid4())

        create_conversation(new_id)

        st.session_state.current_conversation_id = new_id


# ==========================================
# MAIN APPLICATION
# ==========================================

try:

    with st.spinner("Loading academic knowledge base..."):

        chunks, embeddings, vectorizer, documents, chunk_sources = (
            load_knowledge_base()
        )


    # ======================================
    # SIDEBAR
    # ======================================

    with st.sidebar:

        st.title("🎓 DBUU Assistant")

        st.caption("Academic Advisory System")

        st.markdown("---")

        # NEW CHAT

        if st.button("➕ New Chat"):

            new_id = str(uuid.uuid4())

            create_conversation(new_id)

            st.session_state.current_conversation_id = new_id

            st.rerun()


        # PREVIOUS CONVERSATIONS

        conversations = get_conversations()

        conversation_ids = [
            item[0] for item in conversations
        ]

        current_id = st.session_state.current_conversation_id

        if current_id not in conversation_ids:

            create_conversation(current_id)

            conversations = get_conversations()

            conversation_ids = [
                item[0] for item in conversations
            ]


        st.subheader("🕘 Previous Conversations")

        selected_id = st.selectbox(
            "Select conversation",
            options=conversation_ids,
            index=conversation_ids.index(current_id),
            format_func=lambda x: x[:8] + "..."
        )


        if selected_id != current_id:

            st.session_state.current_conversation_id = selected_id

            st.rerun()


        # CLEAR CHAT

        if st.button("🗑️ Clear Current Chat"):

            clear_conversation(current_id)

            st.rerun()


        # ==================================
        # PDF EXPORT
        # ==================================

        st.markdown("---")

        st.subheader("📥 Export Conversation")

        export_messages = get_messages(current_id)

        if export_messages:

            pdf_file = create_chat_pdf(
                export_messages,
                current_id
            )

            st.download_button(
                label="⬇️ Download Chat as PDF",
                data=pdf_file,
                file_name=f"DBUU_Chat_{current_id[:8]}.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        else:

            st.button(
                "⬇️ Download Chat as PDF",
                disabled=True,
                use_container_width=True
            )

            st.caption(
                "No messages available to download."
            )


        # ==================================
        # KNOWLEDGE BASE
        # ==================================

        st.markdown("---")

        st.subheader("📚 Knowledge Base")

        st.metric(
            "Total PDF Documents",
            len(documents)
        )

        st.metric(
            "Total Text Chunks",
            len(chunks)
        )


        with st.expander("View Uploaded Documents"):

            for document in documents:

                st.write("📄", document)


        st.markdown("---")

        st.caption("Powered by Gemini AI")

        st.caption("Developed for DBUU Students")


    # ======================================
    # LOAD CURRENT CONVERSATION
    # ======================================

    conversation_id = st.session_state.current_conversation_id

    messages = get_messages(conversation_id)


    # ======================================
    # DASHBOARD
    # ======================================

    st.title("🎓 Smart Academic Advisory Chatbot")

    st.write(
        "Your AI-powered academic assistant for "
        "Dev Bhoomi Uttarakhand University."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📚 Academic Documents",
        len(documents)
    )

    col2.metric(
        "🧩 Knowledge Chunks",
        len(chunks)
    )

    col3.metric(
        "💬 Chat Messages",
        len(messages)
    )

    st.markdown("---")


    # ======================================
    # CHAT INTERFACE
    # ======================================

    st.subheader("💬 Academic Chat")


    # ======================================
    # DISPLAY CHAT HISTORY
    # ======================================

    for message in messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])


            # SOURCE DOCUMENTS

            if message["sources"]:

                with st.expander("📚 View Source Documents"):

                    for i, source in enumerate(
                        message["sources"],
                        1
                    ):

                        st.markdown(f"**Source {i}**")

                        source_info = source["source"]

                        if isinstance(source_info, dict):

                            st.write(
                                "📄 PDF:",
                                source_info["filename"]
                            )

                            st.write(
                                "📑 Page:",
                                source_info["page"]
                            )

                        else:

                            st.write(
                                "📄 PDF:",
                                source_info
                            )

                            st.caption(
                                "Page number unavailable for this older message."
                            )

                        st.write(source["text"])

                        st.markdown("---")


            # ==================================
            # FEEDBACK SYSTEM
            # ==================================

            if message["role"] == "assistant":

                st.markdown(
                    "**Was this answer helpful?**"
                )

                current_feedback = get_feedback(
                    message["id"]
                )

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "👍 Helpful",
                        key=f"helpful_{message['id']}"
                    ):

                        save_feedback(
                            message["id"],
                            "Helpful"
                        )

                        st.rerun()


                with col2:

                    if st.button(
                        "👎 Not Helpful",
                        key=f"not_helpful_{message['id']}"
                    ):

                        save_feedback(
                            message["id"],
                            "Not Helpful"
                        )

                        st.rerun()


                if current_feedback:

                    st.caption(
                        f"Your feedback: {current_feedback}"
                    )


    # ======================================
    # USER INPUT
    # ======================================

    question = st.chat_input(
        "Ask your academic question..."
    )


    if question:

        previous_messages = get_messages(
            conversation_id
        )

        chat_history = previous_messages[-6:]


        save_message(
            conversation_id,
            "user",
            question
        )


        try:

            # SEARCH DOCUMENTS

            with st.spinner(
                "Searching academic documents..."
            ):

                results = search_documents(
                    question,
                    chunks,
                    embeddings,
                    vectorizer,
                    chunk_sources,
                    chat_history
                )


            if not results:

                answer = (
                    "Sorry, no relevant information was found "
                    "in the provided academic documents."
                )

                save_message(
                    conversation_id,
                    "assistant",
                    answer
                )


            else:

                context = "\n\n".join(
                    result["text"] for result in results
                )


                # GEMINI RESPONSE

                with st.spinner(
                    "Gemini is generating your answer..."
                ):

                    answer = generate_answer(
                        question,
                        context,
                        chat_history
                    )


                save_message(
                    conversation_id,
                    "assistant",
                    answer,
                    results
                )


        except Exception as e:

            error_message = (
                f"Something went wrong: {str(e)}"
            )

            save_message(
                conversation_id,
                "assistant",
                error_message
            )


        st.rerun()


except Exception as e:

    st.error(
        "Something went wrong while loading the chatbot."
    )

    st.exception(e)