import pygame
import random

pygame.init()

# ---------------- WINDOW ----------------
WIDTH = 800
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory Matching Game")

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
GRAY = (180, 180, 180)
GREEN = (0, 200, 0)

# ---------------- GRID ----------------
ROWS = 4
COLS = 4

CARD_SIZE = 120
GAP = 20

# ---------------- CENTER BOARD ----------------
BOARD_WIDTH = COLS * CARD_SIZE + (COLS - 1) * GAP
BOARD_HEIGHT = ROWS * CARD_SIZE + (ROWS - 1) * GAP

START_X = (WIDTH - BOARD_WIDTH) // 2
START_Y = (HEIGHT - BOARD_HEIGHT) // 2

# ---------------- FONT ----------------
font = pygame.font.SysFont(None, 50)

# ---------------- IMAGES ----------------
image_names = [
    "cat.png",
    "dog.png",
    "duck.png",
    "lion.png",
    "cat.png",
    "dog.png",
    "duck.png",
    "lion.png"
]

# total 16 cards
image_names = image_names * 2

random.shuffle(image_names)

images = []

for name in image_names:

    img = pygame.image.load(name)
    img = pygame.transform.scale(img, (CARD_SIZE, CARD_SIZE))

    images.append(img)

# ---------------- CARD DATA ----------------
revealed = [False] * len(images)
matched = [False] * len(images)

first_card = None
second_card = None

message = ""

running = True

# ---------------- GAME LOOP ----------------
while running:

    screen.fill(WHITE)

    # -------- DRAW CARDS --------
    for i in range(len(images)):

        row = i // COLS
        col = i % COLS

        x = START_X + col * (CARD_SIZE + GAP)
        y = START_Y + row * (CARD_SIZE + GAP)

        rect = pygame.Rect(x, y, CARD_SIZE, CARD_SIZE)

        # SHOW IMAGE
        if revealed[i] or matched[i]:
            screen.blit(images[i], (x, y))

        # HIDDEN CARD
        else:
            pygame.draw.rect(screen, GRAY, rect)

    # -------- SHOW MESSAGE --------
    text = font.render(message, True, GREEN)
    screen.blit(text, (WIDTH // 2 - 80, 20))

    pygame.display.update()

    # -------- EVENTS --------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = pygame.mouse.get_pos()

            for i in range(len(images)):

                row = i // COLS
                col = i % COLS

                x = START_X + col * (CARD_SIZE + GAP)
                y = START_Y + row * (CARD_SIZE + GAP)

                rect = pygame.Rect(x, y, CARD_SIZE, CARD_SIZE)

                if rect.collidepoint(mx, my):

                    if not revealed[i] and not matched[i]:

                        revealed[i] = True

                        # -------- FIRST CARD --------
                        if first_card is None:

                            first_card = i

                        # -------- SECOND CARD --------
                        elif second_card is None:

                            second_card = i

                            # redraw screen immediately
                            screen.fill(WHITE)

                            for j in range(len(images)):

                                row2 = j // COLS
                                col2 = j % COLS

                                x2 = START_X + col2 * (CARD_SIZE + GAP)
                                y2 = START_Y + row2 * (CARD_SIZE + GAP)

                                rect2 = pygame.Rect(
                                    x2,
                                    y2,
                                    CARD_SIZE,
                                    CARD_SIZE
                                )

                                if revealed[j] or matched[j]:
                                    screen.blit(images[j], (x2, y2))

                                else:
                                    pygame.draw.rect(
                                        screen,
                                        GRAY,
                                        rect2
                                    )

                            pygame.display.update()

                            pygame.time.delay(700)

                            # -------- MATCH --------
                            if image_names[first_card] == image_names[second_card]:

                                matched[first_card] = True
                                matched[second_card] = True

                                message = "Matched!"

                            # -------- NOT MATCH --------
                            else:

                                revealed[first_card] = False
                                revealed[second_card] = False

                                message = "Wrong!"

                            first_card = None
                            second_card = None

pygame.quit()