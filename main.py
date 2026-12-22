
import pygame
import sys
import random

from settings import (
    ROWS, COLS, WIDTH, HEIGHT, FPS,
    GRID_X, GRID_Y, CELL_SIZE, CELL_GAP,
    BG_COLOR, CELL_COLOR, TILE_COLORS,
    TEXT_COLOR, SCORE_COLOR
)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048 Game")

clock = pygame.time.Clock()

score = 0
game_over = False

font = pygame.font.SysFont("arial", 35, bold=True)
score_font = pygame.font.SysFont("arial", 30, bold=True)
game_over_font = pygame.font.SysFont("arial", 48, bold=True)


# Create Grid
def create_grid():
    return [[0 for col in range(COLS)] for row in range(ROWS)]


grid = create_grid()


# Add random tile
def add_tile():
    empty_cells = []

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == 0:
                empty_cells.append((row, col))

    if empty_cells:
        row, col = random.choice(empty_cells)
        grid[row][col] = random.choice([2, 2, 2, 4])


# Draw a single tile
def draw_tile(value, x, y):

    color = TILE_COLORS.get(value, (60, 58, 50))

    pygame.draw.rect(
        screen,
        color,
        (x, y, CELL_SIZE, CELL_SIZE),
        border_radius=5
    )

    if value != 0:
        text = font.render(str(value), True, TEXT_COLOR)

        text_rect = text.get_rect(
            center=(
                x + CELL_SIZE // 2,
                y + CELL_SIZE // 2
            )
        )

        screen.blit(text, text_rect)


# Draw empty grid
def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):

            x = GRID_X + col * (CELL_SIZE + CELL_GAP)
            y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

            pygame.draw.rect(
                screen,
                CELL_COLOR,
                (x, y, CELL_SIZE, CELL_SIZE),
                border_radius=5
            )


# Draw all tiles
def draw_tiles():
    for row in range(ROWS):
        for col in range(COLS):

            value = grid[row][col]

            x = GRID_X + col * (CELL_SIZE + CELL_GAP)
            y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

            if value != 0:
                draw_tile(value, x, y)


# Draw score
def draw_score():
    text = score_font.render(
        f"Score: {score}",
        True,
        SCORE_COLOR
    )

    screen.blit(text, (GRID_X, GRID_Y - 55))


# Calculate movement
def calculate_move(direction):
    global score

    new_grid = create_grid()
    animations = []

    for line in range(ROWS):

        positions = []

        if direction == "left":
            positions = [(line, col) for col in range(COLS)]

        elif direction == "right":
            positions = [(line, col) for col in range(COLS - 1, -1, -1)]

        elif direction == "up":
            positions = [(row, line) for row in range(ROWS)]

        elif direction == "down":
            positions = [(row, line) for row in range(ROWS - 1, -1, -1)]

        numbers = []

        for row, col in positions:
            if grid[row][col] != 0:
                numbers.append((grid[row][col], row, col))

        i = 0
        destination = 0

        while i < len(numbers):

            value, old_row, old_col = numbers[i]

            # Merge equal tiles
            if (
                i + 1 < len(numbers)
                and value == numbers[i + 1][0]
            ):

                new_value = value * 2

                next_value, next_row, next_col = numbers[i + 1]

                animations.append((
                    value, old_row, old_col,
                    positions[destination][0],
                    positions[destination][1]
                ))

                animations.append((
                    next_value, next_row, next_col,
                    positions[destination][0],
                    positions[destination][1]
                ))

                new_grid[
                    positions[destination][0]
                ][
                    positions[destination][1]
                ] = new_value

                score += new_value

                i += 2

            else:

                animations.append((
                    value, old_row, old_col,
                    positions[destination][0],
                    positions[destination][1]
                ))

                new_grid[
                    positions[destination][0]
                ][
                    positions[destination][1]
                ] = value

                i += 1

            destination += 1

    changed = new_grid != grid

    return new_grid, animations, changed


# Animate movement
def animate_move(animations):

    duration = 160
    start_time = pygame.time.get_ticks()

    animating = True

    while animating:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        current_time = pygame.time.get_ticks()

        progress = min(
            (current_time - start_time) / duration,
            1
        )

        # Smooth animation
        smooth = progress * progress * (3 - 2 * progress)

        screen.fill(BG_COLOR)

        draw_score()
        draw_grid()

        for item in animations:

            value, old_row, old_col, new_row, new_col = item

            start_x = GRID_X + old_col * (CELL_SIZE + CELL_GAP)
            start_y = GRID_Y + old_row * (CELL_SIZE + CELL_GAP)

            end_x = GRID_X + new_col * (CELL_SIZE + CELL_GAP)
            end_y = GRID_Y + new_row * (CELL_SIZE + CELL_GAP)

            x = start_x + (end_x - start_x) * smooth
            y = start_y + (end_y - start_y) * smooth

            draw_tile(value, int(x), int(y))

        pygame.display.update()

        if progress >= 1:
            animating = False

        clock.tick(FPS)


# Check Game Over
def check_game_over():

    for row in range(ROWS):
        for col in range(COLS):

            if grid[row][col] == 0:
                return False

            # Check right neighbor
            if col + 1 < COLS:
                if grid[row][col] == grid[row][col + 1]:
                    return False

            # Check bottom neighbor
            if row + 1 < ROWS:
                if grid[row][col] == grid[row + 1][col]:
                    return False

    return True


# Draw Game Over screen
def draw_game_over():

    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((40, 35, 30))

    screen.blit(overlay, (0, 0))

    text = game_over_font.render(
        "GAME OVER",
        True,
        (255, 255, 255)
    )

    text_rect = text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 - 25)
    )

    screen.blit(text, text_rect)

    restart_text = score_font.render(
        "Press R to Restart",
        True,
        (255, 255, 255)
    )

    restart_rect = restart_text.get_rect(
        center=(WIDTH // 2, HEIGHT // 2 + 40)
    )

    screen.blit(restart_text, restart_rect)


# Restart game
def restart_game():
    global grid, score, game_over

    grid = create_grid()
    score = 0
    game_over = False

    add_tile()
    add_tile()


# Initial tiles
add_tile()
add_tile()


# Main game loop
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:
                restart_game()

            elif not game_over:

                direction = None

                if event.key == pygame.K_LEFT:
                    direction = "left"

                elif event.key == pygame.K_RIGHT:
                    direction = "right"

                elif event.key == pygame.K_UP:
                    direction = "up"

                elif event.key == pygame.K_DOWN:
                    direction = "down"

                if direction:

                    new_grid, animations, changed = calculate_move(direction)

                    if changed:

                        animate_move(animations)

                        grid = new_grid

                        add_tile()

                        game_over = check_game_over()

    screen.fill(BG_COLOR)

    draw_score()
    draw_grid()
    draw_tiles()

    if game_over:
        draw_game_over()

    pygame.display.update()

    clock.tick(FPS)


pygame.quit()
sys.exit()
