# Finding Word ladder solutions. A comparison of BFS and A* search.























































# Taking the smalest item 
import heapq
def letters_different(word, goal):
    """Heuristic: how many letters still differ from the goal"""
    return sum(1 for a, b in zip(word, goal)if a != b)


def astar(start, goal, words):
    """Return the shortest ladder using A* search, or None."""
    frontier = [(letters_different, (start, goal), 0, start)]   # (f, g, word), h (the idea) is the number of letters that differ, e.g. cold vs warm = 3.
    parents = {start: None}
    cost = {start: 0}
    explored = 0                                                  # g: steps taken so far 

    while frontier:
        f, g, word = heapq.heappop(frontier)                      # the word with the LOWEST f
        explored += 1
        if word == goal:
            return build_path(goal, parents), explored
        for nxt in neighbours( word, words):
            new_g = g + 1
            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parents [nxt] = word
                heapq.heappush(frontier, (new_g + letters_different(nxt, goal), new_g, nxt))  #  letters_different is the function that calculates that number h. So letters_different("cold", "warm") returns h, which here is 3.
    return None, explored





