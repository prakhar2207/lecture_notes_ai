# 🎓 Lecture Voice-to-Notes Generator using AI

## 📌 Abstract
The **Lecture Voice-to-Notes Generator** is an AI-powered application that converts lecture audio recordings into **structured study notes, quizzes, and flashcards**.  
It addresses a common academic challenge where students struggle to simultaneously listen, understand, and take notes during lectures.

The system integrates **Speech-to-Text (STT)** and **Large Language Models (LLMs)** to automate note creation, improve learning efficiency, and support exam preparation.  
All AI components are built using **open-source technologies**, avoiding dependency on paid APIs.

---

## 🎯 Problem Statement
Students frequently miss important concepts during lectures due to:
- Fast-paced teaching
- Cognitive overload while note-taking
- Difficulty revising unstructured notes

There is a need for a system that can:
- Automatically convert lecture audio into text
- Organize content into meaningful study material
- Assist in revision through quizzes and flashcards

---

## ✅ Proposed Solution
An AI-based system that:
1. Accepts lecture audio as input  
2. Converts speech to text using an STT model  
3. Cleans and structures the transcript  
4. Generates:
   - Concise study notes  
   - Multiple-choice questions  
   - Flashcards  
5. Allows users to export content as PDF or DOCX  

---

## 🧠 System Architecture

Lecture Audio
↓
Speech-to-Text (Whisper)
↓
Text Cleaning & Chunking
↓
LLM-based Content Generation (LLaMA 3.2)
↓
Notes | Quiz | Flashcards
↓
PDF / DOCX Export


---

## 🛠️ Technology Stack

### Frontend
- **Streamlit** – Interactive web application

### Backend & AI
- **Whisper (OpenAI)** – Offline speech-to-text
- **Meta LLaMA 3.2 – 1B Instruct** – Text generation
- **Hugging Face InferenceClient** – Secure model access

### NLP & Utilities
- **NLTK** – Text segmentation
- **Requests** – API communication
- **ReportLab** – PDF generation
- **python-docx** – DOCX generation

---

## 🤖 AI Models Used

### Speech-to-Text
- **Whisper (base model)**
- Runs locally
- High accuracy for lectures

### Text Generation
- **Model:** `meta-llama/Llama-3.2-1B-Instruct`
- **Provider:** Hugging Face (Inference Provider: `novita`)
- Used for:
  - Note summarization
  - Quiz generation
  - Flashcard creation

---

## 📂 Project Structure

lecture_notes_ai/
│
├── app.py # Streamlit UI
├── stt.py # Speech-to-text module
├── text_processing.py # Text cleaning & chunking
├── summarizer.py # LLaMA-based text generation
├── prompts.py # Prompt templates
├── export_utils.py # PDF & DOCX export
├── requirements.txt
└── README.md



---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/lecture_notes_ai.git
cd lecture_notes_ai
2️⃣ Create and Activate Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Set Hugging Face Token
Windows (PowerShell)
setx HF_TOKEN "hf_xxxxxxxxxxxxxxxxxxxxxx"
Restart the terminal after setting the environment variable.
5️⃣ Run the Application
streamlit run app.py

🖥️ Application Workflow
Upload lecture audio file (.wav / .mp3)
Audio is transcribed using Whisper
Transcript is cleaned and segmented
AI generates:
Study notes
Quiz questions
Flashcards
User can export notes as PDF or DOCX

📤 Export Features
📄 PDF export (academic format)
📝 DOCX export
Ready for printing and sharing

☁️ Deployment (Streamlit Cloud)
Push project to GitHub
Visit https://streamlit.io/cloud
Create a new app → select app.py
Add Secrets:
HF_TOKEN = "hf_xxxxxxxxxxxxxxxxxxxxxx"

📊 Evaluation Metrics
Metric	Description
STT Accuracy	Word Error Rate (WER)
Summary Quality	Clarity & relevance
Quiz Quality	Concept coverage
Performance	Response time

🎓 Academic Significance
Reduces cognitive load on students
Improves learning efficiency
Demonstrates real-world AI application
Uses open-source LLMs
Suitable for final-year engineering / MCA / MSc projects

⚠️ Limitations
Initial inference may be slow due to model cold start
Quality depends on audio clarity
Very long lectures require chunk limits

🔮 Future Enhancements
Real-time transcription
Multilingual support
Mind-map generation
LMS integration (Google Classroom, Moodle)
Offline LLM inference (Ollama)