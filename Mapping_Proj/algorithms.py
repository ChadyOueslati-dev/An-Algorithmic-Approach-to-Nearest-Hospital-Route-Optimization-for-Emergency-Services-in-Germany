import heapq
import math
import time
import tracemalloc


def haversine(lat1, lon1, lat2, lon2):
    R = 6371

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


def reconstruct_path(previous, start, goal):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = previous.get(current)

    path.reverse()

    if path and path[0] == start:
        return path
    return []


def dijkstra(graph, start, goal):
    tracemalloc.start()
    start_time = time.perf_counter()

    queue = [(0, start)]
    distances = {node: float("inf") for node in graph.nodes}
    distances[start] = 0
    previous = {node: None for node in graph.nodes}
    visited = set()

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_node in visited:
            continue

        visited.add(current_node)

        if current_node == goal:
            break

        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]["weight"]
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (new_distance, neighbor))

    end_time = time.perf_counter()
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    path = reconstruct_path(previous, start, goal)
    runtime_ms = (end_time - start_time) * 1000
    memory_kb = peak_mem / 1024

    if not path:
        return [], float("inf"), runtime_ms, memory_kb

    return path, round(distances[goal], 3), runtime_ms, memory_kb


def a_star(graph, start, goal):
    tracemalloc.start()
    start_time = time.perf_counter()

    open_set = [(0, start)]
    came_from = {node: None for node in graph.nodes}

    g_score = {node: float("inf") for node in graph.nodes}
    g_score[start] = 0

    f_score = {node: float("inf") for node in graph.nodes}

    goal_lat = graph.nodes[goal]["latitude"]
    goal_lon = graph.nodes[goal]["longitude"]
    start_lat = graph.nodes[start]["latitude"]
    start_lon = graph.nodes[start]["longitude"]

    f_score[start] = haversine(start_lat, start_lon, goal_lat, goal_lon)

    visited = set()

    while open_set:
        _, current = heapq.heappop(open_set)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            break

        for neighbor in graph.neighbors(current):
            tentative_g = g_score[current] + graph[current][neighbor]["weight"]

            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                neighbor_lat = graph.nodes[neighbor]["latitude"]
                neighbor_lon = graph.nodes[neighbor]["longitude"]

                heuristic = haversine(neighbor_lat, neighbor_lon, goal_lat, goal_lon)
                f_score[neighbor] = tentative_g + heuristic

                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    end_time = time.perf_counter()
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    path = reconstruct_path(came_from, start, goal)
    runtime_ms = (end_time - start_time) * 1000
    memory_kb = peak_mem / 1024

    if not path:
        return [], float("inf"), runtime_ms, memory_kb

    return path, round(g_score[goal], 3), runtime_ms, memory_kb


def nearest_hospital(graph, start_node):
    hospitals = [node for node, data in graph.nodes(data=True) if data.get("type") == "hospital"]

    nearest = None
    best_path = []
    best_distance = float("inf")

    for hospital in hospitals:
        path, distance, _, _ = dijkstra(graph, start_node, hospital)
        if path and distance < best_distance:
            nearest = hospital
            best_path = path
            best_distance = distance

    return nearest, best_path, best_distance