# langgraph/graph.py
END = "END"

class StateGraph:
    def __init__(self, schema_type=None):
        self.nodes = {}
        self.entry = None

    def add_node(self, name, func):
        self.nodes[name] = func

    def set_entry_point(self, name):
        self.entry = name

    def add_edge(self, a, b):
        # Stub: edges ignored because we execute in simple flow
        pass

    def compile(self):
        def invoke_sync(state):
            if self.entry and self.entry in self.nodes:
                state = self.nodes[self.entry](state)
            if "retrieve_documents" in self.nodes:
                state = self.nodes["retrieve_documents"](state)
            if "generate_answer" in self.nodes:
                state = self.nodes["generate_answer"](state)
            return state

        class Runner:
            def invoke(self_inner, state):
                return invoke_sync(state)

        return Runner()
