import pygame


class CollisionManager:

    @staticmethod
    def check(player_rect, obstacle_rect):

        return player_rect.colliderect(
            obstacle_rect
        )