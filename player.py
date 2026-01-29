import pygame
import math
from settings import *

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0.0001
        self.speed = 3

    def move(self, map_obj):
        keys = pygame.key.get_pressed()
        sin_a = math.sin(self.angle)
        cos_a = math.cos(self.angle)

        dx, dy = 0, 0
        if keys[pygame.K_UP]:
            dx += self.speed * cos_a
            dy += self.speed * sin_a
        if keys[pygame.K_DOWN]:
            dx -= self.speed * cos_a
            dy -= self.speed * sin_a
        if keys[pygame.K_LEFT]:
            self.angle -= 0.05
        if keys[pygame.K_RIGHT]:
            self.angle += 0.05

        self.angle %= 2 * math.pi

        # Simple collision detection
        if map_obj.get_tile(self.x + dx * 5, self.y) == 0:
            self.x += dx
        if map_obj.get_tile(self.x, self.y + dy * 5) == 0:
            self.y += dy

    def draw_minimap(self, screen):
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), 5)
        pygame.draw.line(screen, YELLOW, (self.x, self.y),
                         (self.x + math.cos(self.angle) * 30, self.y + math.sin(self.angle) * 30))
