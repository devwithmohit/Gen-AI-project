import re
import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt")


def load_and_clean_text(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read().lower()
        # Remove non-alphabetic chars but keep spaces
    text = re.sub(r"[^a-z\s]", "", text)
    tokens = word_tokenize(text)
    return tokens
