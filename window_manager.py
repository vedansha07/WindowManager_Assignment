from collections import OrderedDict

class WindowManager:
    def __init__(self):
        self.state = {}
        self.z_order = OrderedDict()  # last key = top window

    def open(self, id):
        current = self.state.get(id)
        if current in ("OPEN", "MINIMIZED"):
            self.state[id] = "OPEN"
            self.z_order[id] = True
            self.z_order.move_to_end(id)
        else:
            self.state[id] = "OPEN"
            self.z_order[id] = True
            self.z_order.move_to_end(id)

    def focus(self, id):
        current = self.state.get(id)
        if current in ("OPEN", "MINIMIZED"):
            self.state[id] = "OPEN"
            self.z_order[id] = True
            self.z_order.move_to_end(id)

    def minimize(self, id):
        if self.state.get(id) == "OPEN":
            self.state[id] = "MINIMIZED"
            del self.z_order[id]

    def restore(self, id):
        if self.state.get(id) == "MINIMIZED":
            self.state[id] = "OPEN"
            self.z_order[id] = True
            self.z_order.move_to_end(id)

    def close(self, id):
        current = self.state.get(id)
        if current == "OPEN":
            del self.z_order[id]
            self.state[id] = "CLOSED"
        elif current == "MINIMIZED":
            self.state[id] = "CLOSED"

    def top(self):
        if not self.z_order:
            return -1
        return next(reversed(self.z_order))

    def list(self):
        return list(reversed(self.z_order))