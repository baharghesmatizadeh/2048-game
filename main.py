
import pygame
import random
import math

from settings import *
from leaderboard import (
    get_personal_best,
    get_top_players,
    update_score,
    start_session,
    get_unlocked_tiles,
    unlock_tile
)


# -------------------- INITIALIZATION --------------------

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2048 Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 30, bold=True)
small_font = pygame.font.SysFont("arial", 18)
title_font = pygame.font.SysFont("arial", 55, bold=True)

running = True
game_state = "login"

name_input = ""
player_name = ""
personal_best = 0
previous_best = 0

grid = []
score = 0
game_over = False

# Session variables
first_session = False
high_score_beaten = False
pending_new_tiles = set()

restart_rect = pygame.Rect(WIDTH - 140, 15, 115, 40)
start_rect = pygame.Rect(150, 260, 200, 50)

confetti = []

CONFETTI_COLORS = [
    (255, 80, 80),
    (255, 200, 50),
    (80, 200, 120),
    (80, 160, 255),
    (200, 100, 255),
    (255, 120, 200)
]

ANIMATION_DURATION = 180

# Notification system
notification_queue = []
current_notification = None
notification_end_time = 0
NOTIFICATION_DURATION = 2200


# -------------------- TEXT AND BUTTONS --------------------

def draw_text(text, font_type, color, x, y, center=False):
    image = font_type.render(str(text), True, color)
    rect = image.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    screen.blit(image, rect)


