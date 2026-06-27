from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

def rank_sentences(sentences):
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(sentences)

    scores = np.sum(tfidf_matrix.toarray(), axis=1)

    ranked = sorted(
        zip(sentences, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked
