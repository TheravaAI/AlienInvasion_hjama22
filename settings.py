"""
Settings for Alien Invasion game
Author: Hibo Jama
Purpose: Store game configuration values
Date: 04/14/2026
"""

class Settings:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (0, 0, 0)

        self.ship_speed = 5
        self.bullet_speed = 10
        self.alien_speed = 2