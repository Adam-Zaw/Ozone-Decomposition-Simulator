import pygame 
import pymunk 
import math
import sys
import os
from random import randint
from itertools import count

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

space = pymunk.Space()

pygame.font.init()
my_font = pygame.font.SysFont('Arial', 15, True)
NO_text = my_font.render('NO', 1, (255, 255, 255))
three_text = my_font.render('3', 1, (255, 255, 255))
two_text = my_font.render('2', 1, (255, 255, 255))
O_text = my_font.render('O', 1, (255, 255, 255))

numberNOs = 10
numberO3s = 50
numberNO2s = 0
numberO2s = 0
numberOs = 50

class NO():
    def __init__(self, x, y, size, collision_type):
        self.size = size
        mass = self.size**2
        self.color = (100, 100, 255)
        self.angle = randint(0, 359)
        coeff = 80000/mass
        self.body = pymunk.Body(mass)
        
        self.body.position = (x, y)
        self.body.velocity = (coeff*math.cos(self.angle*math.pi/180), coeff*math.sin(self.angle*math.pi/180))
        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 1
        self.shape.density = 1
        self.shape.collision_type = collision_type
        space.gravity = 0,0
        space.add(self.body, self.shape)

    def draw(self,angle,image):
        x = int(self.body.position.x)
        y = int(self.body.position.y)
        pygame.draw.circle(SCREEN, self.color, (x,y), self.size)
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_image_rect = rotated_image.get_rect(center = (x,y))
        if NO.shape.collision_type in range(1,51):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(NO_text, (x-NO_text.get_rect().width/2,y-NO_text.get_rect().height/2))
        elif NO.shape.collision_type in range(251,301):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(NO_text, (x-NO_text.get_rect().width/2,y-NO_text.get_rect().height/2))
            SCREEN.blit(two_text, (x-(two_text.get_rect().width/2)+13,y-(two_text.get_rect().height/2)+7))

    def react1(self, arbiter, space, data):
        if self.shape.collision_type in range(1,51):
            self.shape.collision_type += 250
            #print("rNO [{}] [{}]".format(next(counter), self.shape.collision_type))
        return True
    
    def react2(self, arbiter, space, data):
        if self.shape.collision_type in range(251,301):
           self.shape.collision_type -= 250
        return True

class O3():
    def __init__(self, x, y, size, collision_type):
        self.size = size
        mass = self.size**2
        self.color = (100, 100, 255)
        self.angle = randint(0, 359)
        coeff = 80000/mass
        self.body = pymunk.Body(mass)
        
        self.body.position = (x, y)
        self.body.velocity = (coeff*math.cos(self.angle*math.pi/180), coeff*math.sin(self.angle*math.pi/180))
        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 1
        self.shape.density = 1
        self.shape.collision_type = collision_type
        space.gravity = 0,0
        space.add(self.body, self.shape)
    
    def draw(self,angle,image):
        x = int(self.body.position.x)
        y = int(self.body.position.y)
        pygame.draw.circle(SCREEN, self.color, (x,y), self.size)
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_image_rect = rotated_image.get_rect(center = (x,y))
        SCREEN.blit(rotated_image, rotated_image_rect)

        if O3.shape.collision_type in range(101,201):
            SCREEN.blit(O_text, (x-O_text.get_rect().width/2,y-O_text.get_rect().height/2))
            SCREEN.blit(three_text, (x-(three_text.get_rect().width/2)+10,y-(three_text.get_rect().height/2)+10))            
        elif O3.shape.collision_type in range(301,451):
            SCREEN.blit(O_text, (x-O_text.get_rect().width/2,y-O_text.get_rect().height/2))
            SCREEN.blit(two_text, (x-(two_text.get_rect().width/2)+10,y-(two_text.get_rect().height/2)+10)) 


    def react(self, arbiter, space, data):
        if self.shape.collision_type in range(101,201):
            self.shape.collision_type += 250
            #print("reaction happened2 [{}] [{}]".format(next(counter), self.shape.collision_type))

        #else:
            #print("reaction what? [{}] [{}]".format(next(counter), self.shape.collision_type))
        return True

