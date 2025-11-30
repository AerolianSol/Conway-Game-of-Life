import pygame
from game_of_life import next_generation, get_bounds

CELL_SIZE = 20

def transform_coordinates(y, x, min_y, min_x):
    return ((y - min_y) * CELL_SIZE, (x - min_x) * CELL_SIZE)

def read_initial_cells(filename):
    with (open(filename, 'r')) as file:
        cells = file.read()
        return eval(f"{{{cells}}}")

def main():
    pygame.init()
    cells = read_initial_cells("data/initial_cells.txt")
    ((min_y, min_x), (max_y, max_x)) = get_bounds(cells)
    screen_width = (max_x - min_x) * CELL_SIZE
    screen_height = (max_y - min_y) * CELL_SIZE
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Conway's Game Of Life")
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        
        for (y, x) in cells:
            screen_y, screen_x = transform_coordinates(y, x, min_y, min_x)
            pygame.draw.rect(screen,"white",(screen_x, screen_y, CELL_SIZE, CELL_SIZE))
        pygame.display.update()
        clock.tick(1)
        cells = next_generation(cells)

if __name__ == "__main__":
    main()
