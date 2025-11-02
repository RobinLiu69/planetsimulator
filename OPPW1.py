import pygame
import math
import random
import scipy.constants as constant

#my best Achievement:If by my life or death I can protect you, I will.
# final score:610.22,how many planet is in a steady syatem:4
# ,mix_planets:6,explodes:6
#hope you enyoj my game and learn new stuff in my code thx!
#(Im just a noob in coding)
#author:Robin, OSS


# DOGDOG最高分
# plane crash to mixed
# xv:-1.9387063001704736,yv:2.8124067097745273
# End game
# A achievement got:Went ka-boom.
# Score+750000
# -------------
# final score:88.0,how many planet is in a steady syatem:0
# ,mix_planets:12,explodes:53
# -------------
pygame.init()
score=0
width=1500
height=900
mix_planets=0
mix_stars=0
explodes=0
Achievements=0
diedto=0
text_font=pygame.font.Font("Arcade.ttf",30)
win=pygame.display.set_mode((width, height))
def drawText(text, font, textColor, x, y, screen):
    img = font.render(text, True, textColor)
    screen.blit(img, (x, y))
    
def colorPlus(self1, self2):
    r=(self1.color[0]+self2.color[0])/2
    g=(self1.color[1]+self2.color[1])/2
    b=(self1.color[2]+self2.color[2])/2
    return (r,g,b)
def distance(self1,self2):
    x1=self1.x
    x2=self2.x
    y1=self1.y
    y2=self2.y
    if type(self1)==Rect:
        x1=self1.x+(self1.width/2)
        y1=self1.y+(self1.height/2)
    if type(self2)==Rect:
        x2=self2.x+(self2.width/2)
        y2=self2.y+(self2.height/2)
    dx=(x2)-(x1)#r=2pixel
    dy=(y2)-(y1)#r=2pixel
    return (((dx)**2+(dy)**2)**0.5),math.degrees(math.atan2(dy,dx))
def xyVelocityToOneDerectionVelocity(self1):
    V=((self1.xv)**2+(self1.yv)**2)**0.5
    d=math.degrees(math.atan2(self1.yv,self1.xv))
    return V,d
