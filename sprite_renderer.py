import pygame
import math
from settings import *

class SpriteRenderer:
    def __init__(self, game):
        self.game = game
        # For now use the same wall textures for enemies or a simple circle

    def render(self):
        px, py = self.game.player.x, self.game.player.y
        player_angle = self.game.player.angle

        for enemy in self.game.enemies:
            if not enemy.alive:
                continue

            dx = enemy.x - px
            dy = enemy.y - py
            dist = math.hypot(dx, dy)

            theta = math.atan2(dy, dx)
            gamma = theta - player_angle

            # Normalize gamma to [-pi, pi]
            while gamma < -math.pi: gamma += 2 * math.pi
            while gamma > math.pi: gamma -= 2 * math.pi

            # Check if in FOV
            if -HALF_FOV - 0.2 < gamma < HALF_FOV + 0.2:
                screen_x = (gamma / FOV + 0.5) * SCREEN_WIDTH
                sprite_height = (TILE_SIZE * SCREEN_HEIGHT) / (dist + 0.0001)

                # Render the sprite column by column for correct occlusion
                sprite_width = sprite_height // 2
                start_x = int(screen_x - sprite_width // 2)
                end_x = int(screen_x + sprite_width // 2)

                for x in range(start_x, end_x):
                    # Check if x is on screen
                    if 0 <= x < SCREEN_WIDTH:
                        # Find corresponding ray index
                        # Use the same NUM_RAYS as raycaster
                        ray_idx = int(x / (SCREEN_WIDTH / NUM_RAYS))
                        if 0 <= ray_idx < NUM_RAYS:
                            if self.game.raycaster.depth_buffer[ray_idx] > dist:
                                # Draw a vertical line for the sprite column
                                pygame.draw.line(self.game.screen, (255, 0, 255),
                                                 (x, HALF_HEIGHT - sprite_height // 4),
                                                 (x, HALF_HEIGHT + sprite_height // 4))
