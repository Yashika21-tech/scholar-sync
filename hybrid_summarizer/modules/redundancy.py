from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def cosine_sim(s1: str, s2: str) -> float:
    try:
        vectors = TfidfVectorizer().fit_transform([s1, s2])
        return cosine_similarity(vectors[0], vectors[1])[0][0]
    except Exception:
        return 0.0


def remove_redundancy(sentences: list, threshold: float = 0.7) -> list:
    selected = []
    for sentence in sentences:
        if all(cosine_sim(sentence, s) < threshold for s in selected):
            selected.append(sentence)
    return selected
