"""
visualization.py
-----------------
This module handles the visualization of the social network graph.
We use matplotlib to draw the graph and highlight important nodes.
"""

import os
import networkx as nx
import matplotlib.pyplot as plt


def plot_network_graph(G, save_path="results/graph_visualization.png"):
    """
    Plot the social network graph and save it as an image.
    
    Nodes are colored based on their degree (number of connections).
    Higher degree nodes appear in a warmer color and are drawn larger.
    
    Args:
        G (networkx.Graph): The input graph.
        save_path (str): File path to save the plot image.
    """
    # Set up the figure size
    plt.figure(figsize=(12, 8))

    # Use spring layout - it positions nodes so connected ones are closer together
    pos = nx.spring_layout(G, seed=42)

    # Get the degree of each node to use for coloring and sizing
    node_degrees = dict(G.degree())
    node_sizes = [300 + (node_degrees[node] * 80) for node in G.nodes()]
    node_colors = [node_degrees[node] for node in G.nodes()]

    # Draw the edges first (so nodes appear on top)
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color="gray")

    # Draw the nodes with colors based on degree
    nodes = nx.draw_networkx_nodes(
        G, pos,
        node_size=node_sizes,
        node_color=node_colors,
        cmap=plt.cm.YlOrRd,   # Yellow-Orange-Red colormap
        edgecolors="black",
        linewidths=0.5
    )

    # Draw the node labels
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")

    # Add a colorbar to show what the colors mean
    plt.colorbar(nodes, label="Node Degree (Number of Connections)")

    # Add title and clean up the plot
    plt.title("Zachary's Karate Club - Social Network Graph", fontsize=14, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()

    # Make sure the results folder exists
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    # Save the plot
    plt.savefig(save_path, dpi=150, bbox_inches="tight")
    print(f"Graph visualization saved to: {save_path}")

    # Show the plot on screen
    plt.show()


# Quick test
if __name__ == "__main__":
    G = nx.karate_club_graph()
    plot_network_graph(G)