def planetsCollision(self1,self2,r):
    global run,mix_planets,score,explodes,mix_stars,diedto
    self1V,self1D=xyVelocityToOneDerectionVelocity(self1)
    self2V,self2D=xyVelocityToOneDerectionVelocity(self2)
    if timer<=1296 and fuel==100:
        drawText("key.up,down,left,right to contral the player",text_font,(250,250,250),width/2-240,height/2-150,win)
        drawText("key.s to spawn stars,key.d to spawn plantes,key.q to end the game",text_font,(250,250,250),width/2-240,height/2-120,win)
        drawText("key.x to lock star potition(only when one star is alive can use)",text_font,(250,250,250),width/2-240,height/2-90,win)
    if (round(self1V,6)==0 or round(self2V,6)==0) and len(planets)==1 and timer<=1440:
        # print("safe")s
        return False
        # print(r<=self1.size+self2.size,max(self1V*self1.mass,self2V*self1.mass)/min(self1V*self1.mass,self2V*self1.mass)>=100)
    if r<=(self1.size+self2.size):
        if type(self1) == Rect or type(self2) == Rect:
            if type(self1) == Rect:
                diedto=self2.type
                print(f"plane crash to {self2.type}")
            else:
                diedto=self1.type
                print(f"plane crash to {self1.type}")
            run=False
            print(f"xv:{player.xv},yv:{player.yv}")
            return True
        elif (self1.type!="meteorite" and self2.type!="meteorite") and max(self1V*self1.mass,self2V*self1.mass)/min(self1V*self1.mass,self2V*self1.mass)>=10:
            if self1.type=="blackhole" or self2.type=="blackhole": 
                if self1.type=="planet" or self2.type=="planet":
                    mix_planets+=1
                elif self1.type=="star" or  self2.type=="star":
                    mix_stars+=1
                self1.type="dead"
                self2.type="dead"
                big_planet=self1
                if self1.mass<=self2.mass:
                    big_planet=self2
                new=Particle(big_planet.x, big_planet.y, big_planet.size, self1.mass+self2.mass, big_planet.color, "blackhole")
                new.mixed=self1.mixed+self2.mixed
                xF=self1.xv*self1.mass+self2.xv*self2.mass
                yF=self1.yv*self1.mass+self2.yv*self2.mass
                new.xv+=xF/new.mass
                new.yv+=yF/new.mass
                print("blackhole eat")
            else:
                if self1.type=="planet" or self2.type=="planet":
                    mix_planets+=1
                elif self1.type=="star" and  self2.type=="star":
                    mix_stars+=1
                self1.type="dead"
                self2.type="dead"
                big_planet=self1
                if self1.mass<=self2.mass:
                    big_planet=self2
                new=Particle(big_planet.x, big_planet.y, ((self1.size**2)+(self2.size**2))**0.5, self1.mass+self2.mass, (colorPlus(self1,self2)), "mixed")
                new.mixed=self1.mixed+self2.mixed
                xF=self1.xv*self1.mass+self2.xv*self2.mass
                yF=self1.yv*self1.mass+self2.yv*self2.mass
                new.xv+=xF/new.mass
                new.yv+=yF/new.mass
                print("planets mix")
            return True
        elif (self1.type!="meteorite" and self2.type!="meteorite") and max(self1V*self1.mass,self2V*self1.mass)/min(self1V*self1.mass,self2V*self1.mass)<10:
            if self1.type=="blackhole" or self1.type=="blackhole":
                self1.type="dead"
                self2.type="dead"
                big_planet=self1
                if self1.mass<=self2.mass:
                    big_planet=self2
                new=Particle(big_planet.x, big_planet.y, big_planet.size, self1.mass+self2.mass, big_planet.color, "blackhole")
                    # xF=self1.xv*self1.mass+self2.xv*self2.mass
                    # yF=self1.yv*self1.mass+self2.yv*self2.mass
                xF=self1.xv*self1.mass+self2.xv*self2.mass
                yF=self1.yv*self1.mass+self2.yv*self2.mass
                new.xv+=xF/new.mass
                new.yv+=yF/new.mass
                mix_planets+=1
                score+=40000
                print("blackhole eat")
                return True
            else:
                self1.type="dead"
                self2.type="dead"
                saverandom=range(0,random.randint(10,17))
                for i in saverandom:
                    new=Particle((self1.x+self2.x)/2, (self1.y+self2.y)/2, ((self1.size**2)+(self2.size**2))**0.5/len(saverandom)*0.5, 1, (random.randint(200,255), random.randint(25,150), 25), "meteorite")
                    # xF=self1.xv*self1.mass+self2.xv*self2.mass
                    # yF=self1.yv*self1.mass+self2.yv*self2.mass
                    new.xv+=2.5*random.uniform(-1,1)
                    new.yv+=2.5*random.uniform(-1,1)
                explodes+=1
                if score>=40000:
                    score-=40000
                print("planets exploded")
                return True
    return False
def gravityForce(self1,self2):
    r,d=distance(self1,self2)
    if r==0:
        return 0,d
    planetsCollision(self1,self2,r)
    F=constant.gravitational_constant*self1.mass*self2.mass/(r**2)
    # print(f"F:{F},d:{d},r:{r}")
    return F,d
def forceToVelocity(self1,F,d):
    xa=math.cos(math.radians(d))*F/self1.mass
    ya=math.sin(math.radians(d))*F/self1.mass
    return xa, ya
def moveWithGravity(self1,self2):
    # if self1.type!="meteorite" and self2.type!="meteorite":
    if self1.type!="dead" and self2.type!="dead":
        F,d=gravityForce(self1,self2)
        if F == 0:
            self1.type="dead"
            self2.type!="dead"
            return False
        xa,ya=forceToVelocity(self1,F,d)
        self1.xv+=xa
        self1.yv+=ya
        #print(f"xa:{xa},ya:{ya}")d
        xa,ya=forceToVelocity(self2,F,d+180)
        self2.xv+=xa
        self2.yv+=ya
        return True
    else:
        return False
    # else:
    #     return False
pygame.display.set_caption("gravity simulator")
planets=[]
point_histoy = []
class Particle:
    def __init__(self, x, y, size, mass, color, type):
        self.mixed = 0
        self.type = type
        self.x = x
        self.y = y
        self.xv = 0
        self.yv = 0
        self.mass = mass
        self.size = size
        self.density = mass/(size*100)
        self.color = color
        self.thickness = 2
        self.system = False
        self.point_histoy=[]
        if self.type=="meteorite":
            self.lifetime = 60
        planets.append(self)
    def display(self,screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.size, self.thickness)
    def add_point(self):
        pt = round(self.x), round(self.y)
        if not self.point_histoy or pt != self.point_histoy[-1]:
            self.point_histoy.append(pt)
    def move(self):
        self.x+=self.xv
        self.y+=self.yv
