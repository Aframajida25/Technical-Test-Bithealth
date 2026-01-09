from abc import ABC, abstractmethod
from typing import List

class DocumentStore(ABC):
    @abstractmethod
    def add(self, doc_id: int, vector: List[float], text: str):
        pass

    @abstractmethod
    def search(self, vector: List[float], limit: int) -> List[str]:
        pass
