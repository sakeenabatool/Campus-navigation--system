class Node:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y


class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = {}

    def add_node(self, name, x, y):
        node = Node(name, x, y)
        self.nodes[name] = node
        self.edges[name] = []

    def add_edge(self, from_node, to_node, cost):
        self.edges[from_node].append((to_node, cost))
        self.edges[to_node].append((from_node, cost))


def create_sample_campus():
    graph = Graph()

    # Nodes (name, x, y)
    graph.add_node("Main Gate", 0, 0)
    graph.add_node("Admin Block", 2, 4)
    graph.add_node("Library", 5, 5)
    graph.add_node("Cafeteria", 8, 3)
    graph.add_node("Computer Lab", 6, 8)
    graph.add_node("Auditorium", 10, 7)
    graph.add_node("Sports Complex", 12, 2)
    graph.add_node("Playground", 4, -2)
    graph.add_node("Science Lab", 7, 10)
    graph.add_node("Parking Lot", -2, 1)

    # Edges (bi-directional with cost)
    graph.add_edge("Main Gate", "Admin Block", 5)
    graph.add_edge("Main Gate", "Playground", 3)
    graph.add_edge("Main Gate", "Parking Lot", 2)
    graph.add_edge("Admin Block", "Library", 3)
    graph.add_edge("Admin Block", "Cafeteria", 6)
    graph.add_edge("Library", "Computer Lab", 4)
    graph.add_edge("Library", "Cafeteria", 6)
    graph.add_edge("Computer Lab", "Auditorium", 4)
    graph.add_edge("Cafeteria", "Auditorium", 5)
    graph.add_edge("Cafeteria", "Sports Complex", 4)
    graph.add_edge("Computer Lab", "Science Lab", 3)
    graph.add_edge("Science Lab", "Auditorium", 4)
    graph.add_edge("Playground", "Cafeteria", 7)
    graph.add_edge("Parking Lot", "Admin Block", 5)

    return graph