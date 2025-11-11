from raylib import *

import const

from bullet_controller import BulletController
from crush_controller import CrushController
from meteor_controller import MeteorController
from space_ship import SpaceShip


class Main:
    def __init__(self):
        InitWindow(const.SCREEN_WIDTH, const.SCREEN_HEIGHT, const.GAME_TITLE)
        SetTargetFPS(60)
        self.space_ship: SpaceShip = None
        self.bullet_controller: BulletController = None
        self.meteor_controller: MeteorController = None
        self.crush_controller: CrushController = None
        self.is_pause = False

    def generate_meteor(self):
        for i in range(10):
            self.meteor_controller.add()

        # kafa kafaya çarpışma testi
        #self.meteor_controller.add(x=50, y=50, size=20, speed=4, angle=0)
        #self.meteor_controller.add(x=650, y=50, size=20, speed=4, angle=180)

        # arka arkaya çarpışma testi
        #self.meteor_controller.add(x=50, y=50, size=20, speed=10, angle=0)
        #self.meteor_controller.add(x=450, y=50, size=20, speed=4, angle=0)

        #açılı çarpışma testi
        #self.meteor_controller.add(x=50, y=50, size=20, speed=10, angle=45)
        #self.meteor_controller.add(x=650, y=50, size=20, speed=10, angle=135)

        # self.meteor_controller.add(x=350, y=50, size=20, speed=4, angle=45)
        # self.meteor_controller.add(x=570, y=50, size=20, speed=4, angle=135)

        
        
    def restart(self):
        self.space_ship = SpaceShip(hold=0.5)
        self.bullet_controller = BulletController()
        self.meteor_controller = MeteorController()
        self.crush_controller = CrushController(self.space_ship, self.bullet_controller, self.meteor_controller)
        self.generate_meteor()

    def main(self):
        self.restart()
        while not WindowShouldClose():
            BeginDrawing()
            ClearBackground(BLACK)

            if not GetKeyPressed():
                if IsKeyDown(KEY_SPACE) and self.is_pause is False:
                    self.bullet_controller.add(self.space_ship.x, self.space_ship.y, self.space_ship.angle)
                if IsKeyDown(KEY_UP) and self.is_pause is False:
                    self.space_ship.move()
                    is_crash = self.space_ship.is_crash()
                    if is_crash:
                        self.restart()
                if IsKeyDown(KEY_DOWN) and self.is_pause is False:
                    self.space_ship.move_back()
                    is_crash = self.space_ship.is_crash()
                    if is_crash:
                        self.restart()
                if IsKeyDown(KEY_LEFT) and self.is_pause is False:
                    self.space_ship.to_left()
                if IsKeyDown(KEY_RIGHT) and self.is_pause is False:
                    self.space_ship.to_right()
                if IsKeyDown(KEY_Q):
                    break
                if IsKeyReleased(KEY_P):
                    self.is_pause = not self.is_pause
            self.space_ship.draw()
            if self.is_pause is False:
                self.bullet_controller.move()
                self.meteor_controller.move()
                self.crush_controller.control_meteor_dead()
                # self.crush_controller.control_meteor_collision()
                is_dead = self.crush_controller.control_ship_dead()
                if is_dead is True:
                    self.restart()
            EndDrawing()

        CloseWindow()


if __name__ == "__main__":
    Main().main()
