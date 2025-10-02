from rover import Rover
from commands import MoveCommand, LeftCmd, RightCmd, ReportCmd

class CommandInvoker:
    """The Invoker: maps command sequence characters to Command objects."""
    def __init__(self):
        # Maps input characters to Command instances
        self._commands = {
            'M': MoveCommand(),
            'L': LeftCmd(),
            'R': RightCmd(),
            'S': ReportCmd()  # 'S' for Status/Report
        }

    def execute(self, sequence: list[str], rover: Rover):
        """Processes the command sequence."""
        for command_char in sequence:
            command = self._commands.get(command_char)
            if command:
                print(f"Executing command: '{command_char}'")
                command.execute(rover)
            else:
                print(f"Warning: Unknown command '{command_char}' skipped.")