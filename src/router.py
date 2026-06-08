import heapq

class Router:
    """
    Algorithmic processing engine responsible for calculating optimal routing solutions.
    Uses Dijkstra's shortest path algorithm optimized with a binary Min-Heap.
    """
    @staticmethod
    def find_shortest_path(graph, source, destination):
        """
        Computes the absolute shortest path using a Min-Heap priority queue.
        Time Complexity: O((V + E) * log V)
        Space Complexity: O(V + E)
        """
        if source not in graph.adj_list or destination not in graph.adj_list:
            return None, float('inf')

        # Min-Heap stores elements as: (current_accumulated_weight, current_node)
        priority_queue = [(0, source)]
        
        # Track minimal cost distance values mapped to each node location
        distances = {node: float('inf') for node in graph.get_all_nodes()}
        distances[source] = 0

        # Backtracking map: { child_node: parent_node }
        parent_map = {node: None for node in graph.get_all_nodes()}

        while priority_queue:
            curr_dist, curr_node = heapq.heappop(priority_queue)

            # Destination optimization checkpoint short-circuit
            if curr_node == destination:
                break

            # Skip stale evaluation entries inside the heap
            if curr_dist > distances[curr_node]:
                continue

            for neighbor, weight in graph.get_neighbors(curr_node):
                distance_via_curr = curr_dist + weight
                
                # Relaxation Step
                if distance_via_curr < distances[neighbor]:
                    distances[neighbor] = distance_via_curr
                    parent_map[neighbor] = curr_node
                    heapq.heappush(priority_queue, (distance_via_curr, neighbor))

        # Reconstruct the optimal chronological path array via backtracking
        path = []
        curr = destination
        while curr is not None:
            path.append(curr)
            curr = parent_map[curr]
        path.reverse()

        # Verify that a valid connected path was actually discovered
        if path[0] == source:
            return path, distances[destination]
        return None, float('inf')