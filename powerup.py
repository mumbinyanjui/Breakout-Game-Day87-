import random

class PowerUp:
    def __init__(self, canvas, x, y, kind):
        self.canvas = canvas
        self.kind = kind  # "life" or "paddle"
        self.id = canvas.create_oval(x, y, x + 20, y + 20, fill="gold" if kind == "life" else "cyan")
        self.dy = 2

    def move(self):
        self.canvas.move(self.id, 0, self.dy)
        pos = self.canvas.coords(self.id)
        if pos[3] > 400:
            self.canvas.delete(self.id)
            return False
        return True
