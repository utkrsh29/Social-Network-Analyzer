"""
graph_loader.py
---------------
This module handles loading the social network graph dataset.
We use Zachary's Karate Club graph which comes built-in with NetworkX.
"""

import networkx as nx


def load_karate_club_graph():
    """
    Load the Zachary Karate Club graph from NetworkX.
    
    Returns:
        G (networkx.Graph): The karate club social network graph.
    """
    # Load the built-in karate club dataset
    G = nx.karate_club_graph()

    print(f"Graph loaded successfully!")
    print(f"Number of nodes (members): {G.number_of_nodes()}")
    print(f"Number of edges (connections): {G.number_of_edges()}")
    print()

    return G


# Quick test - only runs if this file is executed directly
if __name__ == "__main__":
    graph = load_karate_club_graph()
    print("Sample edges:", list(graph.edges())[:5])
