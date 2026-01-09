from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
from app.DocumentStore.base import DocumentStore

class QdrantStore(DocumentStore):
    def __init__(self, url: str, collection: str, dim: int):
        self.client = QdrantClient(url)
        self.collection = collection

        self.client.recreate_collection(
            collection_name=collection,
            vectors_config=VectorParams(size=dim, distance=Distance.COSINE)
        )

    def add(self, doc_id, vector, text):
        self.client.upsert(
            collection_name=self.collection,
            points=[
                PointStruct(
                    id=doc_id,
                    vector=vector,
                    payload={"text": text}
                )
            ]
        )

    def search(self, vector, limit):
        hits = self.client.search(
            collection_name=self.collection,
            query_vector=vector,
            limit=limit
        )
        return [h.payload["text"] for h in hits]
