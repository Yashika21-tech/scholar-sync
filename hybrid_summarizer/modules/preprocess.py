import re
import nltk

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

from nltk.tokenize import sent_tokenize


def preprocess_text(text: str) -> list:
    # Fix common token artefacts
    text = re.sub(r'\bGPT\s*4+\b', 'GPT-4', text)
    text = re.sub(r'\bG\s*P\s*T\b', 'GPT', text)

    sentences = sent_tokenize(text)
    cleaned   = [s.strip().replace("\n", " ") for s in sentences]
    return [s for s in cleaned if len(s.split()) > 5]
