# Finding Word ladder solutions. A comparison of BFS and A* search.
# %%
import string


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

# %%
