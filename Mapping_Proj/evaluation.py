import csv
from graph_builder import build_graph
from algorithms import dijkstra, a_star, nearest_hospital


def evaluate_algorithms():
    G, scenarios = build_graph()
    results = []

    for scenario in scenarios:
        start_node = scenario["start_name"]

        nearest_hosp, _, _ = nearest_hospital(G, start_node)

        d_path, d_dist, d_time, d_mem = dijkstra(G, start_node, nearest_hosp)
        a_path, a_dist, a_time, a_mem = a_star(G, start_node, nearest_hosp)

        results.append({
            "scenario": scenario["scenario"],
            "start_node": start_node,
            "nearest_hospital": nearest_hosp,
            "algorithm": "Dijkstra",
            "path": " -> ".join(d_path),
            "distance_km": d_dist,
            "runtime_ms": d_time,
            "memory_kb": d_mem
        })

        results.append({
            "scenario": scenario["scenario"],
            "start_node": start_node,
            "nearest_hospital": nearest_hosp,
            "algorithm": "A*",
            "path": " -> ".join(a_path),
            "distance_km": a_dist,
            "runtime_ms": a_time,
            "memory_kb": a_mem
        })

    return results


def save_results_to_csv(results, filename="output/evaluation_results.csv"):
    fieldnames = [
        "scenario",
        "start_node",
        "nearest_hospital",
        "algorithm",
        "path",
        "distance_km",
        "runtime_ms",
        "memory_kb"
    ]

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    results = evaluate_algorithms()

    for row in results:
        print(row)

    save_results_to_csv(results)
    print("\nEvaluation results saved to output/evaluation_results.csv")