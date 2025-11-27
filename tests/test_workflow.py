# tests/test_workflow.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from main import create_initial_state, generate_answer_node

def test_generate_answer_no_docs():
    state = create_initial_state("hello")
    state["retrieved_docs"] = []
    state = generate_answer_node(state)
    assert "No relevant documents found" in state["final_answer"]

def test_generate_answer_with_docs():
    state = create_initial_state("hello")
    state["retrieved_docs"] = [{"content": "Document contoh"}]
    state = generate_answer_node(state)
    assert "Based on the document" in state["final_answer"]
