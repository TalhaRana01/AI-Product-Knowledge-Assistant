import os
from dotenv import load_dotenv
from supabase import create_client

# Load environment variables
load_dotenv()

# Environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Validation (optional but helpful)
if not all([OPENAI_API_KEY, SUPABASE_URL, SUPABASE_KEY]):
    raise ValueError("❌ Missing environment variables. Please check your .env file.")

# Create Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

