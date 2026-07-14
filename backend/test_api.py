import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# Load .env file
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("Missing GOOGLE_API_KEY in .env")

# ----- Test Embeddings -----
print("🔹 Testing Embeddings with Google Embedding Model...")
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GOOGLE_API_KEY
)

text = "Artificial intelligence is transforming industries."
vector = embeddings.embed_query(text)

print(f"Embedding dimension: {len(vector)}")
print(f"First 5 numbers: {vector[:5]}")
print("-" * 60)


# ----- Test Gemini Flash -----
print("🔹 Testing Gemini 2.0 Flash...")
flash_llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)

flash_response = flash_llm.invoke("Explain quantum computing in one sentence.")
print(f"Gemini Flash says: {flash_response.content}")
print("-" * 60)


