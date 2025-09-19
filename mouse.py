import pygame, random, time
pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Oops!")

class Circle:
    def __init__(self, x, y, r, c):
        self.x, self.y, self.r, self.c = x, y, r, c
        

    def draw(self):
        pygame.draw.circle(screen, self.c, (self.x, self.y), self.r)
    
    def grow(self, dr):
        self.r += dr
        # if self.r < 0:
        #     self.r = 0
        pygame.draw.circle(screen, self.c, (self.x, self.y), self.r)

colours = ["red", "green", "blue", "yellow", "orange", "purple", "cyan"]
clr = [(random.randint(0,255), random.randint(0,255), random.randint(0,255)) for i in range(7)]
circ = []
radius = 10
num = 1
while 1:
    #screen.fill("red")
    for e in pygame.event.get():
        # print(e)
        if e.type == pygame.QUIT:
            pygame.quit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            radius += 10
            c = Circle(400, 400, radius, (random.choice(clr)))
            circ.append(c)
            for i in circ:
                c.draw()
        if e.type == pygame.MOUSEBUTTONUP:
            for c in circ:
                c.grow(20)
        if e.type == pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0]:
            print(e.pos)
            object = Circle(e.pos[0], e.pos[1], 5, (random.choice(clr)))
            object.draw()
        # if e.type == pygame.ACTIVEEVENT:
        #     print("active event")
        # else:
        #     print("other event")
        if e.type == pygame.MOUSEWHEEL:
            num += 1
            print(e.y)
    pygame.display.update()
  