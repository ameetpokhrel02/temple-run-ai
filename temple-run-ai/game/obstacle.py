import pygame
import random

LANES = [250, 400, 550]


class Obstacle:

    def __init__(self):

        self.width = 50
        self.height = 50

        self.x = random.choice(LANES)
        self.y = -100

        self.speed = 8

    def update(self):
        self.y += self.speed

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (self.x, self.y, self.width, self.height)
        )

    def get_rect(self):

        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def offscreen(self):
        return self.y > 700