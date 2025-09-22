import sys
import os
import time

import numpy as np

def clear_screen():
	os.system('cls' if os.name == 'nt' else 'clear')

def make_world(maze_size = 10):

	h_wall = "==="
	v_wall = " | "
	ghost = "\U0001F47B"
	fruit = " . "

	moving_row = fruit*maze_size + "\n"
	wall_row = h_wall*maze_size + "\n"
     
	rnd_ghost_h = np.random.randint(1, maze_size)
	rnd_ghost_v = np.random.randint(0, maze_size)
    
	full_maze = wall_row

	for i in range(maze_size):
		new_moving_row = moving_row
		if i == rnd_ghost_v:
			new_moving_row = moving_row[:rnd_ghost_h*3] + ghost + moving_row[rnd_ghost_h*3+1:]
		
		rnd_opening_v = np.random.randint(0, maze_size)
		new_wall_row = wall_row[:rnd_opening_v*3] + "   " + wall_row[rnd_opening_v*3+3:]
		
		full_maze += new_moving_row + new_wall_row

	return full_maze

def spawn_pacman(maze, pacman_pos=(0,0)):
	pacman = "\U0001F60A"
	maze_lines = maze.split('\n')
	new_moving_row = maze_lines[pacman_pos[0]][:pacman_pos[1]*3+1] + pacman + maze_lines[pacman_pos[0]][pacman_pos[1]*3+2:]
	full_maze = "\n".join([new_moving_row] + maze_lines[1:])
	return full_maze

def move_pacman(maze, old_pos, new_pos):
	maze_lines = maze.split('\n')
	# Remove pacman from old position
	old_moving_row = maze_lines[old_pos[0]]
	empty_space = " . "
	new_old_moving_row = old_moving_row[:old_pos[1]*3+1] + empty_space + old_moving_row[old_pos[1]*3+2:]
	maze_lines[old_pos[0]] = new_old_moving_row

	# Add pacman to new position
	new_moving_row = maze_lines[new_pos[0]]
	pacman = "\U0001F60A"
	new_new_moving_row = new_moving_row[:new_pos[1]*3+1] + pacman + new_moving_row[new_pos[1]*3+2:]
	maze_lines[new_pos[0]] = new_new_moving_row

	full_maze = "\n".join(maze_lines)
	return full_maze

maze_size = 10
maze = make_world(maze_size)
pacman_pos = (0, 0)
maze = spawn_pacman(maze, pacman_pos)

for i in range(maze_size):
	clear_screen()
	maze = move_pacman(maze, pacman_pos, (0, i))
	print(maze)
	time.sleep(0.3)



# Print initial maze structure
# print(wall_row, end='')
# for _ in range(maze_size):
#     print(moving_row + wall_row, end='')

# for i in range(maze_size):
#     os.system('cls' if os.name == 'nt' else 'clear')
#     new_moving_row = moving_row
#     new_moving_row = new_moving_row[:i*3+1] + pacman + new_moving_row[i*3+1+1:]
    
#     for j in range(maze_size):
#         if j > 0:
#             # Move cursor up to rewrite the maze
#             sys.stdout.write(f"\033[{(maze_size*2 + 1)}A")
#             sys.stdout.flush()
        
#         # Print the current state
#         print(wall_row, end='')
#         for k in range(maze_size):
#             print(new_moving_row, end='')
#             print(wall_row, end='')
#         sys.stdout.flush()
        
#     time.sleep(0.3)