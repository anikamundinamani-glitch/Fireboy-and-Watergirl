import pgzrun
import random
import time

WIDTH = 800
HEIGHT = 500

message = ''
score1 = 0
score2 = 0
last_point_time = time.time()
gameover = False

fireboy = Actor('fireboy')
fireboy.pos = (750, 250)
watergirl = Actor('watergirl')
watergirl.pos = (50, 250)

def draw():
    screen.clear()
    if gameover == False:
        screen.fill('grey')
        screen.draw.text(message, center = (400, 50), color = 'black')
        screen.draw.text('Score 1 = {}'.format(int(score1)), center = (50, 50), color = 'black')
        screen.draw.text('Score 2 = {}'.format(score2), center = (750, 50), color = 'black')
        fireboy.draw()
        watergirl.draw()
    if gameover:
        screen.fill('pink')
        screen.draw.text('GAME OVER', center = (400, 250), fontsize = 60, color = 'black')
        screen.draw.text("Player 1's final score is {}".format(int(score1)), center = (400, 300), color = 'black')
        screen.draw.text("Player 2's final score is {}".format(score2), center = (400, 200), color = 'black')

def update():
    global message, score1, score2, last_point_time
    if keyboard.left:
        if fireboy.x >= 25:
            fireboy.x -= 3
    if keyboard.right:
        if fireboy.x <= 725:
            fireboy.x += 3
    if keyboard.up:
        if fireboy.y >= 50:
            fireboy.y -= 3
    if keyboard.down:
        if fireboy.y <= 400:
            fireboy.y += 3
    if fireboy.colliderect(watergirl):
        if gameover == False:
            score1 += 0.2
            message = 'Oh no!'
            time.sleep(0.1)
    else:
        current_time = time.time()
        if current_time - last_point_time >= 2:
            if gameover == False:
                score2 += 1
                last_point_time = current_time
                message = 'You will never catch me!'

    if keyboard.a:
        if watergirl.x >= 25:
            watergirl.x -= 3
    if keyboard.d:
        if watergirl.x <= 725:
            watergirl.x += 3
    if keyboard.w:
        if watergirl.y >= 50:
            watergirl.y -= 3
    if keyboard.s:
        if watergirl.y <= 400:
            watergirl.y += 3
    
def timeup():
    global gameover
    gameover = True

clock.schedule(timeup, 60.0)

pgzrun.go()
