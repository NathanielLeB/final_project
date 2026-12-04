import pygame
import math


class display():
    print ("hello")

def main():
    pygame.init()
    pygame.display.set_caption("Complementary Color Picker")
    resolution = pygame.display.get_desktop_sizes()[0]
    screen = pygame.display.set_mode((resolution))

    running = True
    while running:
        # Event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        black = pygame.Color(0, 0, 0)
        screen.fill(black)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()