def draw_button(rect, text):
    mouse_pos = pygame.mouse.get_pos()

    color = (
        BUTTON_HOVER_COLOR
        if rect.collidepoint(mouse_pos)
        else BUTTON_COLOR
    )

    pygame.draw.rect(
        screen,
        color,
        rect,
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


# -------------------- NOTIFICATIONS --------------------

def show_notification(message):
    global current_notification
    global notification_end_time

    notification_queue.append(message)

    if current_notification is None:
        current_notification = notification_queue.pop(0)
        notification_end_time = (
            pygame.time.get_ticks() + NOTIFICATION_DURATION
        )


def draw_notification():
    global current_notification
    global notification_end_time

    current_time = pygame.time.get_ticks()

    if current_notification is not None:

        if current_time >= notification_end_time:
            current_notification = None

    if current_notification is None and notification_queue:

        current_notification = notification_queue.pop(0)

        notification_end_time = (
            current_time + NOTIFICATION_DURATION
        )

    if current_notification is None:
        return

    message_font = pygame.font.SysFont(
        "arial",
        17,
        bold=True
    )

    message_surface = message_font.render(
        current_notification,
        True,
        (255, 255, 255)
    )

    message_rect = message_surface.get_rect(
        midtop=(WIDTH // 2, 70)
    )

    background_rect = message_rect.inflate(24, 16)

    pygame.draw.rect(
        screen,
        BUTTON_COLOR,
        background_rect,
        border_radius=8
    )

    screen.blit(message_surface, message_rect)


# -------------------- GRID FUNCTIONS --------------------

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


def get_max_tile():
    if not grid:
        return 0

    return max(max(row) for row in grid)


# -------------------- TILE UNLOCK SYSTEM --------------------

def check_tile_milestones():
    global pending_new_tiles

    unlocked_tiles = set(get_unlocked_tiles(player_name))

    current_max = get_max_tile()

    tile_value = 2

    # Check every power-of-two tile reached.
    while tile_value <= current_max:

        if (
            tile_value not in unlocked_tiles
            and tile_value not in pending_new_tiles
        ):

            # First-ever session:
            # Unlock every milestone immediately.
            #
            # Later sessions:
            # Unlock immediately only after beating
            # the previous high score.

            if first_session or high_score_beaten:

                if unlock_tile(player_name, tile_value):

                    create_confetti()

                    show_notification(
                        f"{tile_value} MILESTONE UNLOCKED!"
                    )

            else:

                # Remember the milestone until the
                # previous high score is beaten.
                pending_new_tiles.add(tile_value)

        tile_value *= 2

    # Release all pending milestones once the
    # previous high score has been beaten.

    if high_score_beaten and pending_new_tiles:

        for tile_value in sorted(pending_new_tiles):

            if unlock_tile(player_name, tile_value):

                create_confetti()

                show_notification(
                    f"{tile_value} MILESTONE UNLOCKED!"
                )

        pending_new_tiles.clear()


# -------------------- TILE DRAWING --------------------

def draw_tile_at(value, x, y):
    color = TILE_COLORS.get(value, (60, 58, 50))

    pygame.draw.rect(
        screen,
        color,
        (int(x), int(y), CELL_SIZE, CELL_SIZE),
        border_radius=7
    )

    if value == 0:
        return

    text_color = (119, 110, 101)

    if value >= 8:
        text_color = (255, 255, 255)

    size = 38

    if value >= 1024:
        size = 27
    elif value >= 128:
        size = 32

    tile_font = pygame.font.SysFont(
        "arial",
        size,
        bold=True
    )

    draw_text(
        value,
        tile_font,
        text_color,
        x + CELL_SIZE // 2,
        y + CELL_SIZE // 2,
        center=True
    )


def draw_grid():
    for row in range(ROWS):
        for col in range(COLS):

            x = GRID_X + col * (CELL_SIZE + CELL_GAP)
            y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

            pygame.draw.rect(
                screen,
                CELL_COLOR,
                (x, y, CELL_SIZE, CELL_SIZE),
                border_radius=7
            )


def draw_tiles():
    for row in range(ROWS):
        for col in range(COLS):

            value = grid[row][col]

            if value != 0:
                x = GRID_X + col * (CELL_SIZE + CELL_GAP)
                y = GRID_Y + row * (CELL_SIZE + CELL_GAP)

                draw_tile_at(value, x, y)


def draw_score():
    draw_text(
        f"Score: {score}",
        small_font,
        SCORE_COLOR,
        25,
        25
    )

    draw_text(
        f"Best: {personal_best}",
        small_font,
        SCORE_COLOR,
        25,
        48
    )


# -------------------- LOGIN SCREEN --------------------

def draw_login_screen():
    screen.fill(BG_COLOR)

    draw_text(
        "2048",
        title_font,
        TEXT_COLOR,
        WIDTH // 2,
        90,
        center=True
    )

    draw_text(
        "Enter your name",
        font,
        TEXT_COLOR,
        WIDTH // 2,
        170,
        center=True
    )

    input_rect = pygame.Rect(100, 205, 300, 45)

    pygame.draw.rect(
        screen,
        (255, 255, 255),
        input_rect,
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        CELL_COLOR,
        input_rect,
        width=2,
        border_radius=8
    )

    draw_text(
        name_input,
        small_font,
        TEXT_COLOR,
        input_rect.centerx,
        input_rect.centery,
        center=True
    )

    draw_button(start_rect, "START GAME")

    draw_text(
        "LEADERBOARD",
        font,
        TEXT_COLOR,
        WIDTH // 2,
        350,
        center=True
    )

    top_players = get_top_players(5)

    if not top_players:
        draw_text(
            "No scores yet!",
            small_font,
            TEXT_COLOR,
            WIDTH // 2,
            400,
            center=True
        )

    else:
        for index, (name, high_score) in enumerate(top_players):
            line = f"{index + 1}. {name} - {high_score}"

            draw_text(
                line,
                small_font,
                TEXT_COLOR,
                WIDTH // 2,
                395 + index * 30,
                center=True
            )

    if name_input.strip():
        old_best = get_personal_best(name_input.strip())

        draw_text(
            f"Your previous best: {old_best}",
            small_font,
            TEXT_COLOR,
            WIDTH // 2,
            560,
            center=True
        )


def start_game():
    global player_name
    global personal_best
    global previous_best
    global grid
    global score
    global game_over
    global confetti
    global game_state
    global first_session
    global high_score_beaten
    global pending_new_tiles
    global notification_queue
    global current_notification
    global notification_end_time

    player_name = name_input.strip()

    if not player_name:
        return

    personal_best = get_personal_best(player_name)

    # Remember the high score from the beginning
    # of this session.
    previous_best = personal_best

    # Start a new session only when entering
    # from the login screen.
    first_session = start_session(player_name)

    high_score_beaten = False
    pending_new_tiles = set()

    notification_queue = []
    current_notification = None
    notification_end_time = 0

    grid = create_grid()
    score = 0
    game_over = False
    confetti = []

    add_tile()
    add_tile()

    game_state = "game"

    # First session milestones can unlock immediately,
    # including the starting tiles.
    check_tile_milestones()


# -------------------- MOVEMENT CALCULATION --------------------

def calculate_move(direction):
    new_grid = create_grid()

    animations = []
    gained_score = 0

    for line_index in range(ROWS):

        positions = []

        # Get positions in the direction of movement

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

            else:  # DOWN
                row = ROWS - 1 - position_index
                col = line_index

            positions.append((row, col))

        # Collect non-empty tiles

        tiles = []

        for row, col in positions:
            if grid[row][col] != 0:
                tiles.append((grid[row][col], row, col))

        # Merge tiles and calculate destinations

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

                # Both tiles move to the same destination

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


# -------------------- SMOOTH MOVEMENT ANIMATION --------------------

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

        # Smooth movement using ease-out interpolation

        smooth_progress = 1 - (1 - progress) ** 3

        screen.fill(BG_COLOR)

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

        draw_button(restart_rect, "Restart")

        update_confetti()
        draw_confetti()
        draw_notification()

        pygame.display.flip()

        clock.tick(FPS)

        if progress >= 1:
            break


# -------------------- HIGH SCORE --------------------

def check_new_record():
    global personal_best
    global high_score_beaten

    # Celebrate only once per session when the
    # score first exceeds the previous best.
    if score > previous_best and not high_score_beaten:

        high_score_beaten = True

        create_confetti()

        show_notification("NEW HIGH SCORE!")

    # Update the saved personal best whenever needed.
    if score > personal_best:

        personal_best = score

        update_score(player_name, score)


# -------------------- CONFETTI --------------------

def create_confetti():
    global confetti

    # A smaller burst with faster particles so
    # the game remains visible.
    for _ in range(55):

        particle = {
            "x": random.randint(0, WIDTH),
            "y": random.randint(-80, 0),
            "speed": random.uniform(5, 8),
            "size": random.randint(4, 7),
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

    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))

    screen.blit(overlay, (0, 0))

    draw_text(
        "GAME OVER",
        title_font,
        (255, 255, 255),
        WIDTH // 2,
        HEIGHT // 2 - 60,
        center=True
    )

    draw_text(
        f"Final Score: {score}",
        font,
        (255, 255, 255),
        WIDTH // 2,
        HEIGHT // 2,
        center=True
    )

    draw_text(
        "Press R or click Restart",
        small_font,
        (255, 255, 255),
        WIDTH // 2,
        HEIGHT // 2 + 55,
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

    # IMPORTANT:
    # Do not reset high_score_beaten,
    # previous_best, first_session,
    # or pending_new_tiles here.
    #
    # Restarting is still the same session.

    add_tile()
    add_tile()

    check_tile_milestones()


# -------------------- MAIN DRAWING --------------------

def draw_game():
    screen.fill(BG_COLOR)

    draw_score()
    draw_grid()
    draw_tiles()

    if game_over:
        draw_game_over()

    draw_button(restart_rect, "Restart")

    draw_confetti()
    draw_notification()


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

                            check_tile_milestones()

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
