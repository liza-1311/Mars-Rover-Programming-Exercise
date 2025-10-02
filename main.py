# main.py
from grid import Grid
from rover import Rover
from direction import DIRECTION_MAP
from invoker import CommandInvoker
import sys

# --- INPUT HANDLING FUNCTIONS ---

def get_grid_setup():
    """Prompts user for grid dimensions and obstacles."""
    while True:
        try:
            size_input = input("Enter grid size (e.g., 10x10): ").lower()
            width, height = map(int, size_input.split('x'))
            if width <= 0 or height <= 0:
                raise ValueError
            break
        except:
            print("Invalid input. Please enter size as 'widthxheight' (e.g., 10x10), using positive integers.")
    
    while True:
        try:
            obs_input = input("Enter obstacles (e.g., 2,2;3,5; or leave blank): ").strip()
            obstacles = []
            if obs_input:
                for pair in obs_input.split(';'):
                    x, y = map(int, pair.split(','))
                    obstacles.append((x, y))
            break
        except:
            print("Invalid input. Please format obstacles as 'x,y;x,y'.")
            
    return width, height, obstacles

def get_rover_start(grid: Grid):
    """Prompts user for rover's starting position and direction."""
    valid_directions = ",".join(DIRECTION_MAP.keys())
    
    while True:
        try:
            start_input = input(f"Enter starting position (x,y,{valid_directions}): ").upper().split(',')
            if len(start_input) != 3:
                 raise ValueError("Expected 3 components: x,y,Direction.")
                 
            x = int(start_input[0].strip())
            y = int(start_input[1].strip())
            direction_key = start_input[2].strip()

            if direction_key not in DIRECTION_MAP:
                raise ValueError(f"Direction must be one of: {valid_directions}")

            initial_direction = DIRECTION_MAP[direction_key]

            if not grid.is_valid(x, y):
                 print(f"Error: Initial position ({x}, {y}) is invalid (out of bounds or on an obstacle).")
                 continue
                 
            return x, y, initial_direction
        except Exception as e:
            print(f"Invalid input. Please check format and values. Error: {e}")

def get_command_sequence():
    """Prompts user for the command sequence."""
    valid_commands = ['M', 'L', 'R', 'S']
    valid_str = ",".join(valid_commands)
    
    while True:
        sequence_input = input(f"Enter command sequence (M,L,R,S). e.g., MMRML: ").upper().strip()
        sequence = list(sequence_input)
        
        if all(c in valid_commands for c in sequence):
            return sequence
        else:
            invalid_chars = set(sequence) - set(valid_commands)
            print(f"Invalid command(s) entered: {', '.join(invalid_chars)}. Valid commands are: {valid_str}")


# --- MAIN EXECUTION ---
def main():
    """Gathers user input, sets up, and executes the simulation."""
    print("\n--- Mars Rover Simulation Setup ---")
    
    # 1. Get Grid Setup
    width, height, obstacles = get_grid_setup()
    try:
        mars_grid = Grid(width, height, obstacles)
    except ValueError as e:
        print(f"Setup failed: {e}")
        return

    # 2. Get Rover Start Position
    start_x, start_y, initial_direction = get_rover_start(mars_grid)
    
    # 3. Create Rover and Invoker
    mars_rover = Rover(start_x, start_y, initial_direction, mars_grid)
    invoker = CommandInvoker()

    # 4. Get Command Sequence
    command_sequence = get_command_sequence()

    print("\n" + "="*40)
    print("--- SIMULATION STARTED ---")
    print(f"Grid Size: {width}x{height} | Obstacles: {obstacles if obstacles else 'None'}")
    print(f"Start: ({start_x}, {start_y}) facing {initial_direction.name()}")
    print(f"Commands: {''.join(command_sequence)}")
    print("="*40)

    # 5. Execute
    invoker.execute(command_sequence, mars_rover)

    print("\n--- SIMULATION COMPLETE ---")
    print("Final Status:")
    print(mars_rover.status())


if __name__ == "__main__":
    main()