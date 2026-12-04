import pygame
import sys
from spaceship import Spaceship
from laser import Laser

pygame.init()

screen_width = 750
screen_height = 700

grey = (29,29,27)

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Python Space Invaders")

clock = pygame.time.Clock()

spaceship = Spaceship(screen_width, screen_height)
spaceship_group = pygame.sprite.GroupSingle()
spaceship_group.add(spaceship)

laser = Laser((100,100), 6)
laser2 = Laser((100,200), -6)
lasers_group = pygame.sprite.Group()
lasers_group.add(laser, laser2)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    #updating
    spaceship_group.update()
    lasers_group.update()
    
    #drawing
    screen.fill(grey)
    spaceship_group.draw(screen)
    lasers_group.draw(screen)
    
    pygame.display.update()
    clock.tick(60)