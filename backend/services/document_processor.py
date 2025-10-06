import uuid

class DocumentProcessor:
    """
    Simple document processor to simulate embeddings generation
    """
    def __init__(self):
        self.docs = {}  # store docs in-memory for demo, key=doc_id

    def process_document(self, filename: str, content: str) -> str:
        """
        Process single document:
        - Generate doc_id
        - Store content (can add embedding generation here)
        """
        doc_id = str(uuid.uuid4())
        self.docs[doc_id] = {
            "filename": filename,
            "content": content
        }
        print(f"Processed document: {filename}, doc_id: {doc_id}")
        return doc_id