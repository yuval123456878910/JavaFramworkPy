from command import command

class builder:

    def __init__(self):
        self.commands = []

    def build(self) -> str:
        text = ""
        for c in self.commands:
            if hasattr(c, "build"):
                text += c.build() + ";\n"
            elif isinstance(c, bool):
                text += ("true" if c else "false") + ";\n"
            else:
                text += str(c) + ";\n"
        return "{\n" + text + "}\n"
    def add_command(self, commanded: command):
        self.commands.append(commanded)