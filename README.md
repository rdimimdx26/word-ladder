# Word-Ladder
# Finding Word Ladder Solutions: A Comparison of BFS and A* Search
CST1440 Assessment 2, Part B (group project) - Middlesex University


### About the puzzle


A common newspaper puzzle asks readers to change one four-letter word into another:

 -  Only one letter can be changed each turn
 -  After every turn, the word must be a valid four-letter word. 
 


For example, COLD can be changed into WARM in 4 steps:

**COLD → CORD → WORD → WARD → WARM**


   <br>

This project answers the question: how can solutions to these puzzles be found?



### Our approach 

   <br>

  We treat the puzzle as a **graph search problem**:

  - Each valid word in words4.txt is node(a state).
  - Two words are connected if they differ by exactly one letter.
  - A solution (a "ladder") is a path from the start word to the goal word.

  | Part | In the Word Ladder |
|---|---|
| **State** | a four-letter word from `words4.txt` |
| **Initial state** | the start word |
| **Action** | change one letter to make another valid word |
| **Goal test** | the current word equals the goal word |
| **Path cost** | 1 per letter change |


  We solve it with two search algorithms and compare them.

  ### Why did we choose Breadth First and A* heauristic search.

  We are looking at the word ladder problem, as a search problem,
  where every valid 4 letter word is a node and if they differ by one letter they are connected.
  The solution is a path through a graph and the question is which algorithm fits best?
  Eventhough there are five separate algorithms and they follow the same basic loop,
  each one chooses the next word differently and we are looking for the shortest path to our solution.
  Therefore we have collectively share the same opinion that the BFS is the best choice for our task.
  The reasons: BFS explores the graph level by level and step by step, where each step costs 1, so authomatically 
  finds the shortest ladder. BFS does not require any extra information regarding the problem, it uses only the dictionary.
  The state space is small - only 1855 word,so BFS runs instantly.

  It is simple, there is no heauristic to design or justify so there is less that could go wrong.
  Compared with A* heuristc search, BFS is also more suitable for a small dictionaries, while A* could be a better choice for much larger dictionaries. A* search backdraw is that explores fewer words and ignores words with a high f causing them to sit in the queue, and in most cases reaches the goal, before it ever reaches them, something like a shorcut. It is fast, optimal and uses a priority queue of container with words that are waiting to be explored. It takes a word out, and if its the goal, rebulds the path and stops. A* it never overestimates the real cost to reach the goal. Respectively Depth First search and Greedy Best-First are less suitable, as they don't guarantee the shortest solution. And Uniform Cost search expands whichever node has the lowest cost and it can be useful, when edges cost different amounts, but in the word ladder problem, every move cost exactly the same. In this task we are utilising BFS as our primary search and we are making a comparasion with A* heuristic search to find a solution to the word puzzle. 

  ### heapq and deque v/s Phyton objects:
  
  To answer this question we need to ask ourselves which word comes next?
  BFS takes words in the order they went in (FIFO), so we are using a deque.
  Removing words from the front with Phyton list.pop() or from the end list.pop(0), would make the process much slower,
  as BFS principle is First in First out, so it removes from the front, which cause shifting and moving every remaining item along, causing the queue to grow.That is much slower process. A deque takes a word off the front and end without causing other items to move and its designed to add and remove at both ends without moving anything in between.
  So taking a word off the front cost exactly the same, whether 437 words as in the word ladder or thousands.
  If we were using list.pop() we would be taking the newest word, rather than the oldest, that would turn BFS serch into Debth First Search. It would still find a ladder, but no longer the shortest one.
  Heapq repeatedly taking the smallest item and A* needs one thing on every single step: the word with the lowest f score.  

 

### "Breadth-First" Search (BFS)

<br>
  - Explores words level by level, using a queue (`collections.deque`).
  - Always finds the shortest ladder.
  - Can explore a very large number of words on long ladders.


  ### A* Heuristic Search

<br>

- Explores the most promising word first, using a priority queue (heapq).
- Each word is scored with f = g + h:
       g = steps taken so far
       h = number of letters that still differ from the goal (the heuristic).
- The heuristic never overestimates the steps left (each step changes only one letter), so A* also finds the shortest ladder, while exploring far fewer words.



| | Breadth-First Search (BFS) | A* heuristic search |
|---|---|---|
| **How it searches** | Level by level, in every direction | Most promising word first |
| **Data structure** | Queue (`collections.deque`) | Priority queue (`heapq`) |
| **How words are chosen** | First in, first out | Lowest score **f = g + h** |
| **g** | – | Steps taken so far |
| **h (heuristic)** | – | Letters still different from the goal |
| **Finds the shortest ladder?** | ✅ Yes | ✅ Yes (the heuristic never overestimates) |
| **Words explored** | Many, especially on long ladders | Far fewer, guided towards the goal |

