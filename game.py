import pygame
from moviepy import VideoFileClip
import moviepy

pygame.init()
video = moviepy.VideoFileClip("C:/Users/as20877/Downloads/cuntydivahhh/res/bitmap/movie/Miku_Jingle_Bells.mp4")
video.preview()

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

# button check

action_button_x = False
action_button_o = False
action_button_tri = False
action_button_squ = False

# init bullshit

pygame.mixer.init()

pygame.key.set_repeat(0)

def PlaySound(n):
    match n:
        case 1:
            pygame.mixer.Sound.play(pygame.mixer.Sound(file="C:/Users/as20877/Downloads/cuntydivahhh/res/sound/input/note.wav"))

def CheckForInput():
    global running
    global action_button_x
    global action_button_o
    global action_button_tri
    global action_button_squ

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_s] != True and action_button_x:
        action_button_x = False

    if keys[pygame.K_s] and action_button_x != True:
        PlaySound(1)
        action_button_x = True

    if keys[pygame.K_d] != True and action_button_o:
        action_button_o = False

    if keys[pygame.K_d] and action_button_o != True:
        PlaySound(1)
        action_button_o = True

    if keys[pygame.K_w] != True and action_button_tri:
        action_button_tri = False

    if keys[pygame.K_w] and action_button_tri != True:
        PlaySound(1)
        action_button_tri = True

    if keys[pygame.K_a] != True and action_button_squ:
        action_button_squ = False

    if keys[pygame.K_a] and action_button_squ != True:
        PlaySound(1)
        action_button_squ = True

def Draw():
    pygame.Surface.fill(screen, (255,255,255))

while running:

    CheckForInput()
    Draw()

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()