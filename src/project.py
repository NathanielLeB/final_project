import pygame
import pygame_gui
import colorsys

from pygame_gui.windows import UIColourPickerDialog

class ext_color_picker():

    



    def __init__(self, ui_manager: pygame_gui.UIManager):
        self.manager = ui_manager
        self.dialog = None
        self.selected_color = pygame.Color(0, 0, 0)
        self.background_color = pygame.Color(0, 0, 0)
        
    def open(self, initial_color= None):
        if self.dialog is not None:
              return

        start_color = initial_color if initial_color else self.selected_color
        self.dialog = UIColourPickerDialog(
                    rect=pygame.Rect(150, 100, 420, 400),
                    window_title="Pick Colour",
                    manager=self.manager,
                    initial_colour= start_color,
                    )

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame_gui.UI_COLOUR_PICKER_COLOUR_PICKED:
            if event.ui_element == self.dialog:
                self.selected_color = event.color
                self.dialog = None

        elif event.type == pygame_gui.UI_WINDOW_CLOSE:
            if event.ui_element == self.dialog:
                self.dialog = None

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Complementary Color Picker")
    clock = pygame.time.Clock()
    manager = pygame_gui.UIManager((800, 600))

    color_picker = ext_color_picker(manager)

    open_btn = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((325, 540), (145, 40)),
        text="choose Color..",
        manager = manager,
    )   
    
    running = True
    while running:
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == open_btn:
                    color_picker.open()

            manager.process_events(event)
            color_picker.handle_event(event)
        manager.update(dt)

        screen.fill(color_picker.selected_color)
        manager.draw_ui(screen)
        pygame.display.update()
    
    pygame.quit()


if __name__ == "__main__":
    main()
    