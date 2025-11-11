from random import random

from meteor import Meteor


class MeteorController:

    def __init__(self):
        self.meteor_list = []
        self.max_size = 30

    def add(self, x=None, y=None, size=None, speed=None, angle=None):
        x = x if x is not None else -11  # random() * (const.SCREEN_WIDTH / 6)
        y = y if y is not None else -11  # random() * (const.SCREEN_HEIGHT / 2)
        size = size if size is not None else (random() + 0.3) * self.max_size
        angle = angle if angle is not None else random() * 50
        speed = speed if speed is not None else (random() + 1) * (100 / size)
        self.meteor_list.append(Meteor(x=x, y=y, size=size, angle=angle, speed=speed))

    def crush_control(self):
        "only ship"
        pass

    def move(self):
        for meteor in self.meteor_list:
            meteor.move()
            meteor.draw()

    def destroy_old(self):
        pass
