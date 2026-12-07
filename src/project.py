import pygame
import pygame_gui

from pygame_gui.windows import UIColourPickerDialog

pygame.init()

screen_size = (800, 600)
window_surface = pygame.display.set_mode(screen_size)
pygame.display.set_caption("Pygame GUI Color Picker")

manager = pygame_gui.UIManager(screen_size)
clock = pygame.time.Clock()

current_colour = pygame.Color("#000000")
colour_picker = None

# Button to open the color picker
pick_colour_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((20, 20), (150, 40)),
    text="Pick Colour",
    manager=manager
)

running = True
while running:
    time_delta = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   # Open the dialog when the button is clicked
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == pick_colour_button and colour_picker is None:
                colour_picker = UIColourPickerDialog(
                    rect=pygame.Rect((150, 100), (390, 390)),
                    manager=manager,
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

        manager.process_events(event)

    manager.update(time_delta)

    window_surface.fill(current_colour)
    manager.draw_ui(window_surface)
    pygame.display.update()

pygame.quit()