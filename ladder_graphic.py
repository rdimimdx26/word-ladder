# 
# %%
import string
import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


# Load dictionary
def load_words(path):
    with open(path, "r", encoding="utf-8") as file:
        return {line.strip().lower() for line in file
                if len(line.strip()) == 4}


# Find neighbouring words
def neighbours(word, words):
    result = []
    for i in range(4):
        for letter in string.ascii_lowercase:
            new = word[:i] + letter + word[i+1:]
            if new in words and new != word:
                result.append(new)
    return result


# BFS
def find_word_ladder(start, target, words):
    if start not in words or target not in words:
        return None
    if start == target:
        return [start]

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        for nxt in neighbours(path[-1], words):
            if nxt == target:
                return path + [nxt]
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])
    return None


# A* Search
def letters_different(word, goal):
    return sum(a != b for a, b in zip(word, goal))


def build_path(goal, parents):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parents[goal]
    return path[::-1]


def astar(start, goal, words):
    frontier = [(letters_different(start, goal), 0, start)]
    parents = {start: None}
    cost = {start: 0}
    explored = 0

    while frontier:
        f, g, word = heapq.heappop(frontier)
        explored += 1

        if word == goal:
            return build_path(goal, parents), explored

        for nxt in neighbours(word, words):
            new_g = g + 1
            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parents[nxt] = word
                heapq.heappush(frontier, (
                    new_g + letters_different(nxt, goal),
                    new_g, nxt
                ))

    return None, explored


#
#graph
# 
import matplotlib.pyplot as plt

def display_graph(words, start, goal, path):

    positions = {}
    edges = []
    positions[path[0]] = (0, 0)

    # Position solution words vertically
    for i in range(1, len(path)):
        positions[path[i]] = (0, -i * 2)
        edges.append((path[i-1], path[i]))

    # Add alternative branches
    for i, word in enumerate(path[:-1]):
        alternatives = [w for w in neighbours(word, words)
                        if w not in positions][:2]

        for j, new in enumerate(alternatives):
            x = -1.5 if j == 0 else 1.5
            positions[new] = (x, -i * 2 - 1)
            edges.append((word, new))

    # Draw arrows
    for a, b in edges:
        x1, y1 = positions[a]
        x2, y2 = positions[b]

        plt.annotate("", xy=(x2, y2), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="->",
                                     color="gray"))

    # Draw circular nodes
    for word, (x, y) in positions.items():
        colour = ("orange" if word == start else
                  "lightgreen" if word == goal else
                  "skyblue" if word in path else "lightgray")

        plt.scatter(x, y, s=1300, color=colour,
                    edgecolors="gray", zorder=2)
        plt.text(x, y, word.upper(), ha="center",
                 va="center", zorder=3)

    plt.title("Word Ladder Search Tree")
    plt.axis("off")
    plt.show()


# Compare



# Main program
def main():
    words = load_words("words4.txt")

    start = input("Enter start word: ").strip().lower()
    goal = input("Enter goal word: ").strip().lower()

    for w in (start, goal):
        if len(w) != 4:
            print(f"'{w}' must have exactly 4 letters.")
            return
        if w not in words:
            print(f"'{w} is not in the dictionary.")
            return

start = input("Start word: ").strip().lower()
compare(start, goal, words)

ladder, explored = bfs(start, goal, words)
if ladder is None:
    print(f"No ladder exists from '{start} to '{goal}.")
else:
    print(" -> ".join(ladder))
    print(f"Steps: {len(ladder) - 1}")

if __name__ == "__main__":
    main()