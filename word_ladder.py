# Finding Word ladder solutions. A comparison of BFS and A* search.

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