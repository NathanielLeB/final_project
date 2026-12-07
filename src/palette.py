import pygame
import pygame_gui

from pygame_gui.elements import UIButton
from pygame_gui.windows import UIColorPickerDialog

screen = pygame.display.set_mode((800, 600))
window_surface = pygame.display.set_mode(screen)

def draw():
    screen.fill(("#0022ff"))

def main():
    pygame.init()

    pygame.display.set_caption("Complementary Color Picker")

    clock = pygame.time.Clock()

    running = True
    while running:
        time = clock.tick(60)
        # Event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw()
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()