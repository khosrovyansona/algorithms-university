def bellman_ford(vertices, edges, start):
    distances = {vertex: float("inf") for vertex in vertices}
    distances[start] = 0

    for _ in range(len(vertices) - 1):
        changed = False
        for source, destination, weight in edges:
            if distances[source] != float("inf"):
                new_distance = distances[source] + weight
                if new_distance < distances[destination]:
                    distances[destination] = new_distance
                    changed = True
        if not changed:
            break

    # A further improvement means there is a negative cycle.
    for source, destination, weight in edges:
        if (distances[source] != float("inf")
                and distances[source] + weight < distances[destination]):
            return None
    return distances

vertices = ["A", "B", "C", "D"]
edges = [
    ("A", "B", 4), ("A", "C", 5),
    ("B", "C", -2), ("C", "D", 3), ("B", "D", 4)
]
result = bellman_ford(vertices, edges, "A")
if result is None:
    print("The graph contains a negative-weight cycle.")
else:
    print("Shortest distances from A:", result)
