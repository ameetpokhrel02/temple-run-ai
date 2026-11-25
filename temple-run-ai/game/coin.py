import pygame
import random

from game.lane import LANES


class Coin:

    def __init__(self):

        self.radius = 15

        self.x = random.choice(LANES)

        self.y = -50

        self.speed = 8

    def update(self):

        self.y += self.speed

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            (255, 215, 0),
            (self.x + 25, self.y + 25),
            self.radius
        )

    def get_rect(self):

        return pygame.Rect(
            self.x,
            self.y,
            30,
            30
        )

    def offscreen(self):

        return self.y > 800