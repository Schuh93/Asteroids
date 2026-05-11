import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from typing import Any


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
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

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        for ast in asteroids:
            if ast.collision_check(player):
                print("Game over!")
                exit(0)

        for ast in asteroids:
            for bullet in shots:
                if ast.collision_check(bullet):
                    ast.split()
                    bullet.kill()

        for d in drawable:
            d.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
