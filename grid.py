class Grid:
    """Represents the grid terrain and handles validation."""
    def __init__(self, width: int, height: int, obstacles: list[tuple[int, int]]):
        if width <= 0 or height <= 0:
            raise ValueError("Grid dimensions must be positive.")
        self.__width = width
        self.__height = height
        # Use a set for O(1) average-time complexity lookups
        self.__obstacles = set(obstacles)

    def is_valid(self, x: int, y: int) -> bool:
        """Checks if a position is within bounds and obstacle-free."""
        # Check boundaries
        if not (0 <= x < self.__width and 0 <= y < self.__height):
            print(f"Boundary alert! ({x}, {y}) is outside the grid.")
            return False

        # Check obstacles
        if (x, y) in self.__obstacles:
            print(f"Obstacle detected at ({x}, {y}). Halting move.")
            return False

        return True

    def get_obstacles(self) -> set:
        return self.__obstacles