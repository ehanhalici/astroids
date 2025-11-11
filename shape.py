from math import sin, cos, sqrt, atan2, radians

from raylib import *
from pyray import *


class Shape:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.size = 0
        self.angle = 0
        self.speed = 0
        self.rotation_speed = 0

    def calc_dots(self):
        return []

    def draw(self):
        dot_list = self.calc_dots()

        for i in range(len(dot_list)):
            first = dot_list[i]
            last = dot_list[(i + 1) % len(dot_list)]
            DrawLine(int(first.x), int(first.y), int(last.x), int(last.y), WHITE)
        
    def rotate(self, v: Vector2):
        dx = v.x - self.x
        dy = v.y - self.y
        distance = sqrt(dx ** 2 + dy ** 2)
        current_angle = atan2(dy, dx)

        new_angle = current_angle + radians(self.angle)
        new_x = self.x + distance * cos(new_angle)
        new_y = self.y + distance * sin(new_angle)

        return Vector2(new_x, new_y)

    def move(self, mv: int = 1):
        self.x += mv * cos(radians(self.angle))
        self.y += mv * sin(radians(self.angle))
        self.draw()

    def move_back(self, mv: int = 1):
        self.move(mv=-mv)

    def direction(self, angle):
        # angle = (angle + 360) / 360
        self.angle = ((self.angle + angle) + 360) % 360
