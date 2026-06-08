import os
from src.graph_engine import Graph
from src.router import Router
from src.visualizer import visualize_city_graph

def initialize_simulation_dataset():
    """Seeds the graph with simulated city locations and route metrics."""
    city_map = Graph()
    
    # Base real-world simulated distance metrics (Kilometers / Minutes)
    city_map.add_edge("Tech_Park", "Subway_Stn", 5)
    city_map.add_edge("Tech_Park", "Downtown", 14)
    city_map.add_edge("Subway_Stn", "Medical_Hub", 4)
    city_map.add_edge("Subway_Stn", "Downtown", 8)
    city_map.add_edge("Medical_Hub", "Airport", 12)
    city_map.add_edge("Downtown", "Airport", 6)
    city_map.add_edge("Downtown", "Residential_Hub", 10)
    city_map.add_edge("Residential_Hub", "Airport", 5)
    
    return city_map

def display_cli_menu():
    print("\n" + "="*50)
    print("   INTELLIGENT ROUTE PLANNER DEVELOPER MENU")
    print("="*50)
    print("1. View All Registered Map Locations")
    print("2. Run Network Reachability Scan (BFS Traversal)")
    print("3. Run Deep Structure Map Scan (DFS Traversal)")
    print("4. Find Optimal Shortest Route (Dijkstra Optimization)")
    print("5. Exit Application")
    print("="*50)

def main():
    # Initialize the city map dataset
    city_map = initialize_simulation_dataset()
    
    while True:
        display_cli_menu()
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == '1':
            print("\n📍 Available Locations in Graph Object Matrix:")
            for node in city_map.get_all_nodes():
                print(f" - {node}")
                for neighbor, weight in city_map.get_neighbors(node):
                    print(f"    └── Connects to {neighbor} ({weight} km/min)")

        elif choice == '2':
            start = input("Enter starting node for exploration scan: ").strip()
            if start in city_map.get_all_nodes():
                scan_res = city_map.bfs(start)
                print(f"\n⚡ BFS Layer Sequence Discovery: {' -> '.join(scan_res)}")
            else:
                print("❌ Location missing from map database registry.")

        elif choice == '3':
            start = input("Enter starting node for deep map scan: ").strip()
            if start in city_map.get_all_nodes():
                scan_res = city_map.dfs(start)
                print(f"\n🌲 DFS Deep Sequence Discovery: {' -> '.join(scan_res)}")
            else:
                print("❌ Location missing from map database registry.")

        elif choice == '4':
            src = input("Enter Departure Location (Source): ").strip()
            dest = input("Enter Arrival Location (Destination): ").strip()
            
            path, total_cost = Router.find_shortest_path(city_map, src, dest)
            
            if path:
                print("\n" + "🏁" + "═"*40 + "🏁")
                print("         OPTIMIZED ROUTE METRIC REPORT")
                print("═"*42)
                print(f"👉 Route Sequence : {' ➔ '.join(path)}")
                print(f"👉 Total Investment : {total_cost} Cost-Units (km / mins)")
                print(f"👉 Total Node Hops : {len(path) - 1} stops")
                print("═"*42)
                
                # Trigger NetworkX visualization
                visualize_city_graph(city_map, optimal_path=path)
            else:
                print("❌ No clear navigatable routing exists between selected locations.")

        elif choice == '5':
            print("\n👋 Shutting down the route planning simulation engine.")
            break
        else:
            print("❌ Invalid menu item selection. Try again.")

if __name__ == "__main__":
    main()