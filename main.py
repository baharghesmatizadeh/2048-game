
import pygame
import random
import math

from settings import *
from leaderboard import (
    get_personal_best,
    get_top_players,
    update_score
)


# -------------------- INITIALIZATION --------------------

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NEON 2048 // CYBER GLITCH")

clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 30, bold=True)
small_font = pygame.font.SysFont("arial", 18, bold=True)
title_font = pygame.font.SysFont("arial", 55, bold=True)
tile_font_cache = {}

running = True
game_state = "login"

name_input = ""
player_name = ""
personal_best = 0
best_tile = 0

grid = []
score = 0
game_over = False

confetti = []

# Buttons
restart_rect = pygame.Rect(WIDTH - 155, 105, 125, 42)
start_rect = pygame.Rect(190, 275, 220, 55)
input_rect = pygame.Rect(130, 210, 340, 48)

# Confetti colors
CONFETTI_COLORS = [
    NEON_CYAN,
    NEON_PURPLE,
    NEON_PINK,
    WHITE,
    (255, 220, 70)
]


# -------------------- BACKGROUND EFFECTS --------------------

def draw_background():
    screen.fill(BG_COLOR)

    # Subtle digital grid
    for x in range(0, WIDTH, 30):
        pygame.draw.line(
            screen,
            (17, 15, 35),
            (x, 0),
            (x, HEIGHT),
            1
        )

    for y in range(0, HEIGHT, 30):
        pygame.draw.line(
            screen,
            (17, 15, 35),
            (0, y),
            (WIDTH, y),
            1
        )

    # Decorative neon lines
    pygame.draw.line(
        screen,
        NEON_PURPLE,
        (25, 165),
        (WIDTH - 25, 165),
        1
    )

    pygame.draw.line(
        screen,
        NEON_CYAN,
        (25, 170),
        (WIDTH - 25, 170),
        1
    )


def draw_glitch_title():
    title = "NEON 2048"

    # Colored shadow layers
    draw_text(
        title,
        title_font,
        NEON_PINK,
        WIDTH // 2 - 3,
        65,
        center=True
    )

    draw_text(
        title,
        title_font,
        NEON_CYAN,
        WIDTH // 2 + 3,
        65,
        center=True
    )

    draw_text(
        title,
        title_font,
        WHITE,
        WIDTH // 2,
        65,
        center=True
    )

    draw_text(
        "// CYBER GLITCH SYSTEM",
        small_font,
        NEON_PURPLE,
        WIDTH // 2,
        112,
        center=True
    )


def draw_glitch_lines():
    # Decorative scan lines
    for y in range(0, HEIGHT, 5):
        pygame.draw.line(
            screen,
            (14, 12, 28),
            (0, y),
            (WIDTH, y),
            1
        )


# -------------------- TEXT --------------------

def draw_text(text, font_type, color, x, y, center=False):
    image = font_type.render(str(text), True, color)
    rect = image.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    screen.blit(image, rect)


# -------------------- BUTTONS --------------------

def draw_button(rect, text):
    mouse_pos = pygame.mouse.get_pos()

    hovered = rect.collidepoint(mouse_pos)

    color = (
        BUTTON_HOVER_COLOR
        if hovered
        else BUTTON_COLOR
    )

    border_color = (
        NEON_PINK
        if hovered
        else NEON_CYAN
    )

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        border_color,
        rect,
        width=2,
        border_radius=8
    )

    draw_text(
        text,
        small_font,
        BUTTON_TEXT_COLOR,
        rect.centerx,
        rect.centery,
        center=True
    )


# -------------------- GRID --------------------

def create_grid():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]


def add_tile():
    empty_cells = []

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == 0:
                empty_cells.append((row, col))

    if empty_cells:
        row, col = random.choice(empty_cells)
        grid[row][col] = random.choice([2, 2, 2, 4])


# -------------------- TILE DRAWING --------------------

def draw_tile_at(value, x, y):
    color = TILE_COLORS.get(value, (255, 35, 135))

    tile_rect = pygame.Rect(
        int(x),
        int(y),
        CELL_SIZE,
        CELL_SIZE
    )

    # Dark tile background
    pygame.draw.rect(
        screen,
        color,
        tile_rect,
        border_radius=9
    )

    # Neon border
    border_color = NEON_CYAN

    if value >= 128:
        border_color = NEON_PINK

    if value >= 512:
        border_color = NEON_PURPLE

    pygame.draw.rect(
        screen,
        border_color,
        tile_rect,
        width=2,
        border_radius=9
    )

    if value == 0:
        return

    text_color = WHITE

    size = 38

    if value >= 1024:
        size = 26
    elif value >= 128:
        size = 32

    if size not in tile_font_cache:
        tile_font_cache[size] = pygame.font.SysFont(
            "arial",
            size,
            bold=True
        )

    current_font = tile_font_cache[size]

    draw_text(
        value,
        current_font,
        text_color,
        tile_rect.centerx,
        tile_rect.centery,
        center=True
    )


