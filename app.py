import streamlit as st
from stt import transcribe_audio
from text_processing import clean_and_chunk
from summarizer import generate_notes, generate_quiz, generate_flashcards
from export_utils import export_pdf, export_docx
import time
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Lecture Voice-to-Notes AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "processed" not in st.session_state:
    st.session_state.processed = None

if "results" not in st.session_state:
    st.session_state.results = {}

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")
st.sidebar.markdown("Upload a lecture and generate study material.")

clear = st.sidebar.button("🗑️ Reset App")

if clear:
    st.session_state.processed = None
    st.session_state.results = {}
    st.rerun()

# ---------------- MAIN UI ----------------
st.title("🎓 Lecture Voice-to-Notes Generator")
st.caption("Convert lecture audio into notes, quizzes, and flashcards using AI")

st.markdown("---")

# ---------------- AUDIO INPUT ----------------
st.subheader("🎤 Step 1: Upload Lecture Audio")

audio = st.file_uploader(
    "Supported formats: WAV, MP3",
    type=["wav", "mp3"]
)

if audio:
    with open("temp.wav", "wb") as f:
        f.write(audio.read())

    st.audio("temp.wav")

    # ---------------- TRANSCRIPTION ----------------
    if st.button("📝 Transcribe Lecture"):
        with st.spinner("Transcribing audio..."):
            transcript = transcribe_audio("temp.wav")

        st.success("Transcription completed!")

        # ---------------- TEXT PROCESSING ----------------
        processed = clean_and_chunk(transcript)
        st.session_state.processed = processed

# ---------------- SHOW TRANSCRIPT ----------------
if st.session_state.processed:
    st.subheader("📄 Cleaned Transcript")

    with st.expander("View full transcript"):
        st.text_area(
            "Transcript",
            st.session_state.processed["clean_text"],
            height=250
        )

# ---------------- GENERATE STUDY MATERIAL ----------------
if st.session_state.processed:
    st.subheader("🧠 Step 2: Generate Study Material")

    if st.button("🚀 Generate Notes, Quiz & Flashcards"):
        chunks = st.session_state.processed["chunks"]

        with st.spinner("Generating notes..."):
            notes = generate_notes(chunks)

        with st.spinner("Generating quiz..."):
            quiz = generate_quiz(chunks)

        with st.spinner("Generating flashcards..."):
            flashcards = generate_flashcards(chunks)

        st.session_state.results = {
            "notes": notes,
            "quiz": quiz,
            "flashcards": flashcards
        }

        st.success("Study material generated successfully!")

# ---------------- OUTPUT TABS ----------------
if st.session_state.results:
    st.markdown("---")
    st.subheader("📚 Generated Study Material")

    # 🔴 TABS MUST BE CREATED HERE
    tab1, tab2, tab3 = st.tabs(["📝 Notes", "❓ Quiz", "🧠 Flashcards"])

    # -------- NOTES TAB --------
    with tab1:
        notes = st.session_state.results["notes"]
        st.markdown(notes)

        col1, col2 = st.columns(2)

        from export_utils import export_pdf, export_docx

        with col1:
            if st.button("📄 Export as PDF"):
                pdf_file = export_pdf(notes)
                with open(pdf_file, "rb") as f:
                    st.download_button(
                        "⬇️ Download PDF",
                        f,
                        file_name=pdf_file,
                        mime="application/pdf"
                    )

        with col2:
            if st.button("📝 Export as DOCX"):
                docx_file = export_docx(notes)
                with open(docx_file, "rb") as f:
                    st.download_button(
                        "⬇️ Download DOCX",
                        f,
                        file_name=pdf_file,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )

    # -------- QUIZ TAB --------
    with tab2:
        st.markdown(st.session_state.results["quiz"])

    # -------- FLASHCARDS TAB --------
    with tab3:
        st.markdown(st.session_state.results["flashcards"])
