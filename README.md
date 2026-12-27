# Municipality Route Finder: Graph Pathfinding Project

## Project overview
This Python console application models a simplified area of **Gamay, Northern Samar** as an undirected graph. A user selects a starting location, a destination, and either Breadth-First Search (BFS) or Depth-First Search (DFS). The program displays a route when one exists.

> **Important map note:** The location names and connections in `project.py` are an illustrative starter model, not a verified official road map of Gamay. Before final submission, the team should confirm the selected area, replace or revise the sample nodes and edges using its chosen map, and document the assumptions.

## Requirements
- Python 3
- Visual Studio Code (or another Python editor)
- No external Python packages are required.

## How to run
1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open `project.py`.
4. Run the file using the Run button or the terminal:
   ```bash
   python project.py
   ```
5. Enter a starting point and destination exactly as shown in the available locations list.
6. Choose `1` for BFS or `2` for DFS.

## Graph representation
The graph is stored as a Python dictionary named `GRAPH`.
- Each dictionary key is a location (node).
- Each list contains the locations directly connected to that node (edges).
- The graph is undirected, so each connection is listed from both endpoints.

The starter model contains 15 nodes. `Demo Area Park` and `Demo Area Chapel` form a separate small component. They are included so the team can demonstrate a search where no route exists between the main group and the separate component. Replace these demonstration-only labels with suitable locations or clearly explain the simplified-model assumption in the final documentation.

## Algorithms
### Breadth-First Search (BFS)
BFS uses a queue. It explores locations level by level and returns a route with the fewest edges in an unweighted graph.

### Depth-First Search (DFS)
DFS uses a stack. It follows one path deeper before trying another path. It can find a valid route, but it does not guarantee the route with the fewest edges.

Both algorithms are implemented by the team in this source file; no pathfinding library is used.

## Suggested tests
1. **BFS success:** Municipal Hall to Public Market, using BFS.
2. **DFS success:** Municipal Hall to Fire Station, using DFS.
3. **No route:** Municipal Hall to Demo Area Park, using either algorithm.
4. **Same start and destination:** Municipal Hall to Municipal Hall; the route should contain that one location.
5. **Unknown location:** Enter a name not listed; the program should ask for a valid location.
6. **Invalid algorithm:** Enter a choice other than `1` or `2`; the program should show an error and ask again.

## Sample output
```text
Starting point: Municipal Hall
Destination: Public Market
Enter your choice (1 or 2): 1

RESULT USING BFS
Route found:
Municipal Hall -> Public Market
Number of road connections: 1
```

## Team contributions
Fill in the actual names and work completed by each member. Each member should make meaningful commits to the shared GitHub repository and understand the complete program.

| Team member | Contribution |
|---|---|
| Member 1: [Name] | Confirmed the municipality/area map and prepared the graph nodes and edges. |
| Member 2: [Name] | Implemented and tested the BFS algorithm. |
| Member 3: [Name] | Implemented and tested the DFS algorithm. |
| Member 4: [Name] | Developed the console interaction, validation, integration, and README. |

## Submission checklist
- [ ] Complete Python source code
- [ ] Final municipality graph data
- [ ] README with municipality, instructions, graph, algorithms, and sample output
- [ ] Actual team contribution record
- [ ] GitHub repository link submitted through the course's required method
- [ ] Demonstration of a successful BFS route
- [ ] Demonstration of a successful DFS route
- [ ] Demonstration or explanation of a no-route test
