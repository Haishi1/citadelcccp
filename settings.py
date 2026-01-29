import math

# Screen settings
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 512
HALF_WIDTH = SCREEN_WIDTH // 2
HALF_HEIGHT = SCREEN_HEIGHT // 2
FPS = 30

# Raycasting settings
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = 120
DELTA_ANGLE = FOV / NUM_RAYS
MAX_DEPTH = 20 * 64 # Default max depth, will be updated based on map size
TILE_SIZE = 64

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
DARKGRAY = (30, 30, 30)
GRAY = (80, 80, 80)
LIGHTGRAY = (200, 200, 200)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
