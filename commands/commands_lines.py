from command import command


class class_new:
    def __init__(self, name, accesses = []):
        self.name = name
        self.accesses = accesses
        self.builder = None
    def build(self) -> str:
        c = command(*self.accesses, "class",self.name, self.builder.build() if self.builder is not None else "")
        return c.build()
    
class declare_var:
    def __init__(self, type, name, value, accesses = []):
        self.type = type
        self.name = name
        self.value = value
        self.accesses = accesses

    def build(self) -> str:
        if self.value is None:
            c = command(*self.accesses, self.type, self.name)
        else:
            if hasattr(self.value, "build"):
                value = self.value.build()
            elif isinstance(self.value, bool):
                value = "true" if self.value else "false"
            else:
                value = str(self.value)
            c = command(*self.accesses, self.type, self.name, "=", value)
        return c.build()