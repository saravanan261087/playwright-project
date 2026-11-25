from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

model.save(r"C:\Models\all-MiniLM-L6-v2")

print("Model downloaded")