class NO2():
    def __init__(self, x, y, size, collision_type, ):
        self.size = size
        mass = self.size**2
        self.color = (100, 100, 255)
        self.angle = randint(0, 359)
        coeff = 80000/mass
        self.body = pymunk.Body(mass)
        
        self.body.position = (x, y)
        self.body.velocity = (coeff*math.cos(self.angle*math.pi/180), coeff*math.sin(self.angle*math.pi/180))
        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 1
        self.shape.density = 1
        self.shape.collision_type = collision_type
        space.gravity = 0,0
        space.add(self.body, self.shape)
    
    def draw(self,angle,image):
        x = int(self.body.position.x)
        y = int(self.body.position.y)
        pygame.draw.circle(SCREEN, self.color, (x,y), self.size)
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_image_rect = rotated_image.get_rect(center = (x,y))
        if NO2.shape.collision_type in range(201,251):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(NO_text, (x-NO_text.get_rect().width/2,y-NO_text.get_rect().height/2))
            SCREEN.blit(two_text, (x-(two_text.get_rect().width/2)+13,y-(two_text.get_rect().height/2)+7))
        elif NO2.shape.collision_type in range(51,101):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(NO_text, (x-NO_text.get_rect().width/2,y-NO_text.get_rect().height/2))

    def react1(self, arbiter, space, data):
        if self.shape.collision_type in range(201,251):
           self.shape.collision_type -= 150
        return True
    
    def react2(self, arbiter, space, data):
        if self.shape.collision_type in range(51,101):
           self.shape.collision_type += 150
        return True

class O2():
    def __init__(self, x, y, size, collision_type, ):
        self.size = size
        mass = self.size**2
        self.color = (100, 100, 255)
        self.angle = randint(0, 359)
        coeff = 80000/mass
        self.body = pymunk.Body(mass)
        
        self.body.position = (x, y)
        self.body.velocity = (coeff*math.cos(self.angle*math.pi/180), coeff*math.sin(self.angle*math.pi/180))
        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 1
        self.shape.density = 1
        self.shape.collision_type = collision_type
        space.gravity = 0,0
        space.add(self.body, self.shape)
    
    def draw(self,angle,image):
        x = int(self.body.position.x)
        y = int(self.body.position.y)
        pygame.draw.circle(SCREEN, self.color, (x,y), self.size)
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_image_rect = rotated_image.get_rect(center = (x,y))
        SCREEN.blit(rotated_image, rotated_image_rect)
        SCREEN.blit(O_text, (x-O_text.get_rect().width/2,y-O_text.get_rect().height/2))
        SCREEN.blit(two_text, (x-(two_text.get_rect().width/2)+10,y-(two_text.get_rect().height/2)+7))

class O():
    def __init__(self, x, y, size, collision_type, ):
        self.size = size
        mass = self.size**2
        self.color = (100, 100, 255)
        self.angle = randint(0, 359)
        coeff = 80000/mass
        self.body = pymunk.Body(mass)
        
        self.body.position = (x, y)
        self.body.velocity = (coeff*math.cos(self.angle*math.pi/180), coeff*math.sin(self.angle*math.pi/180))
        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 1
        self.shape.density = 1
        self.shape.collision_type = collision_type
        space.gravity = 0,0
        space.add(self.body, self.shape)
    
    def draw(self,angle,image):
        x = int(self.body.position.x)
        y = int(self.body.position.y)
        pygame.draw.circle(SCREEN, self.color, (x,y), self.size)
        rotated_image = pygame.transform.rotate(image, angle)
        rotated_image_rect = rotated_image.get_rect(center = (x,y))
        
        if O.shape.collision_type in range(401,501):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(O_text, (x-O_text.get_rect().width/2,y-O_text.get_rect().height/2))
        elif O.shape.collision_type in range(301,401):
            SCREEN.blit(rotated_image, rotated_image_rect)
            SCREEN.blit(O_text, (x-O_text.get_rect().width/2,y-O_text.get_rect().height/2))
            SCREEN.blit(two_text, (x-(two_text.get_rect().width/2)+10,y-(two_text.get_rect().height/2)+7))

    def react(self, arbiter, space, data):
        if self.shape.collision_type in range(401,501):
           self.shape.collision_type -= 100
        return True

#reaction defs check?

def create_segement(pos1, pos2):
    segment_body = pymunk.Body(body_type = pymunk.Body.STATIC)
    segment_shape = pymunk.Segment(segment_body, pos1, pos2, 10)
    segment_shape.elasticity = 1
    space.add(segment_body, segment_shape)

counter = count(1)

pygame.init()
fps = 60
BLACK = (0,0,0)
WHITE = (255,255,255)
pos_tl = (0,0)
pos_tr = (800,0)
pos_bl = (0,800)
pos_br = (800,800)
segment1 = create_segement(pos_tl, pos_tr)
segment2 = create_segement(pos_tr, pos_br)
segment3 = create_segement(pos_br, pos_bl)
segment4 = create_segement(pos_bl, pos_tl)

NOs = [NO(700, 700, 20, i) for i in range(1,numberNOs + 1)]
O3s = [O3(100, 100, 22, i+100) for i in range(1,numberO3s + 1)]
NO2s = [NO2(700, 700, 22, i+200) for i in range(1,numberNO2s+1)]
O2s = [O2(400, 400, 22, i+300) for i in range(1,numberO2s+1)]
Os = [O(100, 100, 22, i+400) for i in range(1,numberOs+1)]

