"""
main.py
-------
Main entry point for the Social Network Influence Analyzer.
This script ties everything together - it loads the graph, runs the
centrality analysis, and creates the visualization.

Run this file with:
    python src/main.py
"""

import os
import sys

# Make sure Python can find the other modules in the src/ folder
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from graph_loader import load_karate_club_graph
from centrality_analysis import print_centrality_summary
from visualization import plot_network_graph

# Get the project root directory (one level up from src/)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    """Main function to run the full analysis pipeline."""

    print("=" * 55)
    print("   SOCIAL NETWORK INFLUENCE ANALYZER")
    print("   Analyzing Zachary's Karate Club Dataset")
    print("=" * 55)
    print()

    # Step 1: Load the graph
    print("[Step 1] Loading the social network graph...")
    G = load_karate_club_graph()

    # Step 2: Run centrality analysis and print results
    print("[Step 2] Calculating centrality metrics...")
    print_centrality_summary(G)

    # Step 3: Visualize the graph
    print("[Step 3] Generating network visualization...")
    save_path = os.path.join(PROJECT_ROOT, "results", "graph_visualization.png")
    plot_network_graph(G, save_path=save_path)

    print()
    print("=" * 55)
    print("   Analysis complete! Check the results/ folder")
    print("   for the saved graph visualization.")
    print("=" * 55)


if __name__ == "__main__":
    main()
