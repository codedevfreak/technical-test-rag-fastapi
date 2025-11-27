# ===============================
# PATCH FALLBACK UNTUK LANGGRAPH
# ===============================
try:
    from langgraph.graph import StateGraph, END
except Exception:
    from langgraph.graph import StateGraph, END  # gunakan stub graph.py


# ===============================
# PATCH FALLBACK UNTUK QDRANT
# ===============================
try:
    from qdrant_client import QdrantClient
    from qdrant_client.models import PointStruct, VectorParams, Distance
    QDRANT_AVAILABLE = True
except Exception:
    from fallback_qdrant import InMemoryQdrant as QdrantClient
    QDRANT_AVAILABLE = False

    class PointStruct:
        def __init__(self, id, vector, payload):
            self.id = id
            self.vector = vector
            self.payload = payload

    class VectorParams:
        def __init__(self, size, distance=None):
            self.size = size

    class Distance:
        COSINE = "cosine"


# ===================================
# IMPORT STANDARD PYTHON / FASTAPI
# ===================================
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel


# ==============================
# MODEL PAYLOAD UNTUK FASTAPI
# ==============================
class IngestRequest(BaseModel):
    content: str

class QueryRequest(BaseModel):
    query: str


# ==============================
# INISIALISASI VECTOR STORE
# ==============================
vector_size = 5  # Hardcoded example

client = QdrantClient()  # Jika Qdrant asli: otomatis memakai server
collection_name = "documents"

try:
    client.create_collection(
        collection_name,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
    )
except Exception:
    pass


# ==============================
# HELPER FUNCTION
# ==============================
def embed_text(text: str):
    return np.random.rand(vector_size).tolist()


# ==============================
# NODES UNTUK LANGGRAPH WORKFLOW
# ==============================
def create_initial_state(query: str):
    return {
        "query": query,
        "query_vector": embed_text(query),
        "retrieved_docs": [],
        "final_answer": "",
    }


def retrieve_documents_node(state):
    hits = client.search(
        collection_name=collection_name,
        query_vector=state["query_vector"],
        limit=3,
    )
    state["retrieved_docs"] = [h.payload for h in hits]
    return state


def generate_answer_node(state):
    docs = state["retrieved_docs"]

    if not docs:
        state["final_answer"] = "No relevant documents found for your query."
    else:
        state["final_answer"] = (
            "Based on the document, here is the answer: "
            + docs[0].get("content", "")
        )
    return state


# ==============================
# BANGUN WORKFLOW LANGGRAPH
# ==============================
def build_workflow():
    graph = StateGraph(dict)

    graph.add_node("retrieve_documents", retrieve_documents_node)
    graph.add_node("generate_answer", generate_answer_node)

    graph.set_entry_point("retrieve_documents")
    graph.add_edge("retrieve_documents", "generate_answer")

    return graph.compile()


workflow = build_workflow()


# ==============================
# FASTAPI SETUP
# ==============================
app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest")
def ingest(req: IngestRequest):
    vec = embed_text(req.content)
    point = PointStruct(id=str(np.random.randint(1000000)), vector=vec, payload={"content": req.content})
    client.upsert(collection_name, [point])
    return {"status": "stored", "content": req.content}


@app.post("/query")
def query(req: QueryRequest):
    state = create_initial_state(req.query)
    result = workflow.invoke(state)
    return result
