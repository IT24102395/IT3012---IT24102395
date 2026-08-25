# agent.py
from collections import deque
import heapq
import random

class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        # If standing directly on food, or just wander / move towards coordinates
        pos = percept['agent_pos']
        # Simple heuristic or fallback random sweep
        return random.choice(self.actions_pool)

class SearchAgent:
    """An agent that uses classical search algorithms (BFS, DFS, UCS) to find paths to food."""

    def __init__(self, search_type='BFS'):
        self.active_algo = search_type  # Lab 03 - Step 1.3
        self.plan = []                  # Lab 03 - Step 1.3

    def get_successors(self, state, grid_size, walls):
        """Returns a list of valid (next_state, action, cost) tuples from the current state."""
        x, y = state
        width, height = grid_size
        successors = []
        
        # Define possible movements and their corresponding action names
        moves = [
            ('Up', (x, y + 1)),
            ('Down', (x, y - 1)),
            ('Left', (x - 1, y)),
            ('Right', (x + 1, y))
        ]

        for action, (nx, ny) in moves:
            # Check grid boundaries
            if 0 <= nx < width and 0 <= ny < height:
                # Check if the target cell is not a wall
                if (nx, ny) not in walls:
                    # Cost is 1 per step
                    successors.append(((nx, ny), action, 1))

        return successors

    def bfs_search(self, start, goal_positions, grid_size, walls):
        """Breadth-First Search using a FIFO queue (deque)."""
        # Frontier stores tuples of: (current_state, path_of_actions)
        frontier = deque([(start, [])])
        reached = {start}

        while frontier:
            current_state, actions = frontier.popleft()

            if current_state in goal_positions:
                return actions

            for next_state, action, cost in self.get_successors(current_state, grid_size, walls):
                if next_state not in reached:
                    reached.add(next_state)
                    frontier.append((next_state, actions + [action]))

        return []

    def dfs_search(self, start, goal_positions, grid_size, walls):
        """Depth-First Search using a LIFO stack (Python list)."""
        # Frontier stores tuples of: (current_state, path_of_actions)
        frontier = [(start, [])]
        reached = {start}

        while frontier:
            current_state, actions = frontier.pop()

            if current_state in goal_positions:
                return actions

            for next_state, action, cost in self.get_successors(current_state, grid_size, walls):
                if next_state not in reached:
                    reached.add(next_state)
                    frontier.append((next_state, actions + [action]))

        return []

    def ucs_search(self, start, goal_positions, grid_size, walls):
        """Uniform-Cost Search using a Priority Queue (heapq) ordered by total path cost g(n)."""
        # Frontier stores tuples of: (total_cost, current_state, path_of_actions)
        frontier = [(0, start, [])]
        reached = {}  # Maps state to its best known cost

        while frontier:
            cost, current_state, actions = heapq.heappop(frontier)

            if current_state in goal_positions:
                return actions

            if current_state in reached and reached[current_state] < cost:
                continue

            reached[current_state] = cost

            for next_state, action, step_cost in self.get_successors(current_state, grid_size, walls):
                new_cost = cost + step_cost
                if next_state not in reached or new_cost < reached[next_state]:
                    reached[next_state] = new_cost
                    heapq.heappush(frontier, (new_cost, next_state, actions + [action]))

        return []

    def sense_and_act(self, percept: dict) -> str:
        """Forms a complete plan if empty, then executes it step-by-step."""
        start = tuple(percept['agent_pos'])
        grid_size = percept['grid_size']
        walls = set(percept['walls'])
        all_food = percept['all_food']

        # Check if the plan is empty and there is food available
        if not self.plan and all_food:
            
            # Find the closest food pellet using Manhattan distance
            closest_food = min(all_food, key=lambda f: abs(f[0] - start[0]) + abs(f[1] - start[1]))
            goal_set = {closest_food}  # Pass it as a set/collection to match our search methods

            algo = self.active_algo.upper()
            
            # Execute the search method matching self.active_algo
            if algo == 'BFS':
                self.plan = self.bfs_search(start, goal_set, grid_size, walls)
            elif algo == 'DFS':
                self.plan = self.dfs_search(start, goal_set, grid_size, walls)
            elif algo == 'UCS':
                self.plan = self.ucs_search(start, goal_set, grid_size, walls)

        # Return the first action from self.plan
        if self.plan:
            return self.plan.pop(0)
        
        return 'Stay'