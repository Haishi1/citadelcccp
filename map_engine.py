import pygame
from settings import *

class Map:
    def __init__(self, filename=None):
        self.map_data = []
        self.width = 0
        self.height = 0
        if filename:
            self.load_map(filename)
        else:
            # Default map from original main.py
            self.width = 8
            self.height = 8
            self.map_data = [
                1, 1, 1, 2, 1, 1, 1, 1,
                2, 0, 0, 0, 1, 0, 0, 1,
                1, 2, 1, 0, 1, 0, 1, 1,
                1, 0, 0, 0, 0, 0, 0, 1,
                1, 0, 0, 0, 0, 1, 0, 1,
                1, 3, 1, 0, 0, 0, 0, 1,
                1, 0, 3, 0, 0, 2, 0, 1,
                1, 1, 1, 1, 1, 1, 1, 1
            ]

    def load_map(self, filename):
        with open(filename, 'r') as f:
            lines = f.readlines()
            self.width = int(lines[0].strip())
            self.height = int(lines[1].strip())
            self.map_data = []
            for line in lines[2:]:
                self.map_data.extend([int(x) for x in line.split()])

    def get_tile(self, x, y):
        mx = int(x // TILE_SIZE)
        my = int(y // TILE_SIZE)
        if 0 <= mx < self.width and 0 <= my < self.height:
            return self.map_data[my * self.width + mx]
        return 1 # Treat out of bounds as wall

    def draw_minimap(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                tile = self.map_data[y * self.width + x]
                color = LIGHTGRAY if tile > 0 else GRAY
                pygame.draw.rect(screen, color, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE - 2, TILE_SIZE - 2))
