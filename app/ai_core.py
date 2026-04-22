import os
import chromadb
from openai import OpenAI
from chromadb.config import Settings

# --- LLM Integration (LM Studio) ---
# LM Studio runs a local server mimicking the OpenAI API. By default, it runs on port 1234.
# We set a dummy API key because LM Studio ignores it, but the client requires one.
LM_STUDIO_URL = "http://localhost:1234/v1"
client = OpenAI(base_url=LM_STUDIO_URL, api_key="lm-studio")

def query_llm(prompt, system_message="You are a helpful, highly organized assistant."):
    """Sends a query to the local LLM running in LM Studio."""
    try:
        response = client.chat.completions.create(
            model="local-model", # The specific model name doesn't matter for LM Studio
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error communicating with LM Studio: {e}\n\nPlease make sure LM Studio is running and the local server is started on port 1234."


# --- Vector Database Integration (ChromaDB) ---
# We use ChromaDB to store the extracted text from files so the AI can search through them.
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "chroma_db")

# Initialize the Chroma client with persistent storage
chroma_client = chromadb.PersistentClient(path=DB_PATH)

# Get or create a collection (like a table in a database)
collection = chroma_client.get_or_create_collection(name="workspace_memory")

def add_to_memory(document_text, metadata=None, doc_id=None):
    """Adds a document to the local vector database."""
    if metadata is None:
        metadata = {}
    if doc_id is None:
        import uuid
        doc_id = str(uuid.uuid4())

    collection.add(
        documents=[document_text],
        metadatas=[metadata],
        ids=[doc_id]
    )
    return doc_id

def search_memory(query, n_results=3):
    """Searches the local database for relevant documents."""
    if collection.count() == 0:
        return []
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    # Return a list of the text documents that matched
    if results['documents']:
        return results['documents'][0]
    return []

def get_all_memory():
    """Retrieves everything currently in memory (useful for summarization)."""
    results = collection.get()
    return results['documents'] if 'documents' in results else []
