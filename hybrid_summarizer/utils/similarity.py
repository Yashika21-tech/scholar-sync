from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def cosine_sim(s1, s2):
    embeddings = model.encode([s1, s2])
    sim = cosine_similarity([embeddings[0]], [embeddings[1]])
    return sim[0][0]
