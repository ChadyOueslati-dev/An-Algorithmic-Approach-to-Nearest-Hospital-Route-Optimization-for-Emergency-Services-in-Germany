import math
import networkx as nx 
from data_loader import load_all_data


def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two coordinates in kilometers.
    """
    R = 6371

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


def build_graph():
    locations, hospitals, scenarios = load_all_data()

    G = nx.Graph()

    # Add POIs and hospitals as graph nodes
    all_nodes = locations + hospitals

    for place in all_nodes:
        G.add_node(
            place["name"],
            type=place["type"],
            address=place["address"],
            latitude=place["latitude"],
            longitude=place["longitude"]
        )

    # Connect each node to its 3 nearest neighbors
    for place in all_nodes:
        distances = []

        for other in all_nodes:
            if place["name"] != other["name"]:
                dist = haversine(
                    place["latitude"], place["longitude"],
                    other["latitude"], other["longitude"]
                )
                distances.append((other["name"], dist))

        distances.sort(key=lambda x: x[1])

        # connect to 3 nearest nodes
        for neighbor_name, dist in distances[:3]:
            G.add_edge(place["name"], neighbor_name, weight=round(dist, 3))

    return G, scenarios


if __name__ == "__main__":
    G, scenarios = build_graph()

    print("Nodes:")
    for node, data in G.nodes(data=True):
        print(node, data)

    print("\nEdges:")
    for u, v, data in G.edges(data=True):
        print(u, "<->", v, data)

    print("\nScenarios:")
    for scenario in scenarios:
        print(scenario)