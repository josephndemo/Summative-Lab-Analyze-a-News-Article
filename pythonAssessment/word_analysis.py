from collections import Counter
from utils import extract_words


def count_specific_word(text, search_word):
    if not text:
        return 0

    words = extract_words(text)
    return words.count(search_word.lower())


def identify_most_common_word(text):
    if not text.strip():
        return None

    words = extract_words(text)
    word_counts = Counter(words)
    most_common_word, _ = word_counts.most_common(1)[0]

    return most_common_word


def calculate_average_word_length(text):
    if not text.strip():
        return 0

    words = extract_words(text)
    total_length = sum(len(word) for word in words)

    return total_length / len(words)