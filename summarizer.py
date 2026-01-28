# summarizer.py
import os
from huggingface_hub import InferenceClient
from prompts import NOTES_PROMPT, QUIZ_PROMPT, FLASHCARD_PROMPT

# ---------------- ENV ----------------
if "HF_TOKEN" not in os.environ:
    raise RuntimeError("HF_TOKEN environment variable not set")

client = InferenceClient(
    api_key=os.environ["HF_TOKEN"],
)

MODEL_NAME = "meta-llama/Llama-3.2-1B-Instruct:novita"


# ---------------- CORE LLM CALL ----------------
def call_llm(prompt: str, max_tokens: int = 400) -> str:
    """
    Calls Hugging Face chat completion API
    """
    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=max_tokens,
        temperature=0.3,
        top_p=0.9
    )

    return completion.choices[0].message.content.strip()


# ---------------- PUBLIC FUNCTIONS ----------------
def generate_notes(chunks: list) -> str:
    """
    Generate structured study notes
    """
    combined = " ".join(chunks[:3])  # limit context
    prompt = NOTES_PROMPT.format(content=combined)
    return call_llm(prompt)


def generate_quiz(chunks: list) -> str:
    """
    Generate MCQs / quiz questions
    """
    combined = " ".join(chunks[:2])
    prompt = QUIZ_PROMPT.format(content=combined)
    return call_llm(prompt)


def generate_flashcards(chunks: list) -> str:
    """
    Generate flashcards (Q/A format)
    """
    combined = " ".join(chunks[:2])
    prompt = FLASHCARD_PROMPT.format(content=combined)
    return call_llm(prompt)
