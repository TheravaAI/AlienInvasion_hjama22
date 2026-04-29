"""
Alien Invasion - Milestone 1
Author: Hibo Jama
Purpose: Side scrolling shooter game with ship, bullets, and aliens
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter.git
Date: 04/14/2026
"""

import sys
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien


def run_game():
    pygame.init()

    settings = Settings()

    screen = pygame.display.set_mode(
        (settings.screen_width, settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")

    ship = Ship(settings)
    bullets = []
    aliens = []

    game_active = False
    score = 0
    lives = 3
    high_score = 0

    font = pygame.font.SysFont(None, 36)

    play_button = pygame.Rect(300, 250, 200, 50)

    clock = pygame.time.Clock()

    for i in range(5):
        aliens.append(Alien(settings, 750, i * 100 + 50))

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    ship.moving_down = True
                elif event.key == pygame.K_SPACE and game_active:
                    bullets.append(Bullet(settings, ship))

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    ship.moving_up = False
                elif event.key == pygame.K_DOWN:
                    ship.moving_down = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not game_active and play_button.collidepoint(event.pos):
                    game_active = True
                    pygame.mouse.set_visible(False)

                    aliens.clear()
                    bullets.clear()

                    for i in range(5):
                        aliens.append(Alien(settings, 750, i * 100 + 50))

                    ship.rect.y = 250
                    score = 0
                    lives = 3

        if game_active:

            ship.update()

            for bullet in bullets:
                bullet.update()

            for alien in aliens:
                alien.update()

            for bullet in bullets[:]:
                for alien in aliens[:]:
                    if bullet.rect.colliderect(alien.rect):
                        bullets.remove(bullet)
                        aliens.remove(alien)
                        score += 10

                        if score > high_score:
                            high_score = score

                        break

            if len(aliens) == 0:
                game_active = False
                pygame.mouse.set_visible(True)

            for alien in aliens:
                if ship.rect.colliderect(alien.rect) or alien.rect.x <= 0:
                    lives -= 1
                    game_active = False
                    pygame.mouse.set_visible(True)

                    if lives <= 0:
                        lives = 0
                    break

        screen.fill(settings.bg_color)

        if not game_active:
            pygame.draw.rect(screen, (0, 200, 0), play_button)

            text = font.render("Play", True, (255, 255, 255))
            screen.blit(text, (play_button.x + 60, play_button.y + 10))

            if len(aliens) == 0:
                win_text = font.render("You Win!", True, (255, 255, 255))
                screen.blit(win_text, (330, 200))

            if lives == 0:
                lose_text = font.render("Game Over", True, (255, 255, 255))
                screen.blit(lose_text, (320, 200))

        ship.draw(screen)

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
        high_score_text = font.render(f"High Score: {high_score}", True, (255, 255, 255))

        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (10, 40))
        screen.blit(high_score_text, (10, 70))

        if game_active:
            for bullet in bullets:
                bullet.draw(screen)

            for alien in aliens:
                alien.draw(screen)

        pygame.display.flip()
        clock.tick(60)


run_game()