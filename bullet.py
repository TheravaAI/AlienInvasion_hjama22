"""
Bullet class for Alien Invasion
Author: Hibo Jama
Purpose: Handles bullet movement and drawing
Date: 04/14/2026
"""

import pygame

class Bullet:
    def __init__(self, settings, ship):
        self.settings = settings
        self.rect = pygame.Rect(ship.rect.right, ship.rect.centery, 10, 5)

    def update(self):
        self.rect.x += self.settings.bullet_speed

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)