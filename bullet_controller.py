import datetime

from bullet import Bullet


class BulletController:

    def __init__(self):
        self.bullet_list = []
        self.time = 0.1
        self.is_stop = False
        self.last_bullet = datetime.datetime.now()
        self.max_bullet = 20

    def add(self, x, y, angle):
        if self.is_stop:
            now = datetime.datetime.now()
            if now - self.last_bullet > datetime.timedelta(seconds=self.time):
                self.is_stop = False
                self.last_bullet = now
            else:
                return
        self.bullet_list.append(Bullet(x, y, angle))
        self.is_stop = True
        self.destroy_old()

    def move(self):
        for bullet in self.bullet_list:
            bullet.move()
            bullet.draw()

    def destroy_old(self):
        len_of_bullet = len(self.bullet_list)
        if len_of_bullet < self.max_bullet:
            return
        self.bullet_list = self.bullet_list[(len_of_bullet - self.max_bullet) + 1:]