class Rect:
    def __init__(self, x, y, width, height, mass, color):
        self.type = "roket"
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.xv = 0
        self.yv = 0
        self.mass = mass
        self.size = width
        self.color = color
        self.thickness = 2
    def display(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height), 4)
    def follow(self,Ob):
        self.x=Ob.x
        self.y=Ob.y
    def move(self):
        global run
        self.x+=self.xv
        self.y+=self.yv
        if self.x<-20 or self.x>width+20 or self.y<-20 or self.y>height+20:
            print("plane fall into the void")
            run=False


def randomcreate(type):
    if type=="star":
        randomnuber=random.randint(1,4)#location
        if random.randint(1,1000)<=999:
            if randomnuber==1:#spawn at (-10,0~1500)
                new=Particle(-10,random.randint(0,height),random.randint(15,25)
                            ,random.randint(1000000000,6660000000000),(random.randint(150,200),random.randint(100,200),random.randint(100,200)), type)
                new.xv=random.random()*random.uniform(0,0.2)
                new.yv=random.random()*random.uniform(-0.2,0.2)
            else:
                if randomnuber==2:#spawn at (2010,0~1500)
                    new=Particle(width+10,random.randint(0,height),random.randint(15,25)
                                ,random.randint(1000000000,6660000000000),(random.randint(150,200),random.randint(100,200),random.randint(100,200)), type)
                    new.xv=random.random()*random.uniform(-0.2,0)
                    new.yv=random.random()*random.uniform(-0.2,0.2)
                else:
                    if randomnuber==3:#spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),-10,random.randint(15,25)
                                    ,random.randint(1000000000,6660000000000),(random.randint(150,200),random.randint(100,200),random.randint(100,200)), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(0,0.2)
                    else:
                        #spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),height+10,random.randint(15,25)
                                    ,random.randint(1000000000,6660000000000),(random.randint(150,200),random.randint(100,200),random.randint(100,200)), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(-0.2,0)
            return 750
        if random.randint(1,2)==1:
            type="whitehole"
            if randomnuber==1:#spawn at (-10,0~1500)
                new=Particle(-10,random.randint(0,height),random.randint(15,25)
                            ,666000000000000*-1,(random.randint(253,255),random.randint(253,255),random.randint(253,255)), type)
                new.xv=random.random()*random.uniform(0,0.2)
                new.yv=random.random()*random.uniform(-0.2,0.2)
            else:
                if randomnuber==2:#spawn at (2010,0~1500)
                    new=Particle(width+10,random.randint(0,height),random.randint(15,25)
                                ,666000000000000*-1,(random.randint(253,255),random.randint(253,255),random.randint(253,255)), type)
                    new.xv=random.random()*random.uniform(-0.2,0)
                    new.yv=random.random()*random.uniform(-0.2,0.2)
                else:
                    if randomnuber==3:#spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),-10,random.randint(15,25)
                                    ,666000000000000*-1,(random.randint(253,255),random.randint(253,255),random.randint(253,255)), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(0,0.2)
                    else:
                        #spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),height+10,random.randint(15,25)
                                    ,666000000000000*-1,(random.randint(253,255),random.randint(253,255),random.randint(253,255)), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(-0.2,0)
            return 75000
        else:
            type="blackhole"
            if randomnuber==1:#spawn at (-10,0~1500)
                new=Particle(-10,random.randint(0,height),random.randint(1,2)
                            ,666000000000000, (0, 0, 0), type)
                new.xv=random.random()*random.uniform(0,0.2)
                new.yv=random.random()*random.uniform(-0.2,0.2)
            else:
                if randomnuber==2:#spawn at (2010,0~1500)
                    new=Particle(width+10,random.randint(0,height),random.randint(1,2)
                                ,666000000000000, (0, 0, 0), type)
                    new.xv=random.random()*random.uniform(-0.2,0)
                    new.yv=random.random()*random.uniform(-0.2,0.2)
                else:
                    if randomnuber==3:#spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),-10,random.randint(1,2)
                                    ,666000000000000, (0, 0, 0), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(0,0.2)
                    else:
                        #spawn at (0~2000,-10)
                        new=Particle(random.randint(0,width),height+10,random.randint(1,2)
                                    ,666000000000000, (0, 0, 0), type)
                        new.xv=random.random()*random.uniform(-0.2,0.2)
                        new.yv=random.random()*random.uniform(-0.2,0)
            return 750000
    if type=="planet":
        randomnuber=random.randint(1,4)
        if randomnuber==1:#spawn at (-10,0~1500)
            new=Particle(-10,random.randint(0,height),random.randint(5,15)
                        ,random.randint(100,100000),(random.randint(100,200),random.randint(100,200),random.randint(100,200)), type)
            new.xv=random.random()*random.randint(0,3)
            new.yv=random.random()*random.randint(-3,3)
        else:
            if randomnuber==2:#spawn at (2010,0~1500)
                new=Particle(width+10,random.randint(0,height),random.randint(5,15)
                            ,random.randint(100,100000),(random.randint(100,200),random.randint(100,200),random.randint(100,200)), type)
                new.xv=random.random()*random.randint(-3,0)
                new.yv=random.random()*random.randint(-3,3)
            else:
                if randomnuber==3:#spawn at (0-2000,-10)
                    new=Particle(random.randint(0,width),-10,random.randint(5,15)
                                ,random.randint(100,100000),(random.randint(100,255),random.randint(100,255),random.randint(100,255)), type)
                    new.xv=random.random()*random.randint(-3,3)
                    new.yv=random.random()*random.randint(0,3)
                else:#spawn at (0-2000,1510)
                    new=Particle(random.randint(0,width),height+10,random.randint(5,15)
                                ,random.randint(100,100000),(random.randint(100,255),random.randint(100,255),random.randint(100,255)), type)
                    new.xv=random.random()*random.randint(-3,3)
                    new.yv=random.random()*random.randint(-3,0)
        return 500
    return None
