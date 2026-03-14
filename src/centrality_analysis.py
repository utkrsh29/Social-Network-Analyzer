"""
centrality_analysis.py
----------------------
This module calculates centrality metrics for the social network graph.
Centrality metrics help us figure out which nodes (people) are the most
influential or important in the network.
"""

import networkx as nx
import pandas as pd


def calculate_degree_centrality(G):
    """
    Calculate degree centrality for each node.
    
    Degree centrality = number of connections a node has / total possible connections.
    A node with high degree centrality is directly connected to many other nodes.
    
    Args:
        G (networkx.Graph): The input graph.
    
    Returns:
        dict: A dictionary mapping each node to its degree centrality score.
    """
    degree_cent = nx.degree_centrality(G)
    return degree_cent


def calculate_betweenness_centrality(G):
    """
    Calculate betweenness centrality for each node.
    
    Betweenness centrality measures how often a node lies on the shortest path
    between two other nodes. A node with high betweenness centrality acts as
    a "bridge" connecting different parts of the network.
    
    Args:
        G (networkx.Graph): The input graph.
    
    Returns:
        dict: A dictionary mapping each node to its betweenness centrality score.
    """
    betweenness_cent = nx.betweenness_centrality(G)
    return betweenness_cent


def get_top_influential_nodes(G, top_n=5):
    """
    Find the top N most influential nodes based on degree and betweenness centrality.
    
    We combine both metrics to get a more complete picture of influence.
    The combined score is just the average of the two centrality values.
    
    Args:
        G (networkx.Graph): The input graph.
        top_n (int): Number of top nodes to return (default is 5).
    
    Returns:
        pandas.DataFrame: A DataFrame with the top influential nodes and their scores.
    """
    # Calculate both centrality metrics
    degree_cent = calculate_degree_centrality(G)
    betweenness_cent = calculate_betweenness_centrality(G)

    # Build a list of results for each node
    results = []
    for node in G.nodes():
        combined_score = (degree_cent[node] + betweenness_cent[node]) / 2
        results.append({
            "Node": node,
            "Degree Centrality": round(degree_cent[node], 4),
            "Betweenness Centrality": round(betweenness_cent[node], 4),
            "Combined Score": round(combined_score, 4)
        })

    # Create a DataFrame and sort by combined score
    df = pd.DataFrame(results)
    df = df.sort_values(by="Combined Score", ascending=False).reset_index(drop=True)

    # Return only the top N rows
    return df.head(top_n)


def print_centrality_summary(G):
    """
    Print a formatted summary of the centrality analysis to the console.
    
    Args:
        G (networkx.Graph): The input graph.
    
    Returns:
        pandas.DataFrame: The top influential nodes DataFrame.
    """
    print("=" * 55)
    print("       CENTRALITY ANALYSIS RESULTS")
    print("=" * 55)

    # Get degree centrality
    degree_cent = calculate_degree_centrality(G)
    print("\n--- Degree Centrality (top 5) ---")
    sorted_degree = sorted(degree_cent.items(), key=lambda x: x[1], reverse=True)
    for node, score in sorted_degree[:5]:
        print(f"  Node {node:>2}: {score:.4f}")

    # Get betweenness centrality
    betweenness_cent = calculate_betweenness_centrality(G)
    print("\n--- Betweenness Centrality (top 5) ---")
    sorted_betweenness = sorted(betweenness_cent.items(), key=lambda x: x[1], reverse=True)
    for node, score in sorted_betweenness[:5]:
        print(f"  Node {node:>2}: {score:.4f}")

    # Get combined top influential nodes
    print("\n--- Top 5 Most Influential Nodes (Combined Score) ---")
    top_df = get_top_influential_nodes(G, top_n=5)
    print(top_df.to_string(index=False))
    print()

    return top_df
