import folium
from graph_builder import build_graph
from algorithms import nearest_hospital, dijkstra


def node_style(node_type):
    if node_type == "hospital":
        return "red", "plus-sign"
    elif node_type == "train":
        return "green", "info-sign"
    else:
        return "blue", "info-sign"


def draw_graph_map():
    G, scenarios = build_graph()

    # Center on Fulda
    m = folium.Map(location=[50.5558, 9.6808], zoom_start=14)

    # Add nodes
    for node, data in G.nodes(data=True):
        color, icon = node_style(data["type"])

        popup_html = f"""
        <div style="width:250px; font-family: Arial;">
            <h4>{node}</h4>
            <p><b>Type:</b> {data['type']}</p>
            <p><b>Address:</b> {data['address']}</p>
        </div>
        """

        folium.Marker(
            location=[data["latitude"], data["longitude"]],
            tooltip=node,
            popup=folium.Popup(popup_html, max_width=280),
            icon=folium.Icon(color=color, icon=icon)
        ).add_to(m)

    # Draw graph edges
    for u, v, edge_data in G.edges(data=True):
        lat1 = G.nodes[u]["latitude"]
        lon1 = G.nodes[u]["longitude"]
        lat2 = G.nodes[v]["latitude"]
        lon2 = G.nodes[v]["longitude"]

        folium.PolyLine(
            locations=[[lat1, lon1], [lat2, lon2]],
            weight=2,
            opacity=0.6,
            tooltip=f"{u} ↔ {v} ({edge_data['weight']} km)"
        ).add_to(m)

    # Highlight shortest path from each scenario to nearest hospital
    for scenario in scenarios:
        start_node = scenario["start_name"]
        hospital, _, _ = nearest_hospital(G, start_node)
        path, distance, runtime, memory = dijkstra(G, start_node, hospital)

        for i in range(len(path) - 1):
            u = path[i]
            v = path[i + 1]

            lat1 = G.nodes[u]["latitude"]
            lon1 = G.nodes[u]["longitude"]
            lat2 = G.nodes[v]["latitude"]
            lon2 = G.nodes[v]["longitude"]

            folium.PolyLine(
                locations=[[lat1, lon1], [lat2, lon2]],
                color="orange",
                weight=5,
                opacity=0.9,
                tooltip=f"Scenario {scenario['scenario']}: {start_node} → {hospital}"
            ).add_to(m)

    m.save("output/fulda_graph_map.html")
    print("Map saved to output/fulda_graph_map.html")


if __name__ == "__main__":
    draw_graph_map()