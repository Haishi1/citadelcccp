import sys
import pygame
from settings import *
from map_engine import Map
from player import Player
from raycasting import Raycaster
from enemy import Enemy
from sprite_renderer import SpriteRenderer

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.map = Map("level1.map")
        self.player = Player(100, 100)
        self.raycaster = Raycaster(self)
        self.enemies = [Enemy(200, 200), Enemy(300, 400)]
        self.sprite_renderer = SpriteRenderer(self)
        self.state = 'MENU'
        self.show_minimap = True
        self.font = pygame.font.SysFont('Arial', 32)

    def draw_menu(self):
        self.screen.fill(DARKGRAY)
        title = self.font.render('Raycasting Game', True, WHITE)
        self.screen.blit(title, (HALF_WIDTH - title.get_width() // 2, 100))

        start_btn = pygame.Rect(HALF_WIDTH - 100, 200, 200, 50)
        pygame.draw.rect(self.screen, GRAY, start_btn)
        start_text = self.font.render('Start', True, WHITE)
        self.screen.blit(start_text, (start_btn.centerx - start_text.get_width() // 2, start_btn.centery - start_text.get_height() // 2))

        settings_btn = pygame.Rect(HALF_WIDTH - 100, 270, 200, 50)
        pygame.draw.rect(self.screen, GRAY, settings_btn)
        settings_text = self.font.render('Settings', True, WHITE)
        self.screen.blit(settings_text, (settings_btn.centerx - settings_text.get_width() // 2, settings_btn.centery - settings_text.get_height() // 2))

        quit_btn = pygame.Rect(HALF_WIDTH - 100, 340, 200, 50)
        pygame.draw.rect(self.screen, GRAY, quit_btn)
        quit_text = self.font.render('Quit', True, WHITE)
        self.screen.blit(quit_text, (quit_btn.centerx - quit_text.get_width() // 2, quit_btn.centery - quit_text.get_height() // 2))

        return start_btn, settings_btn, quit_btn

    def draw_minimap(self):
        # Draw a small minimap directly
        mx, my = 128, 128
        mini_tile_w = mx / self.map.width
        mini_tile_h = my / self.map.height

        for y in range(self.map.height):
            for x in range(self.map.width):
                tile = self.map.map_data[y * self.map.width + x]
                color = LIGHTGRAY if tile > 0 else GRAY
                pygame.draw.rect(self.screen, color, (x * mini_tile_w, y * mini_tile_h, mini_tile_w - 1, mini_tile_h - 1))

        # Draw player on minimap
        px = (self.player.x / (self.map.width * TILE_SIZE)) * mx
        py = (self.player.y / (self.map.height * TILE_SIZE)) * my
        pygame.draw.circle(self.screen, YELLOW, (int(px), int(py)), 3)

    def draw_settings(self):
        self.screen.fill(DARKGRAY)
        title = self.font.render('Settings', True, WHITE)
        self.screen.blit(title, (HALF_WIDTH - title.get_width() // 2, 100))

        map_btn = pygame.Rect(HALF_WIDTH - 150, 200, 300, 50)
        pygame.draw.rect(self.screen, GRAY, map_btn)
        map_status = 'On' if self.show_minimap else 'Off'
        map_text = self.font.render(f'Minimap: {map_status}', True, WHITE)
        self.screen.blit(map_text, (map_btn.centerx - map_text.get_width() // 2, map_btn.centery - map_text.get_height() // 2))

        back_btn = pygame.Rect(HALF_WIDTH - 100, 300, 200, 50)
        pygame.draw.rect(self.screen, GRAY, back_btn)
        back_text = self.font.render('Back', True, WHITE)
        self.screen.blit(back_text, (back_btn.centerx - back_text.get_width() // 2, back_btn.centery - back_text.get_height() // 2))

        return map_btn, back_btn

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if self.state == 'MENU':
                        start_btn, settings_btn, quit_btn = self.draw_menu()
                        if start_btn.collidepoint(mouse_pos):
                            self.state = 'PLAYING'
                        elif settings_btn.collidepoint(mouse_pos):
                            self.state = 'SETTINGS'
                        elif quit_btn.collidepoint(mouse_pos):
                            pygame.quit()
                            sys.exit()
                    elif self.state == 'SETTINGS':
                        map_btn, back_btn = self.draw_settings()
                        if map_btn.collidepoint(mouse_pos):
                            self.show_minimap = not self.show_minimap
                        elif back_btn.collidepoint(mouse_pos):
                            self.state = 'MENU'

            if self.state == 'MENU':
                self.draw_menu()
            elif self.state == 'SETTINGS':
                self.draw_settings()
            elif self.state == 'PLAYING':
                self.player.move(self.map)
                for enemy in self.enemies:
                    enemy.update(self.player, self.map)

                self.screen.fill(BLACK)
                # Background
                pygame.draw.rect(self.screen, (100, 100, 100), (0, 0, SCREEN_WIDTH, HALF_HEIGHT))
                pygame.draw.rect(self.screen, (50, 50, 50), (0, HALF_HEIGHT, SCREEN_WIDTH, HALF_HEIGHT))

                self.raycaster.render()
                self.sprite_renderer.render()

                if self.show_minimap:
                    self.draw_minimap()

            pygame.display.flip()
            self.clock.tick(FPS)

if __name__ == '__main__':
    game = Game()
    game.run()
