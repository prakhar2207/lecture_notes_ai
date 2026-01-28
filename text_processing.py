# text_processing.py
import re
import nltk
from nltk.tokenize import sent_tokenize

FILLER_WORDS = [
    "um", "uh", "like", "you know", "basically",
    "actually", "literally", "so", "okay", "right"
]

def remove_fillers(text: str) -> str:
    """Remove common filler words"""
    pattern = r"\b(" + "|".join(FILLER_WORDS) + r")\b"
    text = re.sub(pattern, "", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text).strip()


def normalize_text(text: str) -> str:
    """Fix spacing, punctuation, casing"""
    text = text.replace("\n", " ")
    text = re.sub(r"\s+([.,!?])", r"\1", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def sentence_segmentation(text: str) -> list:
    """Split transcript into sentences"""
    return sent_tokenize(text)


def topic_chunking(sentences: list, chunk_size: int = 6) -> list:
    """
    Break lecture into logical chunks for summarization.
    chunk_size = sentences per chunk
    """
    chunks = []
    for i in range(0, len(sentences), chunk_size):
        chunk = " ".join(sentences[i:i + chunk_size])
        chunks.append(chunk)
    return chunks


def clean_and_chunk(transcript: str):
    """
    Full pipeline:
    transcript -> clean text -> sentences -> chunks
    """
    text = remove_fillers(transcript)
    text = normalize_text(text)
    sentences = sentence_segmentation(text)
    chunks = topic_chunking(sentences)

    return {
        "clean_text": text,
        "sentences": sentences,
        "chunks": chunks
    }
