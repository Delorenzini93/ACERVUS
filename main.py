
import pygame
import os

pygame.init()

WIDTH, HEIGHT = 800, 800
IMAGE_SIZE = 1254

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ACERVUS")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
board_path = os.path.join(BASE_DIR, "assets", "board.png")

board = pygame.image.load(board_path).convert()
board = pygame.transform.smoothscale(board, (WIDTH, HEIGHT))

scale = WIDTH / IMAGE_SIZE

def make_rect(x1, y1, x2, y2):
    return pygame.Rect(
        round(x1 * scale),
        round(y1 * scale),
        round((x2 - x1) * scale),
        round((y2 - y1) * scale)
    )

squares = {}

squares[1] = make_rect(0, 0, 179, 153)
squares[16] = make_rect(1070, 0, 1254, 153)
squares[31] = make_rect(1070, 1083, 1254, 1254)
squares[46] = make_rect(0, 1083, 179, 1254)

x_edges = [179, 243, 307, 371, 435, 500, 564,
           628, 692, 756, 820, 884, 948, 1012, 1070]

for i in range(14):
    squares[i + 2] = make_rect(
        x_edges[i], 0, x_edges[i + 1], 153
    )

y_edges = [153, 219, 285, 352, 418, 485, 551,
           618, 684, 751, 819, 885, 951, 1017, 1083]

for i in range(14):
    squares[i + 17] = make_rect(
        1070, y_edges[i], 1238, y_edges[i + 1]
    )

for i in range(14):
    squares[i + 32] = make_rect(
        x_edges[13 - i], 1083,
        x_edges[14 - i], 1254
    )

for i in range(14):
    squares[i + 47] = make_rect(
        12, y_edges[13 - i],
        179, y_edges[14 - i]
    )

# Store square centers
square_centers = {}

selected_square = None

running = True

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                for number, rect in squares.items():

                    if rect.collidepoint(event.pos):

                        selected_square = number

                        mouse_x, mouse_y = event.pos
                        square_centers[number] = (mouse_x, mouse_y)

                        print(
                            f"Square {number}: "
                            f"{square_centers[number]} "
                            f"({len(square_centers)}/60)"
                        )

                        break

    screen.blit(board, (0, 0))

    if selected_square is not None:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

        pygame.draw.rect(
            overlay,
            (255, 255, 0, 100),
            squares[selected_square]
        )

        screen.blit(overlay, (0, 0))

    pygame.display.flip()

# Save coordinates when closing
with open(os.path.join(BASE_DIR, "coordinates.py"), "w") as file:
    file.write("square_centers = {\n")

    for number, position in sorted(square_centers.items()):
        file.write(f"    {number}: {position},\n")

    file.write("}\n")

pygame.quit()
