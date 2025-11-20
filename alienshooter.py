import random, pyautogui, pgzrun
WIDTH,HEIGHT= pyautogui.size()
TITLE="cosmic rouge"
player=Actor("spaceship01")
player.pos=WIDTH//2,HEIGHT-150
by=-150
def draw():
    screen.blit("spacebg01",(0,by))
    player.draw()


def update():
    global by
    by+=1
    if by >0:
        by=-150
    if keyboard.left:
        player.x-=10
    elif keyboard.right:
        player.x+=10








pgzrun.go()