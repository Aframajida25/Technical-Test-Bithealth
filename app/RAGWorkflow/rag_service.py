class RagService:
    def __init__(self, embedder, store):
        self.embedder = embedder
        self.store = store

    def retrieve(self, question: str):
        vector = self.embedder.embed(question)
        return self.store.search(vector, limit=2)

    def answer(self, context):
        if context:
            return f"I found this: '{context[0][:100]}...'"
        return "Sorry, I don't know."

    def ask(self, question: str):
        context = self.retrieve(question)
        return {
            "answer": self.answer(context),
            "context": context
        }