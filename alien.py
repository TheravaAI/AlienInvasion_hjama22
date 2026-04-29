"""
Alien class for Alien Invasion
Author: Hibo Jama
Purpose: Handles alien movement and drawing
Date: 04/14/2026
"""

import pygame

class Alien:
    def __init__(self, settings, x, y):
        self.settings = settings
        self.rect = pygame.Rect(x, y, 40, 40)

    def update(self):
        self.rect.x -= self.settings.alien_speed

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.rect)