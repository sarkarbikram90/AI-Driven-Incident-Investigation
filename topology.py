# Creates infrastructure map.

import networkx as nx

def build_topology():

    G = nx.Graph()

    nodes = [
        "User",
        "Load Balancer",
        "API Gateway",
        "Payments API",
        "Auth Service",
        "Orders DB",
        "Redis Cache"
    ]

    edges = [
        ("User","Load Balancer"),
        ("Load Balancer","API Gateway"),
        ("API Gateway","Payments API"),
        ("API Gateway","Auth Service"),
        ("Payments API","Orders DB"),
        ("Payments API","Redis Cache")
    ]

    G.add_nodes_from(nodes)
    G.add_edges_from(edges)

    return G