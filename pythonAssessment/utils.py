import re

def extract_words(text):
    """Return a list of words without punctuation."""
    return re.findall(r'\b\w+\b', text.lower())