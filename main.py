import pygame
import os
from coordinates import square_centers

pygame.init()

WIDTH, HEIGHT = 800, 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("ACERVUS")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
board_path = os.path.join(BASE_DIR, "assets", "board.png")

board = pygame.image.load(board_path).convert()
board = pygame.transform.smoothscale(board, (WIDTH, HEIGHT))

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(board, (0, 0))

    for number, position in square_centers.items():
        pygame.draw.circle(screen, (255, 0, 0), position, 5)

    pygame.display.flip()

pygame.quit()