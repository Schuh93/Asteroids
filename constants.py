from typing import Final
from enum import Enum

SCREEN_WIDTH: Final = 1280
SCREEN_HEIGHT: Final = 720

ASTEROID_MIN_RADIUS: Final = 20
ASTEROID_KINDS: Final = 3
ASTEROID_SPAWN_RATE: Final = 0.8  # seconds
ASTEROID_MAX_RADIUS: Final = ASTEROID_MIN_RADIUS * ASTEROID_KINDS

PLAYER_RADIUS: Final = 20
PLAYER_TURN_SPEED: Final = 300
PLAYER_SPEED: Final = 200
PLAYER_SHOOT_SPEED: Final = 500
PLAYER_SHOOT_COOLDOWN: Final = 0.3

SHOT_RADIUS: Final = 5

SCORE_MAP: Final[dict[int, int]] = {
    1: 5,  # Small
    2: 3,  # Medium
    3: 1,  # Large
}
SCORE_COLOR: Final = (102, 255, 178)
SCORE_POS: Final = (SCREEN_WIDTH - 20, 20)

GAME_STATE = Enum("game_state", ["GAME", "GAMEOVER"])

GAME_OVER_COLOR: Final = (255, 255, 255)
GAME_OVER_POS: Final = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
