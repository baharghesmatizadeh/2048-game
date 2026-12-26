
# -------------------- GRID SETTINGS --------------------

ROWS = 4
COLS = 4

WIDTH = 600
HEIGHT = 720

FPS = 60

CELL_SIZE = 115
CELL_GAP = 10

GRID_WIDTH = COLS * CELL_SIZE + (COLS + 1) * CELL_GAP
GRID_HEIGHT = ROWS * CELL_SIZE + (ROWS + 1) * CELL_GAP

GRID_X = (WIDTH - GRID_WIDTH) // 2
GRID_Y = 190

ANIMATION_DURATION = 180


# -------------------- CYBER GLITCH COLORS --------------------

BG_COLOR = (8, 7, 18)
CELL_COLOR = (24, 18, 42)

TEXT_COLOR = (255, 255, 255)
SCORE_COLOR = (0, 255, 255)

NEON_CYAN = (0, 245, 255)
NEON_PURPLE = (176, 38, 255)
NEON_PINK = (255, 35, 135)

WHITE = (255, 255, 255)

BUTTON_COLOR = (37, 20, 65)
BUTTON_HOVER_COLOR = (100, 25, 145)
BUTTON_TEXT_COLOR = (0, 255, 255)


# -------------------- TILE COLORS --------------------

TILE_COLORS = {
    0: (24, 18, 42),

    # Purple shades
    2: (65, 35, 145),
    4: (85, 40, 185),

    # Electric blue
    8: (0, 85, 190),
    16: (0, 115, 225),

    # Neon purple
    32: (125, 25, 210),
    64: (165, 20, 220),

    # Pink shades
    128: (210, 15, 165),
    256: (240, 10, 145),

    # Electric blue / cyan
    512: (0, 125, 220),

    # Neon pink
    1024: (255, 15, 115),

    # Golden neon
    2048: (255, 185, 0)
}


# -------------------- TILE TEXT COLORS --------------------

TILE_TEXT_COLORS = {
    0: WHITE,
    2: WHITE,
    4: WHITE,
    8: (180, 255, 255),
    16: WHITE,
    32: WHITE,
    64: WHITE,
    128: WHITE,
    256: WHITE,
    512: WHITE,
    1024: WHITE,
    2048: (255, 255, 255)
}
