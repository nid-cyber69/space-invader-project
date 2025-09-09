import math
import random 
import pygame

screen_width=800
screen_height=600
player_startx=370
player_starty=380
enemy_start_min=50
enemy_start_max=150
enemy_speedx=4
enemy_speedy=40
bullet_speedy=10
collison_distance=27

pygame.init()

screen=pygame.display.set_mode((screen_width,screen_height))
background=pygame.image.load("background.png")
pygame.display.set_caption("space invader")
icon=pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
player_image=pygame.image.load("player.png")
playerx=player_startx
playery=player_starty
playerx_change=0

enemy_image=[]
enemyx=[]
enemyy=[]
enemyx_change=[]
enemyy_change=[]
no_of_enemies=6

for _i in range(no_of_enemies):
    enemy_image.append(pygame.image.load("enemy.png"))
    enemyx.append(random.randint(00,screen_width-64))
    enemyy.append(random.randint(enemy_start_min,enemy_start_max))
    enemyx_change.append(enemy_speedx)
    enemyy_change.append(enemy_speedy)

bullet_image=pygame.image.load("bullet.png")
bulletx=0
bullety=player_starty
bulletx_change=0
bullety_change=bullet_speedy
bullet_state="ready"

score_value = 0

font = pygame.font.Font('freesansbold.ttf', 32)

textX = 10

textY = 10

over_font=pygame.font.Font("freesansbold.ttf",64)
def show_score(x,y):
    score=font.render("score:"+str(score_value),True,(255,255,255))
    score.blit(score,(x,y))

def game_over_text():
    over_text=over_font.render("game over",True,(255,255,255))
    screen.blit(over_text,(200,250))

def player(x,y):
    screen.blit(player_image,(x,y))
    
def enemy(x,y,i):
    screen.blit(enemy_image[i],(x,y))

def fire_bullet(x,y):
    global bullet_state
    bullet_state="fire"
    screen.blit(bullet_image,(x+16,y+10))

def collison(enemyx,enemyy,buletx,bullety):
    distance=math.sqrt((enemyx-bulletx)**2+(enemyy-bullety)**2)
    return distance<collison_distance

running=True
while running:
    screen.fill((0,0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
          running = False
        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_LEFT:
              playerX_change = -5
          if event.key == pygame.K_RIGHT:
              playerX_change = 5
          if event.key == pygame.K_SPACE and bullet_state == "ready":
              bulletX = playerx
              fire_bullet(bulletX, bullety)
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
          playerX_change = 0

    playerx+=playerx_change
    playerx=max(0,min(playerx,screen_width-64))
    for i in range(no_of_enemies):
        if enemyy[i]>340:
            for j in range(no_of_enemies):
                enemyy[j]=2000
            game_over_text()
            break


        enemyx[i] += enemyx_change[i]
        if enemyx[i] <= 0 or enemyx[i] >= screen_width - 64:
            enemyx_change[i] *= -1
            enemyy[i] += enemyy_change[i]

        # Collision Check
        if collison(enemyx[i], enemyy[i], bulletx, bullety):
            bulletY = player_starty
            bullet_state = "ready"
            score_value += 1
            enemyx[i] = random.randint(0, screen_width - 64)
            enemyy[i] = random.randint(enemy_start_min, enemy_start_max)

        enemy(enemyx[i], enemyy[i], i)

    # Bullet Movement
    if bullety <= 0:
        bulletY =player_starty
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletx, bullety)
        bullety -= bullety_change

    player(playerx, playery)
    show_score(textX, textY)
    pygame.display.update()
