# Finding Word ladder solutions. A comparison of BFS and A* search.
# %%
import string
import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


# Load and preprocess the dictionary
def load_words(path):
    """Read the dictionary file and return a set of 4-letter words."""
    with open(path, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if len(line.strip()) == 4
        }


# Generate valid neighbouring words
def neighbours(word, words):
    """Return every valid word that differs by exactly one letter."""
    result = []

    for i in range(len(word)):
        for letter in string.ascii_lowercase:
            new_word = word[:i] + letter + word[i + 1:]

            if new_word in words and new_word != word:
                result.append(new_word)

    return result


#bfs
from collections import deque

def find_word_ladder(start, target, words):
    """Find the shortest word ladder from start to target using BFS."""
    start = start.lower()
    target = target.lower()

    if start not in words or target not in words or len(start) != len(target):
        return None
    if start == target:
        return [start]
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current_word = path[-1]

        for next_word in neighbours(current_word, words):
            if next_word == target:
                return path + [next_word]

            if next_word not in visited:
                visited.add(next_word)
                queue.append(path + [next_word])

    return None

# A* heuristic search.
def build_path(goal, parents):
    """Follow the parents back from the goal, then reverse."""
    path = []
    word = goal
    while word is not None:
        path.append(word)
        word = parents[word]
    return path[::-1]

# Frontier holds (f, g, word): f = g + h, h = letters different from goal
import heapq
def letters_different(word, goal):
    """Heuristic: how many letters still differ from the goal"""
    return sum(1 for a, b in zip(word, goal)if a != b)


def astar(start, goal, words):
    """Return the shortest ladder using A* search, or None."""
    frontier = [(letters_different(start, goal), 0, start)]   # (f, g, word), h (the idea) is the number of letters that differ, e.g. cold vs warm = 4.
    parents = {start: None}
    cost = {start: 0}
    explored = 0                                                  # g: steps taken so far 

    while frontier:
        f, g, word = heapq.heappop(frontier)                      # the word with the LOWEST f
        explored += 1
        if word == goal:
            return build_path(goal, parents), explored
        for nxt in neighbours(word, words):
            new_g = g + 1
            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parents[nxt] = word
                heapq.heappush(frontier, (new_g + letters_different(nxt, goal), new_g, nxt))  #  letters_different is the function that calculates that number h. So letters_different("cold", "warm") returns h, which here is 3.
    return None, explored










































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