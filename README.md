# Campus Navigation System

## Overview

This project implements a campus Navigation System using the A-star search algorithm. It finds the optimal path between two locations on a campus graph, considering both travel cost and straight-line distance (heuristic). The system allows users to either run a demo route or enter custom start and destination locations.

## Dependencies

- Python 3.x
- uses standard library modules: tkinter, heapq and math

## Execution Instructions

1. Open a terminal
2. Run the main program:

```bash
python main.py
```

4. Follow the prompts:
   - Choose demo mode to use default start and destination.
   - Choose custom mode to select your own locations from the campus graph.

## Sample Input/Output

### Input:

start = "Main Gate"
destination = "Auditorium"

### Output:

```
Using Default Route:
Start: Main Gate
Destination: Auditorium

Optimal Path:
Main Gate -> Admin Block -> Library -> Computer Lab -> Auditorium
Total Travel Cost: 16
Places Explored: 5
```
