from math import sin, cos, radians
from random import random, choice

from raylib import *
from pyray import *

import const
from shape import Shape


class Meteor(Shape):

    def __init__(self, x, y, size, angle, speed):
        super().__init__()
        self.x = x
        self.y = y
        self.size = size
        self.angle = angle
        self.speed = speed
        self.line_count = 7
        self.max_line_len = size / self.line_count
        self.dots = self._calc_dots()

    def calc_dots(self):
        _dots = []
        for i in self.dots:
            _dots.append(Vector2(i.x + self.x, i.y + self.y))
        return _dots

    def _calc_dots(self):
        circle_dots = self.calc_circle_dots()
        for i in circle_dots:
            i.x += self._random()
            i.y += self._random()
        return circle_dots

    def move(self, mv: int = None):
        self.speed += 0.007
        speed = 0
        if mv is not None:
            speed = int(mv)
        else:
            speed = int(self.speed)
            if speed < 1:
                speed = 1
            elif speed > 30:
                speed = 20
                 
        super().move(speed)
        max_random = -10
        if self.x + max_random > const.SCREEN_WIDTH:
            self.x = 0
            self.y = random() * const.SCREEN_HEIGHT
            self.angle = (random() * 90) * (self._random_angle(0, 1))  # 0, 3
        elif self.y + max_random > const.SCREEN_HEIGHT:
            self.y = 0
            self.x = random() * const.SCREEN_WIDTH
            self.angle = (random() * 90) * (self._random_angle(2, 1))  # 2,3
        elif self.x - max_random < 0:
            self.x = const.SCREEN_WIDTH
            self.y = random() * const.SCREEN_HEIGHT
            self.angle = (random() * 90) * (self._random_angle(3, 2))  # 1,2
        elif self.y - max_random < 0:
            self.y = const.SCREEN_HEIGHT
            self.x = random() * const.SCREEN_WIDTH
            self.angle = (random() * 90) * (self._random_angle(0, 2))  # 0, 2

    def _random_angle(self, *args):
        return choice(args)

    def _random(self):
        # 0 .. 1 -> -1 ... 1
        rand = random()
        return ((rand * 2) - 1) * (self.size / 2)

    def calc_circle_dots(self):
        points = []
        angle_step = 360.0 / self.line_count
        for i in range(self.line_count):
            angle_rad = radians(i * angle_step)
            x = self.size * cos(angle_rad)
            y = self.size * sin(angle_rad)
            points.append(Vector2(x, y))
        return points
