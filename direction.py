from abc import ABC, abstractmethod

# ----------------- Abstract Base Class -----------------
class Direction(ABC):
    """Abstract class for the Direction State/Strategy."""
    @abstractmethod
    def move(self, x: int, y: int) -> tuple[int, int]:
        """Calculates the new coordinates for a forward move."""
        pass

    @abstractmethod
    def left(self) -> 'Direction':
        """Returns the new Direction state after turning left."""
        pass

    @abstractmethod
    def right(self) -> 'Direction':
        """Returns the new Direction state after turning right."""
        pass

    @abstractmethod
    def name(self) -> str:
        """Returns the name of the direction for reporting."""
        pass

# ----------------- Concrete States -----------------
class North(Direction):
    def move(self, x: int, y: int) -> tuple[int, int]:
        return (x, y + 1)

    def left(self) -> 'Direction':
        return West()

    def right(self) -> 'Direction':
        return East()

    def name(self) -> str:
        return "North"

class South(Direction):
    def move(self, x: int, y: int) -> tuple[int, int]:
        return (x, y - 1)

    def left(self) -> 'Direction':
        return East()

    def right(self) -> 'Direction':
        return West()

    def name(self) -> str:
        return "South"

class East(Direction):
    def move(self, x: int, y: int) -> tuple[int, int]:
        return (x + 1, y)

    def left(self) -> 'Direction':
        return North()

    def right(self) -> 'Direction':
        return South()

    def name(self) -> str:
        return "East"

class West(Direction):
    def move(self, x: int, y: int) -> tuple[int, int]:
        return (x - 1, y)

    def left(self) -> 'Direction':
        return South()

    def right(self) -> 'Direction':
        return North()

    def name(self) -> str:
        return "West"

# Direction Factory/Mapper for initialization
DIRECTION_MAP = {
    'N': North(),
    'S': South(),
    'E': East(),
    'W': West(),
}