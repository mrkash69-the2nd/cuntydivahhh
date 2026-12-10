import pygame
from moviepy import VideoFileClip

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
clip = VideoFileClip("C:/Users/as20877/Downloads/Miku_Jingle_Bells.mp4")
pygame.key.set_repeat(0)
running = True
start_ticks = pygame.time.get_ticks()
pygame.mixer.init()

# button check

action_button_x = False
action_button_o = False
action_button_tri = False
action_button_squ = False

def init():
    if clip.audio:
        clip.audio.write_audiofile("C:/Users/as20877/Downloads/cuntydivahhh/res/temp_audio.mp3", logger=None)
        pygame.mixer.music.load("C:/Users/as20877/Downloads/cuntydivahhh/res/temp_audio.mp3")
        pygame.mixer.music.play()

def PlaySound(sound):
    match sound:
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

def DrawGUI(surface):

    pygame.draw.circle(surface, (255, 0, 0), (100, 100), 50)

def Draw():
    current_time = (pygame.time.get_ticks() - start_ticks) / 1000.0

    while current_time >= clip.duration:
        running = False
        continue

    frame = clip.get_frame(current_time)
    frame_surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
    frame_surface = pygame.transform.scale(frame_surface, (1280, 720))

    DrawGUI(frame_surface)

    screen.blit(frame_surface, (0, 0))
    pygame.display.flip()
    
    clock.tick(clip.fps)

init()

while running:

    CheckForInput()
    Draw()

    pygame.display.flip()

pygame.quit()