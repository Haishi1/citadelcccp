import pygame
import math
import brick
from settings import *

def get_textures():
    textures = {
        1: pygame.Surface((32, 32)),
        2: pygame.Surface((32, 32)),
        3: pygame.Surface((32, 32))
    }

    for y in range(32):
        for x in range(32):
            c1 = brick.brickText[y * 32 + x] * 255
            textures[1].set_at((x, y), (c1, c1, c1))

            c2 = brick.someText[y * 32 + x] * 255
            textures[2].set_at((x, y), (c2, c2, c2))

            c3 = brick.soText[y * 32 + x] * 255
            textures[3].set_at((x, y), (c3, c3, c3))

    return textures

class Raycaster:
    def __init__(self, game):
        self.game = game
        self.textures = get_textures()
        self.depth_buffer = [0] * NUM_RAYS

    def render(self):
        px, py = self.game.player.x, self.game.player.y
        start_angle = self.game.player.angle - HALF_FOV

        for r in range(NUM_RAYS):
            angle = start_angle + r * DELTA_ANGLE
            angle %= 2 * math.pi

            # DDA Algorithm
            # Horizontal intersections
            dof = 0
            distH = 1000000
            hx, hy = px, py
            if angle == 0 or angle == math.pi:
                dof = 8
            elif angle > math.pi: # Looking up
                ry = (int(py) // TILE_SIZE) * TILE_SIZE - 0.0001
                rx = (py - ry) * (-1 / math.tan(angle)) + px
                yo = -TILE_SIZE
                xo = -yo * (-1 / math.tan(angle))
            else: # Looking down
                ry = (int(py) // TILE_SIZE) * TILE_SIZE + TILE_SIZE
                rx = (py - ry) * (-1 / math.tan(angle)) + px
                yo = TILE_SIZE
                xo = -yo * (-1 / math.tan(angle))

            while dof < max(self.game.map.width, self.game.map.height):
                mx, my = int(rx) // TILE_SIZE, int(ry) // TILE_SIZE
                if 0 <= mx < self.game.map.width and 0 <= my < self.game.map.height and self.game.map.map_data[my * self.game.map.width + mx] > 0:
                    hx, hy = rx, ry
                    distH = math.hypot(px - hx, py - hy)
                    tileH = self.game.map.map_data[my * self.game.map.width + mx]
                    break
                rx += xo
                ry += yo
                dof += 1

            # Vertical intersections
            dof = 0
            distV = 1000000
            vx, vy = px, py
            if angle == math.pi / 2 or angle == 3 * math.pi / 2:
                dof = 8
            elif angle > math.pi / 2 and angle < 3 * math.pi / 2: # Looking left
                rx = (int(px) // TILE_SIZE) * TILE_SIZE - 0.0001
                ry = (px - rx) * (-math.tan(angle)) + py
                xo = -TILE_SIZE
                yo = -xo * (-math.tan(angle))
            else: # Looking right
                rx = (int(px) // TILE_SIZE) * TILE_SIZE + TILE_SIZE
                ry = (px - rx) * (-math.tan(angle)) + py
                xo = TILE_SIZE
                yo = -xo * (-math.tan(angle))

            while dof < max(self.game.map.width, self.game.map.height):
                mx, my = int(rx) // TILE_SIZE, int(ry) // TILE_SIZE
                if 0 <= mx < self.game.map.width and 0 <= my < self.game.map.height and self.game.map.map_data[my * self.game.map.width + mx] > 0:
                    vx, vy = rx, ry
                    distV = math.hypot(px - vx, py - vy)
                    tileV = self.game.map.map_data[my * self.game.map.width + mx]
                    break
                rx += xo
                ry += yo
                dof += 1

            # Choose closest intersection
            if distH < distV:
                dist = distH
                tile = tileH
                texture_offset = int(hx) % TILE_SIZE
                shade = 1.0
            else:
                dist = distV
                tile = tileV
                texture_offset = int(vy) % TILE_SIZE
                shade = 0.7

            # Fix fish-eye effect
            ca = self.game.player.angle - angle
            dist *= math.cos(ca)

            # Save to depth buffer
            self.depth_buffer[r] = dist

            # Rendering
            line_height = (TILE_SIZE * SCREEN_HEIGHT) / (dist + 0.0001)

            # Texture rendering
            if tile in self.textures:
                texture = self.textures[tile]
                column = texture.subsurface(texture_offset // 2, 0, 1, 32) # Scale down texture offset to 32
                column = pygame.transform.scale(column, (int(SCREEN_WIDTH / NUM_RAYS) + 1, int(line_height)))

                # Apply shade
                if shade < 1.0:
                    shade_surface = pygame.Surface(column.get_size()).convert_alpha()
                    shade_surface.fill((0, 0, 0, int(255 * (1 - shade))))
                    column.blit(shade_surface, (0, 0))

                self.game.screen.blit(column, (r * (SCREEN_WIDTH / NUM_RAYS), HALF_HEIGHT - line_height // 2))
            else:
                pygame.draw.line(self.game.screen, RED, (r * (SCREEN_WIDTH / NUM_RAYS), HALF_HEIGHT - line_height // 2),
                                 (r * (SCREEN_WIDTH / NUM_RAYS), HALF_HEIGHT + line_height // 2), int(SCREEN_WIDTH / NUM_RAYS) + 1)