run=True
fuel=100
timer=0
Asteroid=0
Systems=0
Max_size=0

clock=pygame.time.Clock()
dt = clock.tick(144)
# sun=Particle(1000,1000,10, 3330000000000, (200, 20, 20))
# Mercury=Particle(1300,700,10, 0.0055, (20, 200, 200))
earth=Particle(width/2,height/2,10, 10000, (20, 200, 20), "planet")
player=Rect(width/2,height/2-earth.size-5,5,5,1,(255, 255, 255))
# moon=Particle(500,200,5, 1/81, (200, 200, 200))
# Mercury.yv=1.5
# earth.xv=-0.5
# earth.yv=1
# moon.xv=-0.6
# moon.yv=1.1
earth.yv=-0
canSpawn=True
canSpawn1=True
canPushUp=True
canPushRight=True
canPushLeft=True
canPushDown=True
canDisplay=True
canStopStar=True
while run:
    clock.tick(160)
    timer+=1
    #print(f"b1.x:{ball1.x},b1.y:{ball1.y},b1.xv:{ball1.xv},b1.yv:{ball1.yv}")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
    keys=pygame.key.get_pressed()
    if keys[pygame.K_q]:
        run=False
    if keys[pygame.K_w] and canDisplay == True:
        print(f"""Score:{score},fuel left:{fuel},xv:{round(player.xv,6)},yv:{round(player.yv,6)},how many planet is in a steady syatem:{Systems},mix_planets:{mix_planets}
,explodes:{explodes},max_size:{Max_size}""")
        canDisplay=False
    elif not keys[pygame.K_w] and canDisplay == False:
        canDisplay=True
    if keys[pygame.K_UP] and canPushUp == True:
        if fuel>0:
            fuel-=1
            player.yv-=0.25
        else:
            print("no more fuel")
        canPushUp=False
    elif not keys[pygame.K_UP] and canPushUp == False:
        canPushUp=True
    if keys[pygame.K_DOWN] and canPushDown == True:
        if fuel>0:
            fuel-=1
            player.yv+=0.25
        else:
            print("no more fuel")
        canPushDown=False
    elif not keys[pygame.K_DOWN] and canPushDown == False:
        canPushDown=True
    if keys[pygame.K_RIGHT] and canPushRight == True:
        if fuel>0:
            fuel-=1
            player.xv+=0.25
        else:
            print("no more fuel")
        canPushRight=False
    elif not keys[pygame.K_RIGHT] and canPushRight == False:
        canPushRight=True
    if keys[pygame.K_LEFT] and canPushLeft == True:
        if fuel>0:
            fuel-=1
            player.xv-=0.25
        else:
            print("no more fuel")
        canPushLeft=False
    elif not keys[pygame.K_LEFT] and canPushLeft == False:
        canPushLeft=True
    if keys[pygame.K_s] and canSpawn == True:
        score+=randomcreate("star")
        canSpawn=False
    elif not keys[pygame.K_s] and canSpawn == False:
        canSpawn=True    
    if keys[pygame.K_d] and canSpawn1 == True:
        score+=randomcreate("planet")
        canSpawn1=False
    elif not keys[pygame.K_d] and canSpawn1 == False:
        canSpawn1=True        
    if keys[pygame.K_x] and canStopStar == True:
        count=0
        tag=0
        for self in planets:
            if self.type=="star":
                count+=1
                tag=self
        if count==1:
            tag.xv=0
            tag.yv=0
        canStopStar=False
    elif not keys[pygame.K_x] and canStopStar == False:
        canStopStar=True  
    win.fill((0, 0, 0))
    #print(f"F:%s,d:%s.."%(gravityForce(sun,earth)))
    for i in range(0,len(planets)):
        moveWithGravity(player,planets[i])
        for i2 in range(0,len(planets)):
            if i2 > i:
                moveWithGravity(planets[i], planets[i2])
                #print(f"%s.,%s."%(planets[i],planets[i2]))
    player.move()
    player.display(win)
    for self in planets:
        self.add_point()
        self.move()
        # print(len(self.point_histoy))
        self.display(win)
        if len(self.point_histoy)>=2:
            pygame.draw.lines(win,self.color,False,self.point_histoy)
        if len(self.point_histoy)%100==0 and self.system==False:
            score+=50
        if len(self.point_histoy)%100==0 and self.system==True:
            score+=125
        if len(self.point_histoy)%5000==0 and self.system==False:
            self.system=True
            score+=250000
            Systems+=1
        if Max_size<=self.size:
            Max_size=self.size
        if self.type=="meteorite" and self.lifetime>0:
            self.lifetime-=1
        if self.type=="meteorite" and self.lifetime==0:
            planets.remove(self)
            continue
        if self.x<-30 or self.x>width+30 or self.y<-30 or self.y >height+30:
            if score>=50000 and len(self.point_histoy)>=35:
                score-=50000
            planets.remove(self)
            continue
        if self.type=="dead":
            planets.remove(self)
    drawText("score:"+str(score),text_font,(250,250,250),15,height-120,win)
    drawText("fuel left:"+str(fuel),text_font,(250,250,250),15,height-80,win)
    drawText("xv:"+str(round(player.xv,2))+", yv:"+str(round(player.yv,2)),text_font,(250,250,250),15,height-20,win)
    drawText("steady syatem:"+str(Systems),text_font,(250,250,250),15,height-40,win)
    drawText("mix planet:"+str(mix_planets),text_font,(250,250,250),15,height-60,win)
    drawText("explode:"+str(explodes),text_font,(250,250,250),15,height-100,win)
    pygame.display.update()
    pygame.display.flip()

