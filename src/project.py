import pygame
import pygame_gui

from pygame_gui.elements import UIButton
from pygame_gui.windows import UIColourPickerDialog

# Button to open the color picker
def colour_picker_button(ui_manager):
    colour_picker_button = UIButton(relative_rect=pygame.Rect(-475, -60, 150, 30),
                    text="Pick Colour",
                    manager=ui_manager,
                    anchors={'left': 'right',
                            'right': 'right',
                            'top': 'bottom',
                            'bottom': 'bottom'})

def complementaryColor(my_hex):
    """Returns complementary RGB color

    Example:
    >>>complementaryColor('FFFFFF')
    '000000'
    """
    if my_hex[0] == '#':
        my_hex = my_hex[1:]
    rgb = (my_hex[0:2], my_hex[2:4], my_hex[4:6])
    comp = ['%02X' % (255 - int(a, 16)) for a in rgb]
    return ''.join(comp)


def main():
    pygame.init()

    pygame.display.set_caption("Pygame GUI Color Picker")
    screen_size = (800, 600)
    window_surface = pygame.display.set_mode(screen_size)
    

    ui_manager = pygame_gui.UIManager(screen_size)
    clock = pygame.time.Clock()

    current_colour = pygame.Color("#000000")
    colour_picker = None
    picked_colour_surface = pygame.Surface((400, 400))
    picked_colour_surface.fill(current_colour)

   
    running = True
    while running:
        time_delta = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
    # Open the dialog when the button is clicked
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == colour_picker_button and colour_picker is None:
                    colour_picker = UIColourPickerDialog(
                        rect=pygame.Rect((150, 100), (390, 390)),
                        manager=ui_manager,
                        window_title="Change Colour",
                        initial_colour=current_colour
                    )

            # Capture the selected color when "OK" is clicked
            if event.type == pygame_gui.UI_COLOUR_PICKER_COLOUR_PICKED:
                if event.ui_element == colour_picker:
                    current_colour = event.colour
                    print("Picked colour:", current_colour)

            # Reset the reference when the window closes (via OK, Cancel, or 'X')
            if event.type == pygame_gui.UI_WINDOW_CLOSE:
                if event.ui_element == colour_picker:
                    colour_picker = None

            ui_manager.process_events(event)

        ui_manager.update(time_delta)

        window_surface.fill(current_colour)
        ui_manager.draw_ui(window_surface)
        pygame.display.update()


if __name__ == "__main__":
    main()