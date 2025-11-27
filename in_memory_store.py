# in_memory_store.py
from storage_interface import VectorStoreInterface

class InMemoryStore(VectorStoreInterface):
    def __init__(self):
        self.collections = {}

    def upsert(self, collection_name, points):
        self.collections.setdefault(collection_name, [])
        for p in points:
            self.collections[collection_name].append({
                "id": p.id,
                "vector": p.vector,
                "payload": p.payload
            })

    def search(self, collection_name, vector, limit=5):
        pts = self.collections.get(collection_name, [])
        return [
            type("Hit", (), {
                "id": p["id"],
                "payload": p["payload"],
                "score": 1.0
            })
            for p in pts[:limit]
        ]

    def scroll(self, collection_name: str, limit: int = 10):
        pts = self.collections.get(collection_name, [])
        pts = pts[:limit]

        return ([
            type("Obj", (), {
                "id": p["id"],
                "payload": p["payload"]
            }) for p in pts
        ], None)

    def delete(self, collection_name, points_selector):
        pts = self.collections.get(collection_name, [])
        self.collections[collection_name] = [
            p for p in pts if p["id"] not in points_selector
        ]
