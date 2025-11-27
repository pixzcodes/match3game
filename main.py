import pygame
import random
from card import Card

pygame.init()
screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True

symbols = [ '#', '$', '&', '?', '%', '@', '*' ]
board_size = (14,14)
board = pygame.sprite.Group()

current_card_coords = None
is_grabbing = False

# create the board
for y, i in enumerate(range(board_size[1])):
    for x, j in enumerate(range(board_size[0])):
        board.add(Card((x, y), (52 * j, 52 * i), random.choice(symbols)))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                is_grabbing = True
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                is_grabbing = False
                # reset the current card on mouse release
                current_card_coords = None
    mouse_pos = pygame.mouse.get_pos()
    # wipe the prev frame
    screen.fill("grey")

    for card in board.sprites():
        if card.check_mouse_hover(mouse_pos) and is_grabbing:
            if current_card_coords == None:
                current_card_coords = card.grid_coords
    
    
    board.update(mouse_pos, current_card_coords)   

    # this is a mess, we're just trying to make sure the grabbed card gets
    # rendered last. Could use layered rendering but I literally only need it 
    # for this one thing. (for now)
    grabbed_card = None
    for obj in board:
        if obj.grid_coords != current_card_coords:
            obj.draw(screen)
        else: 
            grabbed_card = obj
    else:
        if grabbed_card is not None:
            grabbed_card.draw(screen)



    # display the frame
    pygame.display.flip()

    #control frame time
    clock.tick(60)
pygame.quit()
    
