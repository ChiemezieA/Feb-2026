# importing the pygame library
import pygame
from pygame import draw, display

# the following code starts pygame and sets the screen size to 600 
# for the width and 400 for the height
pygame.init()
window = display.set_mode((600, 400))
display.set_caption("A Small House")
window.fill("blue")

# the following code sets the build by using rectangles

background = pygame.Rect(0, 220, 600, 400)
house = pygame.Rect(90, 180, 300, 400)
door = pygame.Rect(190, 215, 100, 140)
window1 = pygame.Rect(110, 215, 60, 60)
window2 = pygame.Rect(310, 215, 60, 60)
window1_1 = pygame.Rect(110, 215, 30, 60)
window1_2 = pygame.Rect(310, 215, 30, 60)
doorKnob = pygame.Rect(265, 284, 15, 5)
roof = pygame.Rect(80, 140, 320, 50)
fence1 =pygame.Rect(400, 200, 50, 250)
fence2 =pygame.Rect(470 , 200, 50, 250)
fence3 =pygame.Rect(540, 200, 50, 250)

# drawing the different parts by using the window variable,
# with colour and variables for the different parts
draw.rect(window, "green", background)
draw.rect(window, "red", house)
draw.rect(window, "orangered", door)
draw.rect(window, "blue", window1)
draw.rect(window, "blue", window2)
draw.rect(window, "grey", doorKnob)
draw.rect(window, "grey", window1_1)
draw.rect(window, "grey", window1_2)
draw.rect(window, "brown", roof)
draw.rect(window, "tan" , fence1) 
draw.rect(window, "tan" , fence2)
draw.rect(window, "tan" , fence3)

# this shows my drawings on the screen      
display.flip()

# update display to clear when I close and to 
# draw when I press run
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # ✅ handles close button
            running = False

pygame.quit()
