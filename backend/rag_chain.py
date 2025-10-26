from backend.config import supabase
from backend.embedding import generate_embedding
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

VECTOR_DIM = 1536  # embedding dimension

def query_product_knowledge(user_query, top_k=3):
    """
    Given a user query, retrieve top_k relevant product documents 
    from Supabase vector store and generate AI answer.
    """
    # 1️⃣ Generate embedding for user query
    query_embedding = generate_embedding(user_query)

    # 2️⃣ Retrieve top_k similar rows from Supabase
    response = supabase.rpc(
        "match_product_vectors",
        {
            "query_embedding": query_embedding,
            "match_count": top_k
        }
    ).execute()

    results = response.data
    context_text = "\n".join([row["content"] for row in results]) if results else ""

    # 3️⃣ Ask OpenAI to answer using context
    prompt = f"""
    You are a helpful assistant. Use the following product info to answer the question.
    Product info:
    {context_text}

    Question: {user_query}
    Answer in a concise and informative manner.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content, results  # ✅ return results as well
