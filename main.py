import pygame
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    SCORE_COLOR,
    SCORE_POS,
    GAME_STATE,
    GAME_OVER_COLOR,
    GAME_OVER_POS,
)
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from typing import Any
from game_stats import update_score


def setup_game():
    updatable: pygame.sprite.Group[Any] = pygame.sprite.Group()
    drawable: pygame.sprite.Group[Any] = pygame.sprite.Group()
    asteroids: pygame.sprite.Group[Any] = pygame.sprite.Group()
    shots: pygame.sprite.Group[Any] = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    return updatable, drawable, asteroids, shots, player, asteroidfield


def main():
    game_state = GAME_STATE.GAME
    pygame.init()
    pygame.font.init()
    score_font = pygame.font.SysFont("arial", 36)
    game_over_font = pygame.font.SysFont("arial", 50)
    try_again_font = pygame.font.SysFont("arial", 20)

    text_surface = score_font.render("0", True, SCORE_COLOR)
    text_rect = text_surface.get_rect(topright=SCORE_POS)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(text_surface, text_rect)
    clock = pygame.time.Clock()
    dt = 0.0

    updatable, drawable, asteroids, shots, player, _asteroidfield = setup_game()

    score: int = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if game_state == GAME_STATE.GAMEOVER:
                    if event.key == pygame.K_q:
                        return
                    if event.key == pygame.K_r:
                        game_state = GAME_STATE.GAME
                        (
                            updatable,
                            drawable,
                            asteroids,
                            shots,
                            player,
                            _asteroidfield,
                        ) = setup_game()
                        score = 0
                        text_surface = score_font.render(f"{score}", True, SCORE_COLOR)
                        text_rect = text_surface.get_rect(topright=SCORE_POS)

        screen.fill("black")

        match game_state:
            case GAME_STATE.GAME:
                updatable.update(dt)

                for ast in asteroids:
                    if ast.collision_check(player):
                        game_state = GAME_STATE.GAMEOVER
                        break

                    for bullet in shots:
                        if ast.collision_check(bullet):
                            score = update_score(score, ast.kind)
                            text_surface = score_font.render(
                                f"{score}", True, SCORE_COLOR
                            )
                            text_rect = text_surface.get_rect(topright=SCORE_POS)
                            ast.split()
                            bullet.kill()

                for d in drawable:
                    d.draw(screen)

                screen.blit(text_surface, text_rect)

            case GAME_STATE.GAMEOVER:
                game_over_surface = game_over_font.render(
                    "GAME OVER", True, GAME_OVER_COLOR
                )
                game_over_rect = game_over_surface.get_rect(center=GAME_OVER_POS)

                score_surface = score_font.render(f"Score: {score}", True, SCORE_COLOR)
                score_rect = score_surface.get_rect(midtop=game_over_rect.midbottom)

                try_again_surface = try_again_font.render(
                    "Restart: R, Quit: Q", True, GAME_OVER_COLOR
                )
                try_again_rect = try_again_surface.get_rect(midtop=score_rect.midbottom)

                screen.blit(game_over_surface, game_over_rect)
                screen.blit(score_surface, score_rect)
                screen.blit(try_again_surface, try_again_rect)

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
