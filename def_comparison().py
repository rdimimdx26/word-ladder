# %%
import string
import heapq
import time


# -----------------------------------
# 1. LOAD THE FOUR-LETTER WORDS
# -----------------------------------

def load_words(path):
    """Load valid four-letter words from the dictionary."""

    with open(path, "r", encoding="utf-8") as file:
        words = {
            line.strip().lower()
            for line in file
            if len(line.strip()) == 4
        }

    return words


# -----------------------------------
# 2. FIND NEIGHBOURING WORDS
# -----------------------------------

def neighbours(word, words):
    """Find words that differ by exactly one letter."""

    result = []

    for i in range(len(word)):
        for letter in string.ascii_lowercase:

            new_word = word[:i] + letter + word[i + 1:]

            if new_word in words and new_word != word:
                result.append(new_word)

    return result


# -----------------------------------
# 3. BUILD THE FINAL PATH
# -----------------------------------

def build_path(goal, parents):
    """Reconstruct the path from start to goal."""

    path = []
    word = goal

    while word is not None:
        path.append(word)
        word = parents[word]

    return path[::-1]


# -----------------------------------
# 4. CALCULATE HAMMING DISTANCE
# -----------------------------------

def letters_different(word, goal):
    """Count how many letters differ from the goal."""

    return sum(
        1 for a, b in zip(word, goal)
        if a != b
    )


# -----------------------------------
# 5. A* SEARCH
# -----------------------------------

def astar(start, goal, words):
    """Find the shortest word ladder using A*."""

    start = start.lower()
    goal = goal.lower()

    if start not in words or goal not in words:
        return None, 0

    if len(start) != len(goal):
        return None, 0

    if start == goal:
        return [start], 0

    frontier = [
        (letters_different(start, goal), 0, start)
    ]

    parents = {start: None}
    cost = {start: 0}
    explored = 0

    while frontier:

        f, g, word = heapq.heappop(frontier)

        # Ignore outdated entries in the priority queue
        if g != cost[word]:
            continue

        explored += 1

        if word == goal:
            return build_path(goal, parents), explored

        for nxt in neighbours(word, words):

            new_g = g + 1

            if nxt not in cost or new_g < cost[nxt]:

                cost[nxt] = new_g
                parents[nxt] = word

                h = letters_different(nxt, goal)

                heapq.heappush(
                    frontier,
                    (new_g + h, new_g, nxt)
                )

    return None, explored


# -----------------------------------
# 6. BIDIRECTIONAL BFS
# -----------------------------------

def bidirectional_bfs(start, goal, words):
    """Find the shortest word ladder using two searches."""

    start = start.lower()
    goal = goal.lower()

    if start not in words or goal not in words:
        return None, 0

    if len(start) != len(goal):
        return None, 0

    if start == goal:
        return [start], 0

    # Track paths from both directions
    parents_start = {start: None}
    parents_goal = {goal: None}

    frontier_start = [start]
    frontier_goal = [goal]

    explored = 0

    # Alternate between searches from start and goal
    expand_start = True

    while frontier_start and frontier_goal:

        if expand_start:

            next_frontier = []

            for word in frontier_start:

                explored += 1

                for nxt in neighbours(word, words):

                    if nxt not in parents_start:

                        parents_start[nxt] = word
                        next_frontier.append(nxt)

                        # Check whether the searches have met
                        if nxt in parents_goal:

                            first_half = build_path(
                                nxt, parents_start
                            )

                            second_half = []
                            current = parents_goal[nxt]

                            while current is not None:
                                second_half.append(current)
                                current = parents_goal[current]

                            return first_half + second_half, explored

            frontier_start = next_frontier

        else:

            next_frontier = []

            for word in frontier_goal:

                explored += 1

                for nxt in neighbours(word, words):

                    if nxt not in parents_goal:

                        parents_goal[nxt] = word
                        next_frontier.append(nxt)

                        # Check whether the searches have met
                        if nxt in parents_start:

                            first_half = build_path(
                                nxt, parents_start
                            )

                            second_half = []
                            current = parents_goal[nxt]

                            while current is not None:
                                second_half.append(current)
                                current = parents_goal[current]

                            return first_half + second_half, explored

            frontier_goal = next_frontier

        expand_start = not expand_start

    return None, explored


# -----------------------------------
# 7. COMPARE BOTH ALGORITHMS
# -----------------------------------

def compare_searches(start, goal, words):

    # Run A* Search
    start_time = time.perf_counter()

    astar_path, astar_explored = astar(
        start, goal, words
    )

    astar_time = time.perf_counter() - start_time

    # Run Bidirectional BFS
    start_time = time.perf_counter()

    bfs_path, bfs_explored = bidirectional_bfs(
        start, goal, words
    )

    bfs_time = time.perf_counter() - start_time

    # Display A* results
    print("\n========== A* SEARCH ==========")

    print("Starting word:", start)
    print("Target word:", goal)
    print("Path:", " -> ".join(astar_path) if astar_path else "No path found")
    print("Path length:", len(astar_path) - 1 if astar_path else "N/A")
    print("Nodes explored:", astar_explored)
    print("Execution time:", round(astar_time, 6), "seconds")

    # Display Bidirectional BFS results
    print("\n====== BIDIRECTIONAL BFS ======")

    print("Starting word:", start)
    print("Target word:", goal)
    print("Path:", " -> ".join(bfs_path) if bfs_path else "No path found")
    print("Path length:", len(bfs_path) - 1 if bfs_path else "N/A")
    print("Nodes explored:", bfs_explored)
    print("Execution time:", round(bfs_time, 6), "seconds")

    # Compare the results
    print("\n========== COMPARISON ==========")

    if astar_path and bfs_path:

        if len(astar_path) == len(bfs_path):
            print("Both algorithms found shortest paths.")

        if astar_explored < bfs_explored:
            print("A* explored fewer nodes.")

        elif bfs_explored < astar_explored:
            print("Bidirectional BFS explored fewer nodes.")

        else:
            print("Both explored the same number of nodes.")

        if astar_time < bfs_time:
            print("A* was faster.")

        elif bfs_time < astar_time:
            print("Bidirectional BFS was faster.")

        else:
            print("Both took the same amount of time.")

    else:
        print("One or both algorithms could not find a path.")


# -----------------------------------
# 8. MAIN PROGRAM
# -----------------------------------

if __name__ == "__main__":

    words = load_words("words4.txt")

    print("Word Ladder Dictionary Loaded!")
    print("Number of four-letter words:", len(words))

    start = "cold"
    goal = "warm"

    compare_searches(start, goal, words)

# %%
