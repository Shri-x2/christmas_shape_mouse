import pygame, random, time
pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Oops!")
c = pygame.draw.circle(screen, (255,0,0), (400,400), 50)
print(c, "Hello")
print( c.center)


pygame.display.update()