WIDTH, HEIGHT = 800, 800
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Collisions")

CLOCK = pygame.time.Clock()

sky_image = pygame.image.load(resource_path("sky.jpg")).convert_alpha()
NO_image = pygame.image.load(resource_path("NO.png")).convert_alpha()
O3_image = pygame.image.load(resource_path("O3.png")).convert_alpha()
NO2_image = pygame.image.load(resource_path("NO2.png")).convert_alpha()
O2_image = pygame.image.load(resource_path("O2.png")).convert_alpha()
O_image = pygame.image.load(resource_path("O.png")).convert_alpha()


#reaction handlers check?
#collision handler for NO initial + O3 reaction
for x in range(101,numberO3s+101):
    handlers1 = [space.add_collision_handler(i,x) for i in range(1,numberNOs+1)]
    for i, handler1 in enumerate(handlers1):
        handler1.begin = NOs[i].react1

for x in range(1,numberNOs+1):
    handlers2 = [space.add_collision_handler(x,i) for i in range(101,numberO3s+101)]
    for i, handler2 in enumerate(handlers2):
        handler2.pre_solve = O3s[i].react

#collision handler for NO2initial + O reaction
for x in range(401,numberOs+401):
    handlers3 = [space.add_collision_handler(i,x) for i in range(201,numberNO2s+201)]
    for i, handler3 in enumerate(handlers3):
        handler3.begin = NO2s[i].react1

for x in range(201,numberNO2s+201):
    handlers4 = [space.add_collision_handler(x,i) for i in range(401,numberOs+401)]
    for i, handler4 in enumerate(handlers4):
        handler4.pre_solve = Os[i].react

#collision handler for NO(NO2initial) + O3 reaction
for x in range(101,numberO3s+101):
    handlers5 = [space.add_collision_handler(i,x) for i in range(51,numberNO2s+51)]
    for i, handler5 in enumerate(handlers5):
        handler5.begin = NO2s[i].react2

for x in range(51,numberNO2s+51):
    handlers6 = [space.add_collision_handler(x,i) for i in range(101,numberO3s+101)]
    for i, handler6 in enumerate(handlers6):
        handler6.pre_solve = O3s[i].react

#collision handler for NO2(NOinitial) + O reaction
for x in range(401,numberOs+401):
    handlers7 = [space.add_collision_handler(i,x) for i in range(251,numberNOs+251)]
    for i, handler7 in enumerate(handlers7):
        handler7.begin = NOs[i].react2

if numberOs > 0:
    for x in range(251,numberNOs+251):
        handlers8 = [space.add_collision_handler(x,i) for i in range(401,numberOs+401)]
        for i, handler8 in enumerate(handlers8):
            handler8.pre_solve = Os[i].react

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    SCREEN.blit(sky_image, (0,0))

    #renderer check?
    for NO in NOs:
        if NO.shape.collision_type in range(1,51):
            NO.draw(math.degrees(NO.body.angle)*3.0e13,NO_image)
        if NO.shape.collision_type in range(251,301):
            NO.draw(math.degrees(NO.body.angle)*3.0e13,NO2_image)

    for O3 in O3s:
        if O3.shape.collision_type in range(101,201):
            O3.draw(math.degrees(O3.body.angle)*3.0e13,O3_image)
        if O3.shape.collision_type in range(301,451):
            O3.draw(math.degrees(O3.body.angle)*3.0e13,O2_image) 

    for NO2 in NO2s:
        if NO2.shape.collision_type in range(201,251):
            NO2.draw(math.degrees(NO2.body.angle)*3.0e13,NO2_image)
        if NO2.shape.collision_type in range(51,101):
            NO2.draw(math.degrees(NO2.body.angle)*3.0e13,NO_image)

    for O2 in O2s:
        if O2.shape.collision_type in range(301,401):
            O2.draw(math.degrees(O2.body.angle)*3.0e13,O2_image)
    
    for O in Os:
        if O.shape.collision_type in range(401,501):
            O.draw(math.degrees(O.body.angle)*3.0e13,O_image)
        if O.shape.collision_type in range(301,401):
            O.draw(math.degrees(O.body.angle)*3.0e13,O2_image)

    pygame.draw.line(SCREEN, BLACK, pos_tl, pos_tr, 10)
    pygame.draw.line(SCREEN, BLACK, pos_tr, pos_br, 10)
    pygame.draw.line(SCREEN, BLACK, pos_br, pos_bl, 10)
    pygame.draw.line(SCREEN, BLACK, pos_bl, pos_tl, 10)

    pygame.display.flip()

    CLOCK.tick(fps)
    space.step(1/fps)