print("End game")
if earth in planets and Systems>=2:
    score+=5000000
    print("A achievement got:If by my life or death I can protect you, I will.")
    print("Score+5000000")
    Achievements+=1
if fuel == 100 and str(round(player.xv,6))==str(-0.0) and (str(round(player.yv,6))==str(0.0) or str(round(player.yv,6))==str(1e-06)):
    score+=10000
    print("A achievement got:I choose you over everyone.")
    print("Score+10000")
    Achievements+=1
if player.xv>=100 or player.yv>=100:
    score+=500000
    print("A achievement got:I am speed.")
    print("Score+500000")
    Achievements+=1
if explodes>=50:
    score+=750000
    print("A achievement got:Went ka-boom.")
    print("Score+750000")
    Achievements+=1
if Systems>=8:
    score+=1000000
    print("A achievement got:A bad system will beat a good person every time.")
    print("Score+1000000")
    Achievements+=1
if Max_size>=50:
    score+=1000000*Max_size*0.05
    print("A achievement got:The giant.")
    print("Score+1000000")
    Achievements+=1
if explodes==0 and mix_planets>=10:
    score+=1000000
    print("A achievement got:The world hero.")
    print("Score+1000000")
    Achievements+=1
for i in range(len(planets)):
    for i2 in range(len(planets)):
        if i2 > i:
            if self.mass >= 1000000 and self.system==True:
                score+=9999999
                print("A achievement got:Two-body problem.")
                print("Score+9999999")
                Achievements+=1
if mix_planets>=50:
    score+=250000
    print("A achievement got:Little eater.")
    print("Score+250000")
    Achievements+=1
if mix_stars>=5:
    score+=1000000
    print("A achievement got:Big eater.")
    print("Score+1000000")
    Achievements+=1
if diedto=="blackhole":
    score+=2500000
    print("A achievement got:Logic will get you from A to B. Imagination will take you everywhere.")
    print("Score+2500000")
    Achievements+=1
if Achievements>=6:
    score+=10000000
    print("A achievement got:A goal without a plan is only a dream.")
    print("Score+10000000")
print(f"""-------------
final score:{round(score/10000+(fuel*0.1)+mix_planets*0.1,2)},how many planet is in a steady syatem:{Systems}
,mix_planets:{mix_planets},explodes:{explodes}
-------------""")
pygame.quit()
