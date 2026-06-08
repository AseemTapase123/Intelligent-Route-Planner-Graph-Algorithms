# Architectural Design & Complexity Guide

## 1. Algorithmic Complexity Breakdowns

| Core Engine Function | Underlying Data Structure | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Graph Storage** | Hash-Map Adjacency List | $O(1)$ node entry insertion | $O(V + E)$ minimal footprint |
| **Reachability Scan (BFS)** | Double-Ended Queue (`collections.deque`) | $O(V + E)$ linear search | $O(V)$ tracking allocations |
| **Deep Map Scan (DFS)** | System Memory Stack array | $O(V + E)$ linear search | $O(V)$ stack depth tracking |
| **Route Optimization** | Binary Min-Heap (`heapq` tree) | $O((V + E) \log V)$ | $O(V + E)$ relaxation arrays |

## 2. Graph Sparsity Realities
In standard municipal layouts, real-world road networks represent **Sparse Graphs** ($E \ll V^2$). Each vertex/intersection typically connects to an average of 3 to 4 adjacent neighbor lanes. Storing these networks in a dense Matrix format wastes structural memory space. Using an Adjacency List keeps memory configurations efficient.