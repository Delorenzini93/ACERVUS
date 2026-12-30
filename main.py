import pygame
import os
from coordinates import square_centers

FPS = 60
COORD_BASE = 800

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
screen_width, screen_height = screen.get_size()
pygame.display.set_caption("ACERVUS")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
board_path = os.path.join(BASE_DIR, "assets", "board.png")

board_size = min(screen_width, screen_height)
board = pygame.image.load(board_path).convert()
board = pygame.transform.smoothscale(board, (board_size, board_size))

offset_x = (screen_width - board_size) // 2
offset_y = (screen_height - board_size) // 2

clock = pygame.time.Clock()

player_position = 1
player_color = (255, 60, 60)
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE:
                player_position += 1

                if player_position > 60:
                    player_position = 1

    screen.fill((20, 20, 20))
    screen.blit(board, (offset_x, offset_y))

    x, y = square_centers[player_position]

    x = int(offset_x + x * board_size / COORD_BASE)
    y = int(offset_y + y * board_size / COORD_BASE)

    pygame.draw.circle(screen, player_color, (x, y), 13)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()