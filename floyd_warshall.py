def floyd_warshall(graph):
    distances = [row[:] for row in graph]
    size = len(distances)

    for k in range(size):
        for i in range(size):
            for j in range(size):
                if distances[i][k] != float("inf") and distances[k][j] != float("inf"):
                    new_distance = distances[i][k] + distances[k][j]
                    if new_distance < distances[i][j]:
                        distances[i][j] = new_distance
    return distances

# Infinity means there is no direct edge.
graph = [
    [0, 5, float("inf"), 10],
    [float("inf"), 0, 3, float("inf")],
    [float("inf"), float("inf"), 0, 1],
    [float("inf"), float("inf"), float("inf"), 0]
]
print("Shortest distance matrix:")
for row in floyd_warshall(graph):
    print(row)
