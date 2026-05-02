def bfs(graph, start, end):
    visited = []
    queue = [[start]]

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node == end:
            return path

        if node not in visited:
            visited.append(node)

            for neighbour in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

    return []


def dfs(graph, node, depth, visited):
    if depth < 0 or node in visited:
        return

    print(node, end=" ")
    visited.append(node)

    for neighbour in graph.get(node, []):
        dfs(graph, neighbour, depth - 1, visited)
