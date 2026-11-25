import pygame

from game.player import Player
from game.obstacle import Obstacle


class GameEngine:

    def __init__(self):

        self.player = Player()
        self.obstacles = []
        self.spawn_timer = 0
        self.score = 0
        self.game_over = False

    def update(self):
        if self.game_over:
            return

        self.player.update()

        self.spawn_timer += 1
        if self.spawn_timer > 60:
            self.obstacles.append(Obstacle())
            self.spawn_timer = 0

        for obstacle in self.obstacles:
            obstacle.update()
            
            # Collision Check
            if self.player.get_rect().colliderect(obstacle.get_rect()):
                self.game_over = True

        self.obstacles = [
            obstacle
            for obstacle in self.obstacles
            if not obstacle.offscreen()
        ]

        self.score += 1

    def draw(self, screen):

        self.player.draw(screen)

        for obstacle in self.obstacles:
            obstacle.draw(screen)

        font = pygame.font.SysFont(None, 40)
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))

        if self.game_over:
            overlay = pygame.Surface((800, 700), pygame.SRCALPHA)
            overlay.fill((255, 0, 0, 128))
            screen.blit(overlay, (0, 0))
            
            over_font = pygame.font.SysFont(None, 80)
            over_text = over_font.render("GAME OVER", True, (255, 255, 255))
            screen.blit(over_text, (220, 300))