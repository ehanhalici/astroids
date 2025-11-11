from random import random
from math import sin

from bullet_controller import BulletController
from meteor import Meteor
from meteor_controller import MeteorController
from space_ship import SpaceShip


class CrushController:

    def __init__(self, ship: SpaceShip, bullet_controller: BulletController, meteor_controller: MeteorController):
        self.ship = ship
        self.bullet_controller = bullet_controller
        self.meteor_controller = meteor_controller

    def control_ship_dead(self):
        for meteor in self.meteor_controller.meteor_list:
            if (meteor.x - self.ship.x) ** 2 + (meteor.y - self.ship.y) ** 2 < (meteor.size + self.ship.size) ** 2:
                return True

    def control_meteor_dead(self):

        i = len(self.meteor_controller.meteor_list)
        while i > 0:
            i -= 1
            meteor = self.meteor_controller.meteor_list[i]
            for bullet in self.bullet_controller.bullet_list:
                if (meteor.x - bullet.x) ** 2 + (meteor.y - bullet.y) ** 2 < meteor.size ** 2:
                    popped_meteor: Meteor = self.meteor_controller.meteor_list.pop(i)
                    if popped_meteor.size > 5:
                        for i in range(int(popped_meteor.size / 10)):
                            rand_num = (random()*10) - 10
                            angle = (popped_meteor.angle + rand_num) % 360
                            self.meteor_controller.add(x=popped_meteor.x + rand_num, y=popped_meteor.y + rand_num, size=int(popped_meteor.size/2), angle=angle, speed=popped_meteor.speed+rand_num)

    def control_meteor_collision(self):
        i = len(self.meteor_controller.meteor_list)
        while i >= 0:
            i -= 1
            meteor_main: Meteor = self.meteor_controller.meteor_list[i]
            j = i - 1
            while j >= 0:
                meteor_control: Meteor = self.meteor_controller.meteor_list[j]
                distance = (meteor_main.x - meteor_control.x) ** 2 + (meteor_main.y - meteor_control.y) **2
                min_distance = (meteor_main.size + meteor_control.size) **2
                if distance < min_distance:
                    "TODO burda kesin hüküm verme. az bir yönlendirme yapsın. yani doğrudan atama yapma var olana ekle"
                    "size, speed, angle"
                    angle_from_meteors = abs(meteor_main.angle - meteor_control.angle) + 1

                    meteor_control_effect = (meteor_main.size * meteor_main.speed) / (angle_from_meteors * 10)
                    meteor_main_effect = (meteor_control.size * meteor_control.speed) / (angle_from_meteors * 10)

                    # TODO aslında toplama yapmak lazım bu yanlış speed negatif olmalı
                    meteor_control.speed = abs(meteor_control.speed - meteor_control_effect) 
                    meteor_main.speed = abs(meteor_main.speed - meteor_main_effect)

                    # işte buradaki açının ekelenmesi yanlış
                    meteor_control.angle = (meteor_control.angle + angle_from_meteors) % 360
                    meteor_main.angle = abs(meteor_main.angle - angle_from_meteors) % 360

                    # meteor_main.move(mv=((meteor_main.size + meteor_control.size)**2)**(1/2)/2)
                    # meteor_control.move(mv=((meteor_control.size + meteor_main.size)**2)**(1/2)/2)

                    min_distance_root = (min_distance ** (1/2)) 
                    meteor_main.move(min_distance_root - meteor_main.size)
                    meteor_control.move(min_distance_root - meteor_control.size)

                j -= 1
