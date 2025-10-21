
import pygame
import os
import random
import hashlib

FPS = 60
WIDTH = 350
HEIGHT= 300
black = (0,0,0)
white = (225,225,225)
GREEN = (0,0,225)
RED = (255,0,0)
YELLOW = (255,255,0)
c = 100
v = 200

n = 400
score='正版'
BPM = 10
z = 30
d = 450
e = 300


# 系统初始化
pygame.init()
scree = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('1')
clock = pygame.time.Clock()

font_name = 'cef font.ttf'

#分组        
all_sprites = pygame.sprite.Group()


cunt = random.randint(1,16)
#字体
folder = os.getcwd()
#font_name = pygame.font.match_font('cef font')
font_name = os.path.join(folder,'cef font.ttf')

def draw_text(surf,text,size,x,y):
    font = pygame.font.Font(font_name,size)
    text_surface = font.render(text,True,white)
    text_rect = text_surface.get_rect()
    text_rect.centerx = x
    text_rect.top = y
    surf.blit(text_surface,text_rect)

#判断
show_init = True
with open('mingdan.txt','r',encoding='utf-8') as file :
    student = file.readlines()
b = 300

with open('miyao.txt') as file1 :
    miyao = file1.read()
with open('mima.txt') as file2 :
    mima = file2.read()
with open('zongrenshu.txt') as file3 :
    zongrenshu = file3.read()

shal = hashlib.sha1()
data = miyao
shal.update(data.encode('utf-8'))
miyaoa = shal.hexdigest()
print(miyaoa)

running = True
mousedown = False
while running:
    i = 0
    i = i + FPS
    print(i)
    
    
    clock.tick(FPS)
    
    #miyao = 101
    #with open('miyao.txt') as file :
    #    miyao = file.read()
    #with open('mima.txt') as file :
    #    mima = file.read() 
    
    
    if mima == miyaoa :
          
        for event in pygame.event.get():
    
            if event.type == pygame.MOUSEBUTTONDOWN:
                cunt = random.randint(1,int(zongrenshu))
                print(cunt)
                if cunt == cunt :
                    score = student[cunt]
               
            if event.type == pygame.MOUSEBUTTONUP:
                    score = 0
                    cunt = 0
           
            if event.type == pygame.QUIT:
                 running = False
           
        #更新对象
    all_sprites.update()
   
   
    #画面显示
    if i == 60:
        scree.fill(black)
        all_sprites.draw(scree)
        draw_text(scree,str(score),100,WIDTH/2,100)
    
   
    pygame.display.update()