from collections import deque
import heapq


def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        vertex = queue.popleft()
        print("BFS відвідано:", vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print("DFS відвідано:", start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def dijkstra(graph, start, end):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    previous = {}
    queue = [(0, start)]

    while queue:
        current_distance, current_vertex = heapq.heappop(queue)

        if current_distance > distances[current_vertex]:
            continue

        if current_vertex == end:
            break

        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(queue, (distance, neighbor))

    if distances[end] == float('inf'):
        return None, float('inf')

    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return path, distances[end]


graph = [
    [1, 2],
    [3, 4],
    [5],
    [],
    [5],
    []
]

start = 0

print("Для обходу графу ушир:")
bfs(graph, start)

print("\nДля пошуку углиб:")
dfs(graph, start)


weighted_graph = {
    0: [(1, 4), (2, 2)],
    1: [(3, 5), (4, 3)],
    2: [(5, 6)],
    3: [],
    4: [(5, 2)],
    5: []
}

path, distance = dijkstra(weighted_graph, 0, 5)

print("\nАлгоритм Дейкстри:")
print("Найкоротший шлях:", path)
print("Загальна довжина маршруту:", distance)
