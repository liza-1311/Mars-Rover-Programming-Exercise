# rover.py
from grid import Grid
from direction import Direction

class Rover:
    """The Receiver, executing commands and maintaining state."""
    def __init__(self, x: int, y: int, direction: Direction, grid: Grid):
        # Initial position validation is now moved to main.py for better error messaging.
        self.__x = x
        self.__y = y
        self.__direction = direction
        self.__grid = grid
        self.__last_obstacle = None

    def turn_left(self):
        """Changes the direction state by delegating to the current state."""
        self.__direction = self.__direction.left()

    def turn_right(self):
        """Changes the direction state by delegating to the current state."""
        self.__direction = self.__direction.right()

    def move(self):
        """Calculates potential move, validates with grid, and updates state."""
        new_x, new_y = self.__direction.move(self.__x, self.__y)

        if self.__grid.is_valid(new_x, new_y):
            self.__x = new_x
            self.__y = new_y
            self.__last_obstacle = None
        else:
            self.__last_obstacle = (new_x, new_y)

    def status(self) -> str:
        """Generates the status report."""
        obs_msg = "No Obstacles detected."
        if self.__last_obstacle:
            obs_msg = f"Last blocked by obstacle at {self.__last_obstacle}. Stalled."

        return (f"Rover is at ({self.__x}, {self.__y}) "
                f"facing {self.__direction.name()}. {obs_msg}")

# Note: The logic in commands.py and invoker.py is unchanged.