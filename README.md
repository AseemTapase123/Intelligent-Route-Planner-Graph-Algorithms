# Intelligent Route Planner Using Graph Algorithms

An industry-oriented navigation optimization engine that models urban logistics grids as weighted graphs. This system implements core Data Structures and Algorithms (DSA) to calculate the absolute shortest path between municipal landmarks, minimizing transportation costs, travel time, and resource consumption.

---

## 📌 Problem Statement
Modern logistics systems, delivery apps (like Swiggy and Zomato), and ride-sharing networks (like Uber and Ola) face the daily challenge of scaling route management. Navigating a complex city layout manually leads to inefficient path choices, increased fuel consumption, and delivery delays. 

This project solves this challenge by building an optimized routing engine that models city junctions as graph nodes and connecting streets as weighted edges. It processes network topologies to determine the most cost-effective path in sub-quadratic execution time.

---

## 🛠️ Data Structures & Algorithms Used
* **Graph (Adjacency List):** Implemented using hash maps (Python dictionaries) to maintain an $O(V + E)$ memory footprint, enabling $O(1)$ fast edge lookup capabilities for sparse real-world city maps.
* **Min-Heap Priority Queue (`heapq`):** Optimizes node evaluation order inside the routing algorithm, reducing global operational overhead from a naive $O(V^2)$ down to a clean $O((V + E) \log V)$ time complexity.
* **Dijkstra's Algorithm:** The core optimization routing engine used to determine minimum path weights across non-negative network fields.
* **Graph Traversal (BFS & DFS):** Built-in layers that scan topological layouts to verify network reachability and isolate disconnected node locations.

---

## ⚙️ Tech Stack & Virtual Simulation
* **Language:** Python 3.14+
* **Libraries:** NetworkX (Network Topology Modelling), Matplotlib (Data Visualization)
* **Simulation Scope:** This engine generates a virtual city simulation containing 6 core infrastructural nodes (`Tech_Park`, `Subway_Stn`, `Downtown`, `Medical_Hub`, `Residential_Hub`, and `Airport`) mapped with real-world distance constraints.

---

## 🗂️ Folder Structure
```text
Intelligent-Route-Planner-Graph-Algorithms/
│
├── data/
│   └── city_map.json          # Pre-configured virtual city simulation map dataset
│
├── src/
│   ├── __init__.py            # Makes the directory an importable Python package
│   ├── graph_engine.py        # Core Graph data structure (Adjacency List, BFS, DFS)
│   ├── router.py              # Dijkstra's optimization engine implementation
│   └── visualizer.py          # NetworkX and Matplotlib rendering wrapper functions
│
├── outputs/
│   └── route_report.txt       # Saved text files containing generated route logs
│
├── images/
│   ├── graph_visual.png       # Generated image files of the city map visualization
│   └── terminal_run.png       # Screenshot capture of the active CLI menu running
│
├── docs/
│   └── architecture_guide.md  # Extended documentation breaking down algorithm analytics
│
├── README.md                  # Comprehensive portfolio presentation page
└── requirements.txt           # File containing external framework dependencies