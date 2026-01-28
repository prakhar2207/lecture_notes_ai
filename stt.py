# stt.py
import whisper
import os

# Load model once (important for performance)
model = whisper.load_model("base")  
# other options: tiny, small, medium, large

def transcribe_audio(audio_path: str) -> str:
    """
    Converts lecture audio into text using Whisper.
    Args:
        audio_path (str): Path to audio file (.wav, .mp3)
    Returns:
        str: Transcribed text
    """

    if not os.path.exists(audio_path):
        raise FileNotFoundError("Audio file not found")

    result = model.transcribe(
        audio_path,
        fp16=False,          # important for CPU
        language="en"        # optional: auto-detect if removed
    )

    return result["text"]
