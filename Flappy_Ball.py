import pgzrun 
import os
os.environ["SDL_VIDEO_CENTERED"] = "1"
WIDTH = 700
HEIGHT  = 750
TITLE = "BOUNCY BALL"
GRAVITY = 2000.0

class Ball():
    def __init__(self,cx,cy,radius,color):
        self.radius = radius
        self.color = color
        self.cx = cx
        self.cy = cy
        self.vy = 0
        self.vx = 200
        

    def draw_circle(self):
        screen.draw.filled_circle((self.cx,self.cy),self.radius,self.color)
        screen.draw.filled_circle((self.cx,self.cy),self.radius,self.color)
        screen.draw.filled_circle((self.cx,self.cy),self.radius,self.color)
        

Ball1 = Ball(50,100,40,"red")
Ball2 = Ball(230,120,40,"green")
Ball3 = Ball(550,120,40,"blue")
def draw():
    screen.clear()
    Ball1.draw_circle()
    Ball2.draw_circle()
    Ball3.draw_circle()
    

def update(dt):
     uy = Ball1.vy
     Ball1.vy = Ball1.vy + GRAVITY*dt
     Ball1.cy= Ball1.cy + (uy + Ball1.vy) * 0.5 * dt
     if Ball1.cy > 750:
         Ball1.vy = -Ball1.vy * 0.82
         Ball1.cy = HEIGHT - Ball1.radius
     Ball1.cx = Ball1.cx + Ball1.vx * dt
     if Ball1.cx > 700 or Ball1.cx < 0:
         Ball1.vx = -Ball1.vx 
     uy = Ball2.vy
     Ball2.vy = Ball2.vy + GRAVITY*dt
     Ball2.cy= Ball2.cy + (uy + Ball2.vy) * 0.5 * dt
     if Ball2.cy > 750:
         Ball2.vy = -Ball2.vy * 0.82
         Ball2.cy = HEIGHT - Ball2.radius
     Ball2.cx = Ball2.cx + Ball2.vx * dt
     if Ball2.cx > 700 or Ball2.cx < 0:
         Ball2.vx = -Ball2.vx 
     uy = Ball3.vy
     Ball3.vy = Ball3.vy + GRAVITY*dt
     Ball3.cy= Ball3.cy + (uy + Ball3.vy) * 0.5 * dt
     if Ball3.cy > 750:
         Ball3.vy = -Ball3.vy * 0.82
         Ball3.cy = HEIGHT - Ball3.radius
     Ball3.cx = Ball3.cx + Ball3.vx * dt
     if Ball3.cx > 700 or Ball3.cx < 0:
         Ball3.vx = -Ball3.vx
def on_key_down(key):
    if key == keys.SPACE:
         Ball1.cy = Ball1.cy - 56
         Ball2.cy = Ball2.cy - 40
         Ball3.cy  = Ball3.cy -70






     



pgzrun.go()




        