def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):

            x = GRID_X + col * (CELL_SIZE + CELL_GAP)
            y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

            rect = pygame.Rect(
                x,
                y,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(
                screen,
                CELL_COLOR,
                rect,
                border_radius=9
            )

            pygame.draw.rect(
                screen,
                (65, 35, 95),
                rect,
                width=1,
                border_radius=9
            )


def draw_tiles():
    for row in range(ROWS):
        for col in range(COLS):

            value = grid[row][col]

            if value != 0:
                x = GRID_X + col * (CELL_SIZE + CELL_GAP)
                y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

                draw_tile_at(value, x, y)


# -------------------- SCORE --------------------

def draw_score():
    draw_text(
        f"SCORE  {score}",
        small_font,
        NEON_CYAN,
        35,
        112
    )

    draw_text(
        f"BEST  {personal_best}",
        small_font,
        NEON_PINK,
        245,
        112
    )


# -------------------- LOGIN SCREEN --------------------

def draw_login_screen():
    draw_background()
    draw_glitch_title()

    draw_text(
        "PLAYER IDENTIFICATION",
        font,
        NEON_CYAN,
        WIDTH // 2,
        180,
        center=True
    )

    pygame.draw.rect(
        screen,
        (20, 16, 40),
        input_rect,
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        NEON_PURPLE,
        input_rect,
        width=2,
        border_radius=8
    )

    draw_text(
        name_input if name_input else "Enter your name...",
        small_font,
        WHITE if name_input else (130, 120, 155),
        input_rect.centerx,
        input_rect.centery,
        center=True
    )

    draw_button(start_rect, "START GAME")

    draw_text(
        "// TOP PLAYERS",
        font,
        NEON_PINK,
        WIDTH // 2,
        385,
        center=True
    )

    top_players = get_top_players(5)

    if not top_players:
        draw_text(
            "NO DATA FOUND",
            small_font,
            NEON_PURPLE,
            WIDTH // 2,
            440,
            center=True
        )

    else:
        for index, (name, high_score) in enumerate(top_players):

            line = f"{index + 1}. {name}  //  {high_score}"

            draw_text(
                line,
                small_font,
                WHITE,
                WIDTH // 2,
                435 + index * 35,
                center=True
            )

    if name_input.strip():

        old_best = get_personal_best(name_input.strip())

        draw_text(
            f"PREVIOUS BEST: {old_best}",
            small_font,
            NEON_CYAN,
            WIDTH // 2,
            645,
            center=True
        )

    draw_glitch_lines()


def start_game():
    global player_name
    global personal_best
    global best_tile
    global grid
    global score
    global game_over
    global confetti
    global game_state

    player_name = name_input.strip()

    if not player_name:
        return

    personal_best = get_personal_best(player_name)

    best_tile = 0

    grid = create_grid()
    score = 0
    game_over = False
    confetti = []

    add_tile()
    add_tile()

    game_state = "game"


# -------------------- MOVEMENT CALCULATION --------------------

def calculate_move(direction):
    new_grid = create_grid()

    animations = []
    gained_score = 0

    for line_index in range(ROWS):

        positions = []

        for position_index in range(COLS):

            if direction == "LEFT":
                row = line_index
                col = position_index

            elif direction == "RIGHT":
                row = line_index
                col = COLS - 1 - position_index

            elif direction == "UP":
                row = position_index
                col = line_index

            else:
                row = ROWS - 1 - position_index
                col = line_index

            positions.append((row, col))

        tiles = []

        for row, col in positions:
            if grid[row][col] != 0:
                tiles.append((grid[row][col], row, col))

        index = 0
        destination_index = 0

        while index < len(tiles):

            value, old_row, old_col = tiles[index]

            destination_row, destination_col = positions[
                destination_index
            ]

            if (
                index + 1 < len(tiles)
                and value == tiles[index + 1][0]
            ):

                second_value, second_row, second_col = tiles[
                    index + 1
                ]

                merged_value = value * 2

                new_grid[destination_row][destination_col] = merged_value

                gained_score += merged_value

                animations.append({
                    "value": value,
                    "start": (old_row, old_col),
                    "end": (destination_row, destination_col)
                })

                animations.append({
                    "value": second_value,
                    "start": (second_row, second_col),
                    "end": (destination_row, destination_col)
                })

                index += 2

            else:

                new_grid[destination_row][destination_col] = value

                animations.append({
                    "value": value,
                    "start": (old_row, old_col),
                    "end": (destination_row, destination_col)
                })

                index += 1

            destination_index += 1

    changed = new_grid != grid

    return changed, new_grid, animations, gained_score


# -------------------- ANIMATION --------------------

def animate_move(animations):
    global running

    start_time = pygame.time.get_ticks()

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return

        current_time = pygame.time.get_ticks()

        elapsed = current_time - start_time

        progress = min(elapsed / ANIMATION_DURATION, 1)

        smooth_progress = 1 - (1 - progress) ** 3

        draw_background()
        draw_score()
        draw_grid()

        for animation in animations:

            start_row, start_col = animation["start"]
            end_row, end_col = animation["end"]

            start_x = GRID_X + start_col * (
                CELL_SIZE + CELL_GAP
            )

            start_y = GRID_Y + start_row * (
                CELL_SIZE + CELL_GAP
            )

            end_x = GRID_X + end_col * (
                CELL_SIZE + CELL_GAP
            )

            end_y = GRID_Y + end_row * (
                CELL_SIZE + CELL_GAP
            )

            current_x = start_x + (
                end_x - start_x
            ) * smooth_progress

            current_y = start_y + (
                end_y - start_y
            ) * smooth_progress

            draw_tile_at(
                animation["value"],
                current_x,
                current_y
            )

        draw_button(restart_rect, "RESTART")

        update_confetti()
        draw_confetti()

        draw_glitch_lines()

        pygame.display.flip()

        clock.tick(FPS)

        if progress >= 1:
            break


# -------------------- HIGH SCORE AND TILE MILESTONE --------------------

def check_new_record():
    global best_tile

    current_best_tile = max(
        max(row) for row in grid
    )

    if current_best_tile > best_tile:
        best_tile = current_best_tile
        create_confetti()


# -------------------- CONFETTI --------------------

def create_confetti():
    global confetti

    for _ in range(180):

        particle = {
            "x": random.randint(0, WIDTH),
            "y": random.randint(-HEIGHT, 0),
            "speed": random.uniform(2, 4),
            "size": random.randint(5, 9),
            "color": random.choice(CONFETTI_COLORS),
            "angle": random.uniform(0, math.pi * 2),
            "rotation": random.uniform(-0.15, 0.15)
        }

        confetti.append(particle)


def update_confetti():
    global confetti

    for particle in confetti[:]:

        particle["y"] += particle["speed"]

        particle["x"] += math.sin(
            particle["angle"]
        ) * 2

        particle["angle"] += particle["rotation"]

        if particle["y"] > HEIGHT:
            confetti.remove(particle)


def draw_confetti():
    for particle in confetti:

        pygame.draw.rect(
            screen,
            particle["color"],
            (
                int(particle["x"]),
                int(particle["y"]),
                particle["size"],
                particle["size"] * 2
            )
        )


# -------------------- GAME OVER --------------------

def check_game_over():
    for row in range(ROWS):
        for col in range(COLS):

            if grid[row][col] == 0:
                return False

            if col < COLS - 1:
                if grid[row][col] == grid[row][col + 1]:
                    return False

            if row < ROWS - 1:
                if grid[row][col] == grid[row + 1][col]:
                    return False

    return True


def draw_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT))

    overlay.set_alpha(190)
    overlay.fill((5, 3, 15))

    screen.blit(overlay, (0, 0))

    draw_text(
        "SYSTEM FAILURE",
        title_font,
        NEON_PINK,
        WIDTH // 2,
        HEIGHT // 2 - 65,
        center=True
    )

    draw_text(
        f"FINAL SCORE: {score}",
        font,
        NEON_CYAN,
        WIDTH // 2,
        HEIGHT // 2,
        center=True
    )

    draw_text(
        "PRESS R TO RESTART",
        small_font,
        WHITE,
        WIDTH // 2,
        HEIGHT // 2 + 60,
        center=True
    )


# -------------------- RESTART --------------------

def restart_game():
    global grid
    global score
    global game_over
    global confetti

    grid = create_grid()
    score = 0
    game_over = False
    confetti = []

    add_tile()
    add_tile()


# -------------------- MAIN DRAWING --------------------

def draw_game():
    draw_background()
    draw_glitch_title()

    draw_score()
    draw_grid()
    draw_tiles()

    if game_over:
        draw_game_over()

    draw_button(restart_rect, "RESTART")

    draw_confetti()
    draw_glitch_lines()


# -------------------- MAIN LOOP --------------------

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if game_state == "login":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if start_rect.collidepoint(event.pos):
                    start_game()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    start_game()

                elif event.key == pygame.K_BACKSPACE:
                    name_input = name_input[:-1]

                elif event.unicode.isprintable():
                    if len(name_input) < 16:
                        name_input += event.unicode

        elif game_state == "game":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if restart_rect.collidepoint(event.pos):
                    restart_game()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    restart_game()

                elif not game_over:

                    direction = None

                    if event.key == pygame.K_LEFT:
                        direction = "LEFT"

                    elif event.key == pygame.K_RIGHT:
                        direction = "RIGHT"

                    elif event.key == pygame.K_UP:
                        direction = "UP"

                    elif event.key == pygame.K_DOWN:
                        direction = "DOWN"

                    if direction:

                        changed, new_grid, animations, gained_score = (
                            calculate_move(direction)
                        )

                        if changed:

                            animate_move(animations)

                            if not running:
                                break

                            grid = new_grid

                            score += gained_score

                            add_tile()

                            check_new_record()

                            if score > personal_best:
                                personal_best = score
                                update_score(player_name, score)

                            game_over = check_game_over()

    if not running:
        break

    if game_state == "login":
        draw_login_screen()

    elif game_state == "game":

        update_confetti()
        draw_game()

    pygame.display.flip()


pygame.quit()
