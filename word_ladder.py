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
