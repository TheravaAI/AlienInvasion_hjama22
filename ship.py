"""
Ship class for Alien Invasion
Author: Hibo Jama
Purpose: Controls player ship movement
Date: 04/14/2026
"""

import pygame

class Ship:
    def __init__(self, settings):
        self.settings = settings
        self.rect = pygame.Rect(50, 250, 50, 50)

        self.moving_up = False
        self.moving_down = False

    def update(self):
        if self.moving_up:
            self.rect.y -= self.settings.ship_speed
        if self.moving_down:
            self.rect.y += self.settings.ship_speed

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 255), self.rect)