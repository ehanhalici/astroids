from raylib import *
from pyray import *

from shape import Shape


class Bullet(Shape):
    def __init__(self, x, y, angle):
        super().__init__()
        self.x = x
        self.y = y
        self.size = 2
        self.angle = angle
        self.speed = 23

    def calc_dots(self):
        head = self.rotate(Vector2(self.x, self.y))
        back = self.rotate(Vector2(self.x - self.size, self.y))
        return [head, back]

    def move(self, mv: int = 1):
        super().move(int(self.speed))
