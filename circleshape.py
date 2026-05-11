import pygame
from typing import Any


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: Any = None

    position: pygame.Vector2
    velocity: pygame.Vector2
    radius: float

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if self.containers:
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # sub-classes must override
        pass

    def update(self, dt: float) -> None:
        # sub-classes must override
        pass

    def collision_check(self, other: "CircleShape") -> bool:
        distance = self.position.distance_to(other.position)
        collision_happens = distance <= self.radius + other.radius
        return collision_happens
