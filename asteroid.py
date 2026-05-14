import pygame
from circleshape import CircleShape
import random
from constants import ASTEROID_MIN_RADIUS
from typing import override


class Asteroid(CircleShape):
    kind: int

    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)
        self.kind = round(self.radius / ASTEROID_MIN_RADIUS)
        if self.kind not in [1, 2, 3]:
            self.kind = 1

    @override
    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    @override
    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        rand_angle = random.uniform(20, 50)
        new_velocity_1 = self.velocity.rotate(rand_angle)
        new_velocity_2 = self.velocity.rotate(-rand_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_1.velocity = new_velocity_1 * 1.2
        new_asteroid_2.velocity = new_velocity_2 * 1.2
