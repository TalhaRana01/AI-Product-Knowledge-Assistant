from backend.vector_store import save_embedding
from backend.embedding import generate_embedding

text = "This is a sample product for AI knowledge assistant."
embedding = generate_embedding(text)
save_embedding("Sample Product", text, embedding)

