from collections import deque

# 0 = طريق مفتوح، 1 = حائط
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
end = (4, 4)


def get_neighbors(position):
    row, col = position
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(maze)
                and 0 <= new_col < len(maze[0])
                and maze[new_row][new_col] == 0):
            neighbors.append((new_row, new_col))

    return neighbors


def build_path(parent, end):
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


def bfs():
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == end:
            return build_path(parent, end)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return []


def dfs():
    stack = [start]
    visited = {start}
    parent = {start: None}

    while stack:
        current = stack.pop()

        if current == end:
            return build_path(parent, end)

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return []


def display_maze(path):
    path = set(path)

    for r in range(len(maze)):
        for c in range(len(maze[0])):
            if (r, c) == start:
                print("S", end=" ")
            elif (r, c) == end:
                print("E", end=" ")
            elif (r, c) in path:
                print("*", end=" ")
            elif maze[r][c] == 1:
                print("#", end=" ")
            else:
                print(".", end=" ")
        print()


def main():
    print("Maze Solver Project")
    print("1. Breadth First Search (BFS)")
    print("2. Depth First Search (DFS)")

    choice = input("Choose algorithm (1 or 2): ")

    if choice == "1":
        path = bfs()
        algorithm = "BFS"
    elif choice == "2":
        path = dfs()
        algorithm = "DFS"
    else:
        print("Invalid choice!")
        return

    print(f"\nAlgorithm: {algorithm}")

    if path:
        print("Path found:")
        print(path)
        display_maze(path)
    else:
        print("No path found.")


if __name__ == "__main__":
    main()
###############################
from dataclasses import dataclass

@dataclass
class Lecture:
    name: str
    start: int
    finish: int


def activity_selection(lectures):
    ordered = sorted(
        lectures,
        key=lambda lecture: (lecture.finish, lecture.start)
    )

    selected = []
    rejected = []
    last_finish = float("-inf")

    for lecture in ordered:
        if lecture.start >= last_finish:
            selected.append(lecture)
            last_finish = lecture.finish
        else:
            rejected.append(lecture)

    return ordered, selected, rejected
