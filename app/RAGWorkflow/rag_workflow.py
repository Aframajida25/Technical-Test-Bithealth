from langgraph.graph import StateGraph, END

class RagWorkflow:
    def __init__(self, rag_service):
        self.service = rag_service

        graph = StateGraph(dict)
        graph.add_node("retrieve", self._retrieve)
        graph.add_node("answer", self._answer)

        graph.set_entry_point("retrieve")
        graph.add_edge("retrieve", "answer")
        graph.add_edge("answer", END)

        self.chain = graph.compile()

    def _retrieve(self, state):
        state["context"] = self.service.retrieve(state["question"])
        return state

    def _answer(self, state):
        state["answer"] = self.service.answer(state["context"])
        return state

    def run(self, question: str):
        return self.chain.invoke({"question": question})