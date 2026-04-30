import chromadb
import uuid
from datetime import datetime
import os

class NetOpsMemory:
    def __init__(self, db_path: str = None):
        if db_path is None:
            # Use a path relative to the script location
            base_dir = os.path.dirname(os.path.abspath(__file__))
            db_path = os.path.join(base_dir, "chroma_db")
            
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(name="netops_knowledge")

    def save_experience(self, issue: str, cause: str, fix: str) -> str:
        """Saves a troubleshooting success story."""
        doc_content = f"ISSUE: {issue}\nCAUSE: {cause}\nFIX: {fix}"
        doc_id = str(uuid.uuid4())
        
        self.collection.add(
            documents=[doc_content],
            metadatas=[{"timestamp": datetime.now().isoformat(), "issue": issue}],
            ids=[doc_id]
        )
        return f"SUCCESS: Experience saved to memory (ID: {doc_id})"

    def search_memory(self, query: str, n_results: int = 2) -> str:
        """Retrieves relevant past experiences."""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        if not results['documents'] or len(results['documents'][0]) == 0:
            return "MEMORY_EMPTY: No past experiences match this query."
        
        output = "--- RELEVANT PAST EXPERIENCES ---\n"
        for doc in results['documents'][0]:
            output += f"{doc}\n---\n"
        return output
