from collections import deque

class Graph:
    """
    Represents a city map as a Weighted, Undirected Graph using an Adjacency List.
    Provides standard graph traversal methods (BFS, DFS) to assess reachability.
    """
    def __init__(self):
        # Adjacency list format: { node: [(neighbor, weight), ...] }
        self.adj_list = {}

    def add_node(self, node):
        """Adds a new location (node) to the graph if it doesn't exist."""
        if node not in self.adj_list:
            self.adj_list[node] = []

    def add_edge(self, u, v, weight):
        """Adds a bi-directional weighted road (edge) between locations u and v."""
        self.add_node(u)
        self.add_node(v)
        # Assuming undirected roads for general city simulation
        self.adj_list[u].append((v, weight))
        self.adj_list[v].append((u, weight))

    def get_neighbors(self, node):
        """Returns a list of tuples representing neighbors and road weights."""
        return self.adj_list.get(node, [])

    def get_all_nodes(self):
        """Returns a list of all unique locations present in the graph."""
        return list(self.adj_list.keys())

    def bfs(self, start_node):
        """
        Performs Breadth-First Search (BFS) to explore network layers.
        Useful for calculating the fewest number of connections/hops.
        """
        visited = set()
        queue = deque([start_node])
        order_of_visit = []

        visited.add(start_node)
        while queue:
            curr = queue.popleft()
            order_of_visit.append(curr)
            for neighbor, _ in self.get_neighbors(curr):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order_of_visit

    def dfs(self, start_node):
        """
        Performs iterative Depth-First Search (DFS) to explore deep structural paths.
        """
        visited = set()
        stack = [start_node]
        order_of_visit = []

        while stack:
            curr = stack.pop()
            if curr not in visited:
                visited.add(curr)
                order_of_visit.append(curr)
                # Reverse to maintain consistent left-to-right processing order
                for neighbor, _ in reversed(self.get_neighbors(curr)):
                    if neighbor not in visited:
                        stack.append(neighbor)
        return order_of_visit