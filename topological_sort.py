from collections import deque

def topological_sort(graph):
    indegree = {vertex: 0 for vertex in graph}
    for vertex in graph:
        for neighbor in graph[vertex]:
            indegree[neighbor] += 1

    queue = deque()
    for vertex in indegree:
        if indegree[vertex] == 0:
            queue.append(vertex)

    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph[vertex]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(graph):
        return None
    return order

graph = {
    "A": ["C"], "B": ["C", "D"], "C": ["E"],
    "D": ["F"], "E": ["F"], "F": []
}
result = topological_sort(graph)
if result is None:
    print("The graph has a cycle.")
else:
    print("Topological order:", result)
