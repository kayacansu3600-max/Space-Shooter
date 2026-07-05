import pygame
import random
from settings import *

class Enemy:

    def __init__(self):

        self.width = 50
        self.height = 50

        self.reset()

    def reset(self):

        self.x = random.randint(0, WIDTH - self.width)
        self.y = -60
        self.speed = random.randint(2, ENEMY_SPEED + 2)

    def move(self):

        self.y += self.speed

        if self.y > HEIGHT:
            self.reset()

    def draw(self, screen):

        # Gövde
        pygame.draw.rect(
            screen,
            RED,
            (
                self.x,
                self.y,
                self.width,
                self.height
            ),
            border_radius=8
        )

        # Kokpit
        pygame.draw.circle(
            screen,
            WHITE,
            (
                self.x + 25,
                self.y + 20
            ),
            8
        )

        # Kanatlar
        pygame.draw.polygon(
            screen,
            (180, 0, 0),
            [
                (self.x, self.y + 20),
                (self.x - 10, self.y + 35),
                (self.x, self.y + 40)
            ]
        )

        pygame.draw.polygon(
            screen,
            (180, 0, 0),
            [
                (self.x + 50, self.y + 20),
                (self.x + 60, self.y + 35),
                (self.x + 50, self.y + 40)
            ]
        )

    def collide(self, bullet):

        return (
            bullet.x < self.x + self.width and
            bullet.x + bullet.width > self.x and
            bullet.y < self.y + self.height and
            bullet.y + bullet.height > self.y
        )