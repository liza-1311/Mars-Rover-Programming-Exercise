from abc import ABC, abstractmethod
from rover import Rover

# ----------------- Abstract Base Class -----------------
class Command(ABC):
    """Abstract Command interface."""
    @abstractmethod
    def execute(self, rover: Rover):
        """The main method to execute the command on the Rover."""
        pass

# ----------------- Concrete Commands -----------------
class MoveCommand(Command):
    """Encapsulates the 'move' action."""
    def execute(self, rover: Rover):
        rover.move()

class LeftCmd(Command):
    """Encapsulates the 'turn left' action."""
    def execute(self, rover: Rover):
        rover.turn_left()

class RightCmd(Command):
    """Encapsulates the 'turn right' action."""
    def execute(self, rover: Rover):
        rover.turn_right()

class ReportCmd(Command):
    """Encapsulates the 'status report' action."""
    def execute(self, rover: Rover):
        print(rover.status())