from graph_builder import build_graph
from algorithms import dijkstra, a_star, nearest_hospital

G, scenarios = build_graph()

start_node = "Fulda Bahnhof"
goal_node = "Klinikum Fulda"

print("Testing Dijkstra")
path, distance, runtime, memory = dijkstra(G, start_node, goal_node)
print("Path:", path)
print("Distance:", distance, "km")
print("Runtime:", runtime, "ms")
print("Memory:", memory, "KB")

print("\nTesting A*")
path, distance, runtime, memory = a_star(G, start_node, goal_node)
print("Path:", path)
print("Distance:", distance, "km")
print("Runtime:", runtime, "ms")
print("Memory:", memory, "KB")

print("\nNearest hospital from Fulda Bahnhof")
hospital, path, distance = nearest_hospital(G, start_node)
print("Nearest hospital:", hospital)
print("Path:", path)
print("Distance:", distance, "km")