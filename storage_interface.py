# storage_interface.py
from abc import ABC, abstractmethod

class VectorStoreInterface(ABC):
    @abstractmethod
    def upsert(self, collection_name: str, points):
        pass

    @abstractmethod
    def search(self, collection_name: str, vector, limit: int = 5):
        pass

    @abstractmethod
    def scroll(self, collection_name: str, limit: int = 10):
        pass

    @abstractmethod
    def delete(self, collection_name: str, points_selector):
        pass
