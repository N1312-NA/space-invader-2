import pygame
import random
pygame.init()
s=pygame.display.set_mode((800,600))
pygame.display.set_caption("Space Invaders + Sound")
c=pygame.time.Clock()
bg=pygame.image.load('space_bg.jpg') # Stars background
snd=pygame.mixer.Sound('shoot.wav')  # Shoot sound
c1,c2=(0,100,255),(255,50,50)       # Colors
x,y=100,400                          # Player
ex,ey=600,200                        # Enemy
score=0
pygame.time.set_timer(pygame.USEREVENT,2000)
r=True
while r:
 for e in pygame.event.get():
  if e.type==pygame.QUIT:r=False
  if e.type==pygame.USEREVENT:c1,c2=(random.randint(50,255),)*3,(random.randint(50,255),)*3
 k=pygame.key.get_pressed()
 x-=5*(k[pygame.K_LEFT]and x>0);x+=5*(k[pygame.K_RIGHT]and x<750)
 y-=5*(k[pygame.K_UP]and y>0);y+=5*(k[pygame.K_DOWN]and y<550)
 if abs(x-ex)<45 and abs(y-ey)<45:score+=1;snd.play();ex,ey=random.randint(50,750),random.randint(50,400)
 s.blit(pygame.transform.scale(bg,(800,600)),(0,0))
 pygame.draw.rect(s,c1,(x,y,50,50))
 pygame.draw.rect(s,c2,(ex,ey,40,40))
 f=pygame.font.Font(None,36)
 s.blit(f.render(f"Score: {score}",0,(255,255,255)),(10,10))
 pygame.display.flip();c.tick(60)
pygame.quit();