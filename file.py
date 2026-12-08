import builder
from command import command

class file:
    def __init__(self, name):
        self.name = name
        self.commands = []
        self.packages = None
        self.imports = None
    def build(self) -> str:
            text = ""
            for c in self.commands:
                if hasattr(c, "build"):
                    text += c.build() + "\n"
                elif isinstance(c, bool):
                    text += ("true" if c else "false") + "\n"
                else:
                    text += str(c) + "\n"
            return  text
    def add_command(self, commanded: command):
        self.commands.append(commanded)
    