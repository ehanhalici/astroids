import datetime

from raylib import *
from pyray import *
import const
from shape import Shape


class SpaceShip(Shape):
    def __init__(self, hold: float):
        super().__init__()
        self.x = int(const.SCREEN_WIDTH / 2)
        self.y = int(const.SCREEN_HEIGHT / 2)
        self.size = 20
        self.angle = 0
        self.speed = 7
        self.rotation_speed = 8
        self.speed_inch = 0.01
        self.original_speed = self.speed
        self.hold = datetime.timedelta(seconds=hold)
        self.start_time = datetime.datetime.now()

    def calc_dots(self):
        head = self.rotate(Vector2(self.x + self.size, self.y))
        right = self.rotate(Vector2(self.x - self.size, self.y + int(self.size / 3)))
        left = self.rotate(Vector2(self.x - self.size, self.y - int(self.size / 3)))
        return [head, right, left]

    def move(self, mv: int = 1):
        can_move = self.calc_hold()
        if can_move is False:
            return
        super().move(int(self.speed))
        self.speed += self.speed_inch

    def calc_hold(self):
        now = datetime.datetime.now()
        if now - self.start_time > self.hold:
            return True
        return False

    def move_back(self, mv: int = 1):
        self.speed = self.original_speed
        super().move(int(-(self.speed / 2)))

    def to_left(self):
        super().direction(int(-self.rotation_speed))

    def to_right(self):
        super().direction(int(+self.rotation_speed))

    def is_crash(self):
        if self.x < 0 or self.y < 0 or self.x > const.SCREEN_WIDTH or self.y > const.SCREEN_HEIGHT:
            return True
        return False
