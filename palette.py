import pygame

colorpick_screen = pygame.display.set_mode((256, 256))

class colorpicker():
    
    def __init__(colorpick_screen):
        surf = pygame.Surface((1, 2))
        surf.fill((255, 255, 255))
        surf.set_at((0, 1), (0, 0, 0))
        surf = pygame.transform.smoothscale(surf, colorpick_screen.get_size())

        surf2 = pygame.Surface((2, 1))
        surf2.fill((255, 255, 255))
        surf2.set_at((1, 0), (255, 0, 0))
        surf2 = pygame.transform.smoothscale(surf2, colorpick_screen.get_size())
        surf2.blit(surf2, (0, 0), special_flags=pygame.BLEND_MULT)

        colorpick_screen.blit(surf, (0, 0))
        
        

def main():
    pygame.init()

    pygame.display.set_caption("Complementary Color Picker")

    running = True
    while running:
        # Event loop
        colorpicker
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()