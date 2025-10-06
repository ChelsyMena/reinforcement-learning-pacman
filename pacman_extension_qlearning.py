import pickle
import arcade
import time
import random
random.seed()

import warnings
warnings.filterwarnings('ignore')

# --- Constants ---
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
TILE_SIZE = 40


class PacmanGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Pac-Man Clone")
        arcade.set_background_color((230, 210, 207))
        
		# Game state
        self.game_over = False
        self.game_won = False

        # Grid setup
        self.cols = SCREEN_WIDTH // TILE_SIZE
        self.rows = SCREEN_HEIGHT // TILE_SIZE

        # Entities
        self.walls = set()
        self.pellets = set()
        self.ghosts = set()

        # Build border walls
        for col in range(self.cols):
            self.walls.add((col, 0))
            self.walls.add((col, self.rows - 1))
        for row in range(self.rows):
            self.walls.add((0, row))
            self.walls.add((self.cols - 1, row))
            
		# Add maze walls - creating a more classic Pacman-style maze
		# Vertical barriers with gaps
        for row in range(2, 13):
            if row != 7:  # Leave a gap in the middle
                self.walls.add((4, row))
                self.walls.add((10, row))
            if row not in [7, 8]:  # Leave gaps for cross passages
                self.walls.add((7, row))
            self.walls -= {(4,3), (10,3)}  # Create openings near top for entry
		
		# Horizontal barriers with gaps
        for col in range(2, 13):
            if col not in [6, 7, 8, 10]:  # Leave gaps for vertical passages
                self.walls.add((col, 4))
                self.walls.add((col, 8))
        self.walls |= {(5,2), (6,2), (8,2), (9,2)}  # Using union operator
		
		# Corner pieces
        for i in range(2):
            # Top left corner
            self.walls.add((2 + i, 2))
            self.walls.add((2, 2 + i))
            
            # Top right corner
            self.walls.add((12 - i, 2))
            self.walls.add((12, 2 + i))
            
            # Bottom left corner
            self.walls.add((2 + i, 12))
            self.walls.add((2, 12 - i))
            
            # Bottom right corner
            self.walls.add((12 - i, 12))
            self.walls.add((12, 12 - i))
		
        # Place pellets in empty spots
        for col in range(1, self.cols - 1):
            for row in range(1, self.rows - 1):
                self.pellets.add((col, row))
        
        # Remove pellets where walls are
        self.pellets -= self.walls
        
        # Add static ghosts and remove pellets from their positions
        self.ghosts = {(3, 3), (5,10), (8, 10)}
        self.pellets -= self.ghosts  # Remove pellets from ghost positions

        # Place Pac-Man in center of grid
        self.pacman = (self.cols // 2, self.rows // 2)
        if self.pacman in self.pellets:
            self.pellets.remove(self.pacman)

    def grid_to_screen(self, col, row):
        """Convert grid position to pixel center."""
        return col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2

    def on_draw(self):
        self.clear()

        # Draw walls
        for col, row in self.walls:
            x, y = self.grid_to_screen(col, row)
            arcade.draw_lrbt_rectangle_filled(
                x - TILE_SIZE // 2,
                x + TILE_SIZE // 2,
                y - TILE_SIZE // 2,
                y + TILE_SIZE // 2,
                (70, 64, 63),
            )

        # Draw pellets (option: circle or 🍒 emoji)
        for col, row in self.pellets:
            x, y = self.grid_to_screen(col, row)
            arcade.draw_text("\U0001F352", x - 18, y - 10, arcade.color.WHITE, 20)  # emoji pellet
            # arcade.draw_circle_filled(x, y, 5, arcade.color.WHITE)  # circle pellet alternative

        # Draw ghosts (option: emoji 👻)
        for col, row in self.ghosts:
            x, y = self.grid_to_screen(col, row)
            arcade.draw_text("\U0001F47B", x - 22, y - 12, arcade.color.WHITE, 24)

        # Draw Pac-Man (option: emoji 😋)
        x, y = self.grid_to_screen(*self.pacman)
        arcade.draw_text("\U0001F60A", x - 22, y - 12, arcade.color.YELLOW, 24)
        # arcade.draw_circle_filled(x, y, 15, arcade.color.YELLOW)  # circle alternative
        
		# Game over overlay
        if self.game_over:
            arcade.draw_text(
                "GAME OVER",
                SCREEN_WIDTH // 2,
                SCREEN_HEIGHT // 2,
                arcade.color.RED,
                40,
                anchor_x="center",
                anchor_y="center",
            )
        
        # Win display
        if len(self.pellets) == 0 and not self.game_over:
            arcade.draw_text(
                "YOU WIN!",
                SCREEN_WIDTH // 2,
                SCREEN_HEIGHT // 2,
                arcade.color.GREEN,
                40,
                anchor_x="center",
                anchor_y="center",
            )
            if not self.game_won:  # Only do this once
                self.game_won = True
                arcade.schedule(self.close, 2.0)

    def on_key_press(self, key, modifiers):
        col, row = self.pacman
        if key == arcade.key.UP:
            new_pos = (col, row + 1)
        elif key == arcade.key.DOWN:
            new_pos = (col, row - 1)
        elif key == arcade.key.LEFT:
            new_pos = (col - 1, row)
        elif key == arcade.key.RIGHT:
            new_pos = (col + 1, row)
        else:
            return

        # Check collision with wall
        if new_pos in self.walls:
            return

        # Move Pac-Man
        self.pacman = new_pos

        # Eat pellet if present
        if new_pos in self.pellets:
            self.pellets.remove(new_pos)

        if new_pos in self.ghosts:
            print("💀 Pac-Man was caught by a ghost!")
            self.game_over = True
            time.sleep(2)
            self.close()
    
    def reset(self):
        """Reset the game state and return initial observation."""
        self.pacman = (self.cols // 2, self.rows // 2)
        self.pellets = {(c, r) for c in range(1, self.cols-1) for r in range(1, self.rows-1)} - self.walls - self.ghosts
        if self.pacman in self.pellets:
            self.pellets.remove(self.pacman)
        self.game_over = False
        return self.pacman

    def step(self, action):
        """Perform one agent action, return (state, reward, done)."""
        if self.game_over:
            return self.pacman, 0, True

        col, row = self.pacman
        moves = {0:(col, row+1), 1:(col, row-1), 2:(col-1, row), 3:(col+1, row)}
        new_pos = moves[action]

        reward = -0.1  # small living penalty

        # Check collisions
        if new_pos in self.walls:
            reward = -1
        else:
            self.pacman = new_pos
            if new_pos in self.pellets:
                self.pellets.remove(new_pos)
                reward = +2
                if len(self.pellets) == 0:
                    reward = +100
                    self.game_over = True
            if new_pos in self.ghosts:
                reward = -100
                self.game_over = True
            if new_pos not in self.pellets and new_pos not in self.ghosts:
                reward = -1  # small penalty for empty move

        return self.pacman, reward, self.game_over

if __name__ == "__main__":
    mode = "train"   # or "play"

    if mode == "play":
        PacmanGame()
        arcade.run()

    elif mode == "train":

        # Q-learning parameters
        LEARNING_RATE = 0.3
        DISCOUNT_FACTOR = 0.95
        EPSILON = 0.2

        log_file = open(f"training_log_eps02decaylutututut.txt", "w", buffering=1)
        log_file.write("LR,Episode,Reward,Steps,Result\n")
        log_file.flush()
    
        for LEARNING_RATE in [0.3]:

            class TrainingManager:
                def __init__(self):
                    self.game = PacmanGame()
                    self.episodes = 50
                    self.ep = 0
                    self.state = self.game.reset()
                    self.done = False
                    self.total_reward = 0
                    self.steps = 0
                    self.q_table = {}  # State-action value table
                    
                    self.epsilon = EPSILON

                    self.wins = 0  # Add this to track wins

                    #self.log = open(f"training_log_eps02_lr100runs.txt", "w", buffering=1)
                    #self.log.write("LR,Episode,Reward,Steps,Result\n")
                    #self.log.flush()

                def get_q_value(self, state, action):
                    return self.q_table.get((state, action), 0.0)
                
                def choose_action(self, state):
                    if random.random() < self.epsilon:
                        return random.randint(0, 3)
                    
                    # Choose best action based on Q-values
                    q_values = [self.get_q_value(state, a) for a in range(4)]
                    return q_values.index(max(q_values))
                
                def update(self, dt):
                    if self.done:
                        self.epsilon = max(0.05, self.epsilon * 0.90)
                        result = "win" if len(self.game.pellets) == 0 else "loss"
                        if result == "win":
                            self.wins += 1
                        
                        self.ep += 1
                        if self.ep >= self.episodes:
                            log_file.write(f"{LEARNING_RATE},{self.ep-1},{self.total_reward},{self.steps},{result}\n")
                            print(f"Training completed. Total wins: {self.wins}/{self.episodes}")
                            #self.log.close()
                            self.game.close()
                            return

                        log_file.write(f"{LEARNING_RATE},{self.ep},{self.total_reward},{self.steps},{result}\n")
                        log_file.flush()
                        print(f"Episode {self.ep}: {result}, Total Reward: {self.total_reward}, Wins so far: {self.wins}")

                        self.state = self.game.reset()
                        self.done = False
                        self.total_reward = 0
                        self.steps = 0
                    
                    # Choose and perform action
                    action = self.choose_action(self.state)
                    next_state, reward, self.done = self.game.step(action)
                    
                    # Q-learning update
                    old_q = self.get_q_value(self.state, action)
                    next_max_q = max(self.get_q_value(next_state, a) for a in range(4))
                    new_q = old_q + LEARNING_RATE * (reward + DISCOUNT_FACTOR * next_max_q - old_q)
                    self.q_table[(self.state, action)] = new_q

                    #with open("q_table.pkl", "wb") as f:
                    #    pickle.dump(self.q_table, f)
                    
                    self.state = next_state
                    self.total_reward += reward
                    self.steps += 1
                

            trainer = TrainingManager()
            arcade.schedule(trainer.update, 0.2)
            arcade.run()

        log_file.close()