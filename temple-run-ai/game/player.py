import pygame

from game.lane import LANES


class Player:

    def __init__(self):

        self.width = 50
        self.height = 80

        self.lane = 1

        self.x = LANES[self.lane]
        self.y = 500

        self.velocity_y = 0

        self.is_jumping = False
        self.is_sliding = False
        self.slide_timer = 0
        self.slide_duration = 45 # frames (~0.75s)

    def move_left(self):
        if self.lane > 0:
            self.lane -= 1

    def move_right(self):
        if self.lane < 2:
            self.lane += 1

    def jump(self):
        if not self.is_jumping and not self.is_sliding:
            self.velocity_y = -18
            self.is_jumping = True

    def slide(self):
        if not self.is_jumping:
            self.is_sliding = True
            self.slide_timer = self.slide_duration

    def stop_slide(self):
        self.is_sliding = False
        self.slide_timer = 0

    def update(self):
        self.x = LANES[self.lane]

        # Handle Jumping
        self.velocity_y += 1
        self.y += self.velocity_y

        if self.y >= 500:
            self.y = 500
            self.velocity_y = 0
            self.is_jumping = False

        # Handle Sliding Timer
        if self.is_sliding:
            self.slide_timer -= 1
            if self.slide_timer <= 0:
                self.is_sliding = False

    def draw(self, screen):
        color = (255, 255, 0) if self.is_sliding else (0, 255, 0)
        height = 40 if self.is_sliding else self.height
        draw_y = self.y + (self.height - height) if self.is_sliding else self.y

        pygame.draw.rect(
            screen,
            color,
            (self.x, draw_y, self.width, height)
        )


    def get_rect(self):
        height = 40 if self.is_sliding else self.height
        return pygame.Rect(self.x, self.y, self.width, height)