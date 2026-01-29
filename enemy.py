import pygame
import math
from settings import *

class Enemy:
    def __init__(self, x, y, texture_id=1):
        self.x = x
        self.y = y
        self.texture_id = texture_id
        self.alive = True

    def update(self, player, map_obj):
        # Basic AI: move towards player if close
        dist = math.hypot(player.x - self.x, player.y - self.y)
        if 50 < dist < 300:
            angle = math.atan2(player.y - self.y, player.x - self.x)
            dx = math.cos(angle) * 1
            dy = math.sin(angle) * 1

            # Simple collision detection for enemies
            if map_obj.get_tile(self.x + dx * 10, self.y) == 0:
                self.x += dx
            if map_obj.get_tile(self.x, self.y + dy * 10) == 0:
                self.y += dy
