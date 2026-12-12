# word-ladder
(CST1440 Assessment 2, Part B)
Finding World Ladder Solutions: A Comparison of BFS and A* Search
CST1440 Assessment 2, Part B(group project) - Middlesex University


The problem

A common newspaper puzzle asks readers to change one four-letter word into another:
 # Only one letter can be changed each turn
 # Afetr every turn, the word must be a valid four-letter word.
  For example: COLD → WARM:

  COLD → CORD → WORD → WARD → WARM

  This project answers the question: how can solutions to these puzzles be found?

  Our approach 

  We treat the puzzle as a graph search problem:
  # Each valid word in words4.txt is a node( a state).
  # Two words are connected if they differ by exactly one letter.
  # A solution ( a "ladder") is a path from the start word to the goal word.

  We solve it with two search algorithms and compare them.

 Breadth- First Search (BFS)

  - Explores words level by level, using a queue ( collections.deque).
  - Always finds the shortest ladder.
  - Can explore a very large number of words on long ladders.

A* Search

- Explores the most promissing word first, using a priority queue (heapq).
- Each word is scored with f = g + h:
       g = steps taken so far
       h = number of letters that still differ from the goal (the heuristic).
- The heuristic never overestimates the steps left (each step changes only one letter), so A* also finds the shortest ladder, while exploring far fewer words.

Results:

Puzzle            Ladder lenght       Words explored (BFS)    Words explored (A*)
cold → warm        4 steps                437                 7 
card → lard         1 step                 4                  2

Both algorithms find a ladder of the same (shortest) lenght, but A* explores far fewer words, and the gap grows as ladders get longer.

Project files

File                    Purpose
word_ladder.py          Main program: loads the dictionary, runs BFS and A*, compares them
words4.txt              Dictionary of valid four-letter words
Ladder_graphic.py       Draws a ladder as coloured letter tiles (matplotlib)
ladder_ggplot.py        Bar chart comparing words explored by BFS and A* (plotnine)
ladder_network.py       Network graph of the search space, BFS vs A* side by side(networkx)   
README.md               This file


How to run

1. Clone the repository:
git clone https://github.com/rdimimdx26/word-ladder.git
cd word-ladder

2. Run the solver (standard Python only, no extra packages needed):
python word_ladder.py

3. Enter a start word and a goal word when asked. Example output:
Start word: cold

Goal word: warm
BFS: 4 steps, explored 437 words
A*: 4 steps, explored 7 words
cold → cord → word → ward → warm
Steps: 4

Graphic (optional)
The graphics need a few extra packages:

pip install matplotlib networkx pandas plotline

Then run any of:
python ladder_graphic.py
python ladder_ggplot.py
python ladder_network.py

Each one saves a .png image in the project folder.

Input checks
The program checks that:
- both words have exactly four letters
- both words are in the dictionary
- a ladder actually exists (otherwise it prints a message instead of crashing)

Team:

Name                                     Contribution

Rumyana Dimitrova                      astar with the "letters different" heuristic, plus counting explored words, Tests for every function, plus the README
Blessing Sesay                         main: user input, checking the words are valid, printing the ladder
Rashfikul Islam Rabby                  load_words and neighbours, the foundation everyone else uses
Muhammad H Khan                        Bar chart comparing words explored by BFS and A* (plotnine) 
Lerin D Ogunleye                       Comparison between BFS and A* heuristic search 
Aryan Illathuveliyil Suseel            bfs and rebuilding the path (the main solver)