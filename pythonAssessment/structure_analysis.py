import re


def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if s.strip()]

    return len(sentences)