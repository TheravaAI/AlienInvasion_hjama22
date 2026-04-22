"""
Alien Invasion - Milestone 1
Author: Hibo Jama
Purpose: Create a side-scrolling ship that moves up and down and fires bullets horizontally.
Starter Code: Based on starter repo provided by instructor https://github.com/RedBeard41/alien_Invasion_starter.git
Date: 04/14/2026
"""

import sys
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Alien Invasion")

ship = pygame.Rect(50, 250, 50, 50)

bullets = []

aliens = []

WHITE = (255, 255, 255)
RED = (255, 0, 0)

moving_up = False
moving_down = False

clock = pygame.time.Clock()

for i in range(5):
    alien = pygame.Rect(750, i * 100 + 50, 40, 40)
    aliens.append(alien)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                moving_up = True
            if event.key == pygame.K_DOWN:
                moving_down = True
            if event.key == pygame.K_SPACE:
                bullet = pygame.Rect(ship.right, ship.centery, 10, 5)
                bullets.append(bullet)

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                moving_up = False
            if event.key == pygame.K_DOWN:
                moving_down = False

    if moving_up:
        ship.y -= 5
    if moving_down:
        ship.y += 5

    for bullet in bullets:
        bullet.x += 10

    for alien in aliens:
        alien.x -= 2

    for bullet in bullets[:]:
        for alien in aliens[:]:
            if bullet.colliderect(alien):
                bullets.remove(bullet)
                aliens.remove(alien)
                break


    for alien in aliens:
        if ship.colliderect(alien):
            print("Game Over")
            sys.exit()


    for alien in aliens:
        if alien.x <= 0:
            print("Game Over")
            sys.exit()

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, WHITE, ship)

    for bullet in bullets:
        pygame.draw.rect(screen, RED, bullet)
    for alien in aliens:
        pygame.draw.rect(screen, (0, 255, 0), alien)

    pygame.display.flip()
    clock.tick(60)