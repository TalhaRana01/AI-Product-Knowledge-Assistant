from supabase import create_client
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Function to insert vector data
def save_embedding(product_name, text, embedding):
    try:
        response = supabase.table("product_vectors").insert({
            "product_name": product_name,
            "content": text,
            "embedding": embedding
        }).execute()
        print("✅ Saved to Supabase:", response)
    except Exception as e:
        print("❌ Error saving embedding:", e)


# Function to retrieve all embeddings (for testing)
def fetch_all_embeddings():
    try:
        response = supabase.table("product_vectors").select("*").execute()
        return response.data
    except Exception as e:
        print("❌ Error fetching embeddings:", e)
        return []


if __name__ == "__main__":
    from backend.embedding import generate_embedding


    text = "This is a sample product description for AI knowledge assistant."
    embedding = generate_embedding(text)
    save_embedding("Sample Product", text, embedding)
