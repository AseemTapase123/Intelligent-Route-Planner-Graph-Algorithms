import networkx as nx
import matplotlib.pyplot as plt

def visualize_city_graph(graph, optimal_path=None):
    """
    Uses NetworkX to build an interactive, clear schematic visual representation 
    of the city map grid layout and highlights the computed shortest path.
    """
    G = nx.Graph()
    for node in graph.get_all_nodes():
        for neighbor, weight in graph.get_neighbors(node):
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(10, 7))

    # Render base city node elements
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='lightblue')
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    
    # FIX: Removed the incorrect 'edgelights=True' argument
    nx.draw_networkx_edges(G, pos, edge_color='gray', width=1.5, style='dashed')
    
    # Highlight the computed shortest path in bright orange-red
    if optimal_path:
        path_edges = list(zip(optimal_path, optimal_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='orangered', width=3.5, style='solid')
        nx.draw_networkx_nodes(G, pos, nodelist=optimal_path, node_size=800, node_color='orange')

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=9)

    plt.title("Intelligent Route Planner Map Simulation Engine", fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    print("\n[Visualizer] Generating graphical map view pop-up...")
    plt.show()