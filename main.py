from fastapi import FastAPI
from app.EmbeddingService.embedding import EmbeddingService
from app.DocumentStore.memory_store import InMemoryStore
from app.RAGWorkflow.rag_service import RagService
from app.RAGWorkflow.rag_workflow import RagWorkflow
from app.API.routes import create_router

def create_app():
    app = FastAPI(title="Learning RAG Demo")

    embedder = EmbeddingService()
    store = InMemoryStore()  # gampang ganti ke QdrantStore
    rag_service = RagService(embedder, store)
    workflow = RagWorkflow(rag_service)

    app.include_router(create_router(workflow, store, embedder))
    return app

app = create_app()