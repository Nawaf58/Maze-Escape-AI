# Maze Escape: AI Search & Stealth Simulation

An AI-powered 2D grid stealth game built with Pygame. The player navigates a heavily guarded maze while avoiding detection from static surveillance cameras and an active guard NPC. The project visually demonstrates and benchmarks pathfinding algorithms—**A\***, **Breadth-First Search (BFS)**, and **Depth-First Search (DFS)**—in real time under dynamic stealth constraints.

---

## Features

* **Multi-Algorithm Pathfinding & Visual Comparison:**
  * **$A^*$ Search (Orange):** Powers optimal, shortest-path pursuit for the guard agent using Manhattan distance heuristics.
  * **BFS (Blue):** Computes and renders level-order exploration paths.
  * **DFS (Purple):** Renders uninformed depth-first exploration paths for visual contrast.
* **Surveillance Camera System:** 2-tile line-of-sight awareness with ray-casted obstacle occlusion.
* **Dynamic Pursuit:** When spotted by cameras, the guard recalculates pursuit trajectories to the player's last known position.
* **Difficulty Scaling & Fog of War:**
  * **Easy:** Guard speed = 0.3 tiles/frame.
  * **Normal:** Guard speed = 0.5 tiles/frame.
  * **Hard:** Guard speed = 0.7 tiles/frame with a 5-second countdown leading into a circular field-of-view Fog of War (partial observability).
* **Escalating Pressure:** Guard speed progressively increases every 3 seconds during active play.

---

## Pathfinding Comparison

| Algorithm | Color Code | Characteristics & Behavior |
| :--- | :--- | :--- |
| **A\*** | Orange | Heuristic-informed shortest path; used directly for guard pursuit. |
| **BFS** | Blue | Uninformed level-order search; finds shortest hops with broad exploration. |
| **DFS** | Purple | Deep branch-first exploration; demonstrates longer, non-optimal paths. |

---

## Controls & Gameplay

| Key | Action |
| :--- | :--- |
| **Arrow Keys** | Move player (Up, Down, Left, Right) |
| **Enter** | Start game / Restart from Game Over or Win screen |
| **1 / 2 / 3** | Select Difficulty (Easy / Normal / Hard) |
| **Esc** | Quit application |

---

## Project Structure

```text
├── main.py              # Pygame game loop, camera logic, and search algorithms
├── report.pdf           # Detailed project report and experimental analysis
└── README.md
```

---

## Getting Started

### Prerequisites

* Python 3.8+
* Pygame

```bash
pip install pygame
```

### Running the Game

Run the main game script:

```bash
python main.py
```

---

## Authors

* **Nawaf Albeshr**
* **Faisal Aljammaz**
* **Tamim Alossimi**
