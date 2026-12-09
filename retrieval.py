import re
from pathlib import Path

NOTES_PATH = Path(__file__).with_name("course_notes.txt")
STOP_WORDS = {"a", "an", "the", "is", "what", "how", "why", "do", "we", "use"}


def keywords(text):
    words = set(re.findall(r"\b[a-z]+\b", text.lower()))
    return words - STOP_WORDS


def retrieve_passage(question):
    notes = NOTES_PATH.read_text(encoding="utf-8")
    passages = [paragraph.strip() for paragraph in notes.split("\n\n")
                if paragraph.strip()]
    question_words = keywords(question)

    best_passage = ""
    best_score = 0

    for passage in passages:
        score = len(question_words & keywords(passage))
        if score > best_score:
            best_passage = passage
            best_score = score

    return best_passage


if __name__ == "__main__":
    question = input("Enter a course question: ")
    passage = retrieve_passage(question)
    print("Retrieved passage:")
    print(passage or "No matching passage found.")