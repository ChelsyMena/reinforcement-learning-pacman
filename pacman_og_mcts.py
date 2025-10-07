import random
import numpy as np
import pandas as pd

random.seed(42)

# --- Game logic only (no window) ---
class PacmanEnv:
    def __init__(self):
        self.layout = [
            ["B","B","B","B","B","B","B"],
            ["B",".",".",".",".","P","B"],
            ["B",".",".","B","B","B","B"],
            ["B","G",".","B",".",".","B"],
            ["B",".",".","D",".",".","B"],
            ["B","B","B","B","B","B","B"],
        ]
        self.reset()

    def reset(self):
        self.walls, self.pellets, self.ghosts = set(), set(), set()
        self.rows, self.cols = len(self.layout), len(self.layout[0])
        for r in range(self.rows):
            for c in range(self.cols):
                cell = self.layout[r][c]
                pos = (c, self.rows - 1 - r)
                if cell == "B": self.walls.add(pos)
                elif cell == "D": self.pellets.add(pos)
                elif cell == "G": self.ghosts.add(pos)
                elif cell == "P": self.pacman = pos

        self.initial_pellets = self.pellets.copy()
        self.game_over = False
        return self.pacman

    def clone(self):
        clone = PacmanEnv()
        clone.walls = self.walls.copy()
        clone.ghosts = self.ghosts.copy()
        clone.pellets = self.pellets.copy()
        clone.pacman = self.pacman
        clone.game_over = self.game_over
        return clone

    def step(self, action):
        if self.game_over:
            return self.pacman, 0, True
        c, r = self.pacman
        moves = {0:(c,r+1), 1:(c,r-1), 2:(c-1,r), 3:(c+1,r)}
        new_pos = moves[action]
        reward = -1
        if new_pos in self.walls:
            reward = -2
        else:
            self.pacman = new_pos
            if new_pos in self.pellets:
                self.pellets.remove(new_pos)
                reward = +10
                if not self.pellets:
                    reward += 50
                    self.game_over = True
            if new_pos in self.ghosts:
                reward = -50
                self.game_over = True
        return self.pacman, reward, self.game_over

# --- MCTS + persistent value memory ---
V = {}

def get_state_key(env):
    return (env.pacman, tuple(sorted(env.pellets)), tuple(sorted(env.ghosts)))

def evaluate_state(env):
    return V.get(get_state_key(env), 0.0)

def update_value(env, G, alpha=0.1):
    # G is now cumulative (discounted) reward, not just immediate
    key = get_state_key(env)
    old = V.get(key, 0.0)
    V[key] = old + alpha * (G - old)

class Node:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action
        self.children = {}   # {action: Node}
        self.visits = 0
        self.value = 0.0
    def ucb1(self, c=1.4):
        if self.visits == 0: return float('inf')
        return self.value / self.visits + c * np.sqrt(np.log(self.parent.visits + 1) / self.visits)

def select(node):
    while node.children:
        node = max(node.children.values(), key=lambda n: n.ucb1())
    return node

def expand(node, env):
    for a in range(4):
        env_copy = env.clone()
        _, _, _ = env_copy.step(a)
        key = get_state_key(env_copy)
        if a not in node.children:
            node.children[a] = Node(state=key, parent=node, action=a)
    return node.children

def simulate(env, max_steps=20, gamma=0.9):
    G = 0.0
    discount = 1.0
    for _ in range(max_steps):
        if env.game_over:
            break
        _, r, done = env.step(random.choice(range(4)))
        G += discount * r
        if done:
            break
        discount *= gamma
    # Evaluate the value function at the terminal state only
    G += discount * evaluate_state(env)
    return G

def backpropagate(node, G):
    while node:
        node.visits += 1
        node.value += G
        node = node.parent

def mcts_action(env, iterations=20):
    root = Node(get_state_key(env))
    for _ in range(iterations):
        search_env = env.clone()
        node = select(root)
        expand(node, search_env)
        # Pick a random action to expand
        untried = [a for a, child in node.children.items() if child.visits == 0]
        if untried:
            action = random.choice(untried)
            env_for_sim = search_env.clone()
            _, _, _ = env_for_sim.step(action)
            expanded_node = node.children[action]
        else:
            action = random.choice(list(node.children.keys()))
            env_for_sim = search_env.clone()
            _, _, _ = env_for_sim.step(action)
            expanded_node = node.children[action]
        # Run simulation from this state
        G = simulate(env_for_sim)
        backpropagate(expanded_node, G)
    # Choose the child of root with highest average value
    if not root.children:
        return random.choice(range(4))
    best_action = max(root.children.values(), key=lambda n: n.value / (n.visits + 1e-6)).action
    return best_action

# --- Training loop ---
episodes = 100
metrics = []
env = PacmanEnv()
gamma = 0.9

for ep in range(episodes):
    env.reset()
    total_reward, steps = 0, 0
    history = []
    while not env.game_over and steps < 100:
        action = mcts_action(env, iterations=20)
        prev_state = env.clone()
        _, r, done = env.step(action)
        total_reward += r
        history.append((prev_state, r))
        steps += 1
    # Backward update using Monte Carlo returns
    G = 0
    for prev_env, r in reversed(history):
        G = r + gamma * G
        update_value(prev_env, G)
    win = int(len(env.pellets) == 0)
    metrics.append((ep, total_reward, steps, win))

df = pd.DataFrame(metrics, columns=["Episode", "Reward", "Steps", "Win"])
df["AvgReward"] = df["Reward"].rolling(10).mean()
df["WinRate"] = df["Win"].rolling(10).mean()
df["AvgSteps"] = df["Steps"].rolling(10).mean()
df.to_csv("training_metrics.csv", index=False)

print("✅ Training complete. Data saved to training_metrics.csv")
