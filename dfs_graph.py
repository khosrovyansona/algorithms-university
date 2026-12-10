def dfs(graph, start):
    visited = set()

    def visit(vertex):
        if vertex in visited:
            return
        visited.add(vertex)
        print(vertex, end=" ")
        for neighbor in graph[vertex]:
            visit(neighbor)

    visit(start)

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"],
    "C": ["A", "F"], "D": ["B"],
    "E": ["B", "F"], "F": ["C", "E"]
}
print("DFS traversal:")
dfs(graph, "A")
print()