---

### Results:

| Puzzle | Ladder length | Words explored (BFS) | Words explored (A*) |
|---|---|---|---|
| cold → warm | 4 steps | 437 | 7 |
| card → lard | 1 step | 4 | 2 |

Both algorithms find a ladder of the same (shortest) length, but A* explores far fewer words, and the gap grows as ladders get longer.


### Project files

| File | Purpose |
|---|---|
| `word_ladder.py` | Main program: loads the dictionary, runs BFS and A*, compares them |
| `words4.txt` | Dictionary of valid four-letter words |
| `ladder_graphic.py` | Draws a ladder as coloured letter tiles (matplotlib) |
| `ladder_ggplot.py` | Bar chart comparing words explored by BFS and A* (plotnine) |
| `ladder_network.py` | Network graph of the search space, BFS vs A* side by side (networkx) |
| `README.md` | This file |



### How to run: 

1. **Clone the repository:**
```bash
git clone https://github.com/rdimimdx26/word-ladder.git
cd word-ladder
```
2. Run the solver (standard Python only, no extra packages needed):
```bash
python word_ladder.py
```
3. Enter a start word and a goal word when asked. 

**Example output:**

```
Start word: cold
Goal word: warm
BFS: 4 steps, explored 437 words
A*: 4 steps, explored 7 words
cold → cord → word → ward → warm
Steps: 4
```
<br>

## Input

When you run `python word_ladder.py`, the program asks for two words:

```
Start word: cold
Goal word: warm
```

Each word must:
- have exactly **four letters**
- be in the dictionary (`words4.txt`)

Upper or lower case doesn't matter. If a word isn't valid, the program shows a message and asks again.

## Output

```
BFS: 4 steps, explored 437 words
A*: 4 steps, explored 7 words
cold → cord → word → ward → warm
Steps: 4
```

| Line | Meaning |
|---|---|
| `BFS: 4 steps` | the shortest ladder found by Breadth-First Search has 4 letter changes |
| `explored 437 words` | how many words BFS checked before reaching the goal |
| `A*: 4 steps` | A* found a ladder of the same length |
| `explored 7 words` | how many words A* checked, guided by the "letters different" heuristic |
| `cold → cord → ...` | the ladder itself: each word changes one letter from the one before |
| `Steps: 4` | the total number of changes in the ladder |

If no ladder exists between the two words, the program prints a message instead.


## How to interpret the results

- **Both algorithms find the shortest ladder.** BFS checks words level by level, and A* uses an admissible heuristic, so both are optimal.
- **"Words explored" shows efficiency.** A lower number means less work. In the example, A* checked **7 words** compared with **437 for BFS**, because the heuristic guides it towards the goal.
- **The gap grows on longer ladders.** BFS explores in every direction, while A* stays focused on the goal.
- **Same length, different path:** BFS and A* may show **different ladders** of the same length. Both are correct.

# Input checks

The program checks that:

- both words have exactly four letters
- both words are in the dictionary
- a ladder actually exists (otherwise it prints a message instead of crashing)

### Graphic (optional)

The graphics need a few extra packages:
```bash
pip install matplotlib networkx pandas plotnine
```
Then run any of:

| Script | What it draws |
|---|---|
| `ladder_graphic.py` | The ladder as coloured letter tiles (matplotlib) |
| `ladder_ggplot.py` | Bar chart of words explored by BFS and A* (plotnine) |
| `ladder_network.py` | Network graph of the search space (networkx) |
```bash
```
Each one saves a `.png` image in the project folder.

<br>

## Limitations and future work

- The dictionary only contains **four-letter words**; other lengths would need a different word list.
- BFS can become slow on long ladders because it explores so many words.
- The heuristic only counts different letters; a smarter heuristic could guide A* even better.
- A simple graphical interface (for example, with Streamlit) could make the solver easier to use.

---

# Team:

| Name | Contribution |
|---|---|
| Rumyana Dimitrova | A* with the "letters different" heuristic, plus counting explored words; tests for every function; the README |
| Blessing Sesay | Main: user input, checking the words are valid, printing the ladder |
| Rashfikul Islam Rabby | `load_words` and `neighbours`, the foundation everyone else uses |
| Muhammad H Khan | Bar chart comparing words explored by BFS and A* (plotnine) |
| Lerin D Ogunleye | Comparison between BFS and A* heuristic search |
| Aryan Illathuveliyil Suseel | BFS and rebuilding the path (the main solver) |