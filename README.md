🚚 Autonomous Delivery Agent – Pathfinding Project

This project implements an autonomous delivery agent that navigates a 2D grid city to deliver packages.
The agent can handle obstacles, terrain costs, and find efficient routes using different search algorithms:

BFS (Breadth-First Search – Uninformed Search)

UCS (Uniform Cost Search – Dijkstra’s Algorithm)

A* (Informed Search with Manhattan heuristic)

⚙ Requirements

Python 3.8+

Install dependencies:

pip install numpy


(Optional if you want to add GUI/animations later):

pip install pygame matplotlib

🗺 Map Format

Maps are simple text files (.txt) where:

0 → Free cell (cost = 0)

1 → Static obstacle (cannot pass)

>1 → Terrain cost (e.g., 2 = costs 2 fuel/time units to enter)

Example (map1.txt):

0 0 0 1 0
1 1 0 1 0
0 0 0 0 0
0 1 1 1 0
0 0 0 0 0

▶ Running the Project

Open terminal in VS Code and run:

python delivery_agent.py


It will:

Load the map (map1.txt)

Run BFS, UCS, and A* search

Print:

Path found

Path cost

Nodes expanded

Final grid with path (*)

📊 Example Output
Running BFS...
Path: [(0,0), (0,1), ..., (4,4)]
Path Cost: 9
Nodes Expanded: 22

Final Path on Grid:
* * 0 1 0
1 1 * 1 0
0 0 * * *
0 1 1 1 *
0 0 0 0 *

🔮 Future Work

Add dynamic replanning (moving obstacles appear/disappear).

Add local search (Hill Climbing / Simulated Annealing).

Add visualization with Pygame.

Compare performance (path cost, nodes expanded, execution time) across maps.

👨‍💻 Author

Course: CSA2001 – Fundamentals of AI & ML

Project: Autonomous Delivery Agent (2D Grid Navigation)

Language: Python 3



