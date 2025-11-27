import pygame
import random

pygame.font.init()

class Card(pygame.sprite.Sprite):
    def __init__(self, grid_coords: tuple, position=(0,0), symbol='*', size=(48,48)):
        super().__init__()
        self.symbol = symbol
        self.pos = position
        self.__is_animated = False
        self.size = size
        self.grid_coords = grid_coords

        self.__grabbed = False
        self.__bg = pygame.Surface(self.size)
        self.__bg.fill("black")
        self.__face = pygame.Surface((44,44))
        self.__face.fill("black")
        self.__font_obj = pygame.font.Font("font.ttf", 44)
        self.__face.blit(self.__font_obj.render(symbol, False, "white"), (10, 0))
        self.__bg.blit(self.__face, (2,2))


    def update(self, mouse_pos: tuple, current_card_coords: tuple) -> None:
        
        if self.grid_coords == current_card_coords:
                self.__grabbed = True
        else:
            self.__grabbed = False

        if self.__grabbed:
            self.__is_animated = True # remove later
            self.pos = (mouse_pos[0] - self.size[0] / 2, mouse_pos[1] - self.size[0] / 2)

        if self.__is_animated:
            colors = [ "red", "green", "blue" ]
            fill_color = random.choice(colors)
            self.__bg.fill(fill_color)
        else: 
            self.__bg.fill("black")
        self.__bg.blit(self.__face, (2,2))

        # reset to make it so it only animates while actively hovered
        self.__is_animated = False

    def draw(self, screen) -> None:
        screen.blit(self.__bg, self.pos)

    def check_mouse_hover(self, mouse_pos: tuple) -> bool:
        if mouse_pos[0] > self.pos[0] and mouse_pos[0] < self.pos[0] + self.size[0]:
            if mouse_pos[1] > self.pos[1] and mouse_pos[1] < self.pos[1] + self.size[1]:
                return True
        return False

    def toggle_animation(self) -> None:
        self.__is_animated = not self.__is_animated

    def toggle_grabbed(self) -> None:
        self.__grabbed = not self.__grabbed

    def set_animation(self, bool: bool) -> None:
        self.__is_animated = bool
