# Example file showing a basic pygame "game loop"
import pygame
import numpy as np
from numpy import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1000, 1000))
clock = pygame.time.Clock()

#sum variables


blockH = 15
blockW = blockH


#sixxx seveeeeen


baseX = 30
baseY = 30

size = (50, 50)


def updateArray():
    return random.choice([1,2,3,4], size=size)

array = updateArray()

#coluz
c1 = ("#BF4646")
c2 = ("#EDDCC6")
c3 = ("#FFF4EA")
c4 = ("#7EACB5")

backgroundColor = ("#d6d6d6")


running = True

#timers
USEREVENT = 0
pygame.time.set_timer(USEREVENT + 1, 500)


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == USEREVENT + 1:
            array = updateArray()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(backgroundColor)

    # RENDER YOUR GAME HERE
    for a, row in enumerate(array):
        plusY = blockH * a
        for b, col in enumerate(row):
            plusX = blockH * b
            if col == 1:
                pygame.draw.rect(screen, c1, pygame.Rect(baseX + plusX, baseY + plusY, blockW, blockH))
            if col == 2:
                pygame.draw.rect(screen, c2, pygame.Rect(baseX + plusX, baseY + plusY, blockW, blockH))
            if col == 3:
                pygame.draw.rect(screen, c3, pygame.Rect(baseX + plusX, baseY + plusY, blockW, blockW))
            if col == 4:
                pygame.draw.rect(screen, c4, pygame.Rect(baseX + plusX, baseY + plusY, blockW, blockW))





    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()