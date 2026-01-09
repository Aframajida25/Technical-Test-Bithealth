from app.DocumentStore.base import DocumentStore

class InMemoryStore(DocumentStore):
    def __init__(self):
        self.docs = []

    def add(self, doc_id, vector, text):
        self.docs.append(text)

    def search(self, vector, limit):
        return self.docs[:limit] if self.docs else []
