class command:
    def __init__(self, *args):
        self.pieces = args
    def build(self) -> str:
        return " ".join(self.pieces)