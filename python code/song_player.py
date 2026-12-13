
import pygame
import time
import sys

# Initialize pygame
pygame.init()

# Create screen
screen = pygame.display.set_mode((900, 500))
pygame.display.set_caption("My Lyrics ❤️")

# Colors
BLACK = (10, 10, 20)
PINK = (255, 100, 180)
WHITE = (255, 255, 255)

# Font
font = pygame.font.SysFont("Arial", 35, bold=True)

# Song lines
lyrics = [
    "Tera hone laga hoon...",
    "Khone laga hoon...",
    "Jab se mila hoon...",
    "Tumse hi dil laga hoon...",
    "Tu hi meri duniya hai...",
    "Tu hi mera pyaar hai..."
]

clock = pygame.time.Clock()

index = 0
start_time = time.time()

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    # Show song line
    text = font.render(lyrics[index], True, PINK)

    text_rect = text.get_rect(
        center=(450, 250)
    )

    screen.blit(text, text_rect)

    # Change line after 3 seconds
    if time.time() - start_time >= 3:

        index += 1
        start_time = time.time()

        if index >= len(lyrics):
            index = 0

    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()
