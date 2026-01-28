# prompts.py

NOTES_PROMPT = """
You are an expert academic note-maker.

Convert the following lecture content into:
- Clear structured notes
- Headings and bullet points
- Simple language for students

Lecture:
{content}
"""

QUIZ_PROMPT = """
Create 5 multiple-choice questions (MCQs) from the lecture.
Each question must have 4 options and one correct answer.

Lecture:
{content}
"""

FLASHCARD_PROMPT = """
Create flashcards from the lecture.
Format:
Q: question
A: answer

Lecture:
{content}
"""
