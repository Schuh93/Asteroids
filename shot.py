import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS
from typing import override


class Shot(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x, y, SHOT_RADIUS)

    @override
    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    @override
    def update(self, dt: float):
        self.position += self.velocity * dt
