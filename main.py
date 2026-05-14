import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCORE_COLOR, SCORE_POS
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from typing import Any
from game_stats import update_score


def main():
    pygame.init()
    pygame.font.init()
    font = pygame.font.SysFont("arial", 36)

    text_surface = font.render("0", True, SCORE_COLOR)
    text_rect = text_surface.get_rect(topright=SCORE_POS)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(text_surface, text_rect)
    clock = pygame.time.Clock()
    dt = 0.0

    updatable: pygame.sprite.Group[Any] = pygame.sprite.Group()
    drawable: pygame.sprite.Group[Any] = pygame.sprite.Group()
    asteroids: pygame.sprite.Group[Any] = pygame.sprite.Group()
    shots: pygame.sprite.Group[Any] = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    _asteroidfield = AsteroidField()

    score: int = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        for ast in asteroids:
            if ast.collision_check(player):
                print("Game over!")
                return

            for bullet in shots:
                if ast.collision_check(bullet):
                    score = update_score(score, ast.kind)
                    text_surface = font.render(f"{score}", True, SCORE_COLOR)
                    text_rect = text_surface.get_rect(topright=SCORE_POS)
                    ast.split()
                    bullet.kill()

        for d in drawable:
            d.draw(screen)

        screen.blit(text_surface, text_rect)

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
