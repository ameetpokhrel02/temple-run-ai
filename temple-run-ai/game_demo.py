import pygame
import random

pygame.init()

# ==========================
# WINDOW
# ==========================

WIDTH = 800
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Temple AI Run")

clock = pygame.time.Clock()

# ==========================
# LANES
# ==========================

LANES = [250, 400, 550]

# ==========================
# PLAYER
# ==========================

player_lane = 1

player_x = LANES[player_lane]
player_y = 500

player_width = 50
player_height = 80

velocity_y = 0
is_jumping = False

# ==========================
# OBSTACLES
# ==========================

obstacles = []

spawn_timer = 0

# ==========================
# SCORE
# ==========================

score = 0

font = pygame.font.SysFont(None, 40)

# ==========================
# GAME LOOP
# ==========================

running = True

while running:

    clock.tick(60)

    # ----------------------
    # EVENTS
    # ----------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # LEFT
            if event.key == pygame.K_a:

                if player_lane > 0:
                    player_lane -= 1

            # RIGHT
            elif event.key == pygame.K_d:

                if player_lane < 2:
                    player_lane += 1

            # JUMP
            elif event.key == pygame.K_w:

                if not is_jumping:
                    velocity_y = -18
                    is_jumping = True

    # ----------------------
    # PLAYER UPDATE
    # ----------------------

    player_x = LANES[player_lane]

    velocity_y += 1
    player_y += velocity_y

    if player_y >= 500:

        player_y = 500
        velocity_y = 0
        is_jumping = False

    # ----------------------
    # SPAWN OBSTACLES
    # ----------------------

    spawn_timer += 1

    if spawn_timer > 60:

        lane_x = random.choice(LANES)

        obstacle = {
            "x": lane_x,
            "y": -100,
            "width": 50,
            "height": 50,
            "speed": 8
        }

        obstacles.append(obstacle)

        spawn_timer = 0

    # ----------------------
    # UPDATE OBSTACLES
    # ----------------------

    for obstacle in obstacles:

        obstacle["y"] += obstacle["speed"]

    obstacles = [

        obstacle

        for obstacle in obstacles

        if obstacle["y"] < HEIGHT + 100

    ]

    # ----------------------
    # COLLISION
    # ----------------------

    player_rect = pygame.Rect(
        player_x,
        player_y,
        player_width,
        player_height
    )

    for obstacle in obstacles:

        obstacle_rect = pygame.Rect(
            obstacle["x"],
            obstacle["y"],
            obstacle["width"],
            obstacle["height"]
        )

        if player_rect.colliderect(obstacle_rect):

            print("GAME OVER")
            running = False

    # ----------------------
    # SCORE
    # ----------------------

    score += 1

    # ----------------------
    # DRAW
    # ----------------------

    screen.fill((20, 20, 20))

    # Lane Guides

    pygame.draw.line(
        screen,
        (60, 60, 60),
        (300, 0),
        (300, HEIGHT),
        2
    )

    pygame.draw.line(
        screen,
        (60, 60, 60),
        (500, 0),
        (500, HEIGHT),
        2
    )

    # Player

    pygame.draw.rect(
        screen,
        (0, 255, 0),
        (
            player_x,
            player_y,
            player_width,
            player_height
        )
    )

    # Obstacles

    for obstacle in obstacles:

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (
                obstacle["x"],
                obstacle["y"],
                obstacle["width"],
                obstacle["height"]
            )
        )

    # Score

    score_text = font.render(
        f"Score: {score}",
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (20, 20))

    pygame.display.flip()

pygame.quit()