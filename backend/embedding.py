from openai import OpenAI
from backend.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_embedding(text: str):
    """
    Convert a given text into a vector (embedding) using OpenAI API.
    """
    try:
        response = client.embeddings.create(
            model="text-embedding-3-small",  # lightweight, cost-efficient
            input=text
        )
        embedding = response.data[0].embedding
        return embedding
    except Exception as e:
        print("❌ Error generating embedding:", e)
        return None
