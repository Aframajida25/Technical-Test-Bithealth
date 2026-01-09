from fastapi import APIRouter
import time
from app.models.schemas import QuestionRequest, DocumentRequest

def create_router(workflow, store, embedder):
    router = APIRouter()

    @router.post("/ask")
    def ask(req: QuestionRequest):
        start = time.time()
        result = workflow.run(req.question)
        return {
            "question": req.question,
            "answer": result["answer"],
            "context_used": result.get("context", []),
            "latency_sec": round(time.time() - start, 3)
        }

    @router.post("/add")
    def add(req: DocumentRequest):
        vector = embedder.embed(req.text)
        doc_id = int(time.time() * 1000)
        store.add(doc_id, vector, req.text)
        return {"id": doc_id, "status": "added"}

    return router
