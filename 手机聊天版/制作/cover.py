from PIL import Image,ImageDraw,ImageFont
from script import *
import numpy as np,math,random
dragon=Image.open('素材/白龙娘封面.png').convert('RGBA')
ink='#130f35'
def text(d,x,y,s,n,col,sw=0,w=900,anchor='mm'):
    ft=ImageFont.truetype('C:/Windows/Fonts/NotoSansSC-VF.ttf',n);ft.set_variation_by_axes([w])
    d.text((x,y-n*.1),s,anchor=anchor,font=ft,fill=col,stroke_width=sw,stroke_fill=ink)
def cover(w,h,out):
    vert=w<h
    W=1800;H=round(W*h/w)
    y,x=np.ogrid[:H,:W]
    bloom=np.maximum(0,1-np.hypot(x-(910 if vert else 1410),y-H*.6)/1550)
    rgb=np.array([26,19,68])+bloom[:,:,None]*np.array([125,94,174])
    im=Image.fromarray(rgb.astype('uint8'));d=ImageDraw.Draw(im,'RGBA')
    for j in range(0,H,24):
        for i in range(0,W,24):
            d.ellipse((i,j,i+5,j+5),fill=(245,220,255,26))
    for i in range(0,360,12):
        a=math.radians(i)
        cx=960 if vert else 1440;cy=int(H*.58)
        d.polygon([(cx+math.cos(t)*r,cy+math.sin(t)*r) for t,r in [(a,440),(a-.018,3150),(a+.065,3150)]],(216,216,255,21))
    random.seed(10)
    for _ in range(49):
        x=random.randint(30,W-30);y=random.randint(40,H-50);r=random.randint(6,34)
        d.polygon([(x+math.cos(a*math.pi/4)*r*(1 if a%2==0 else .22),y+math.sin(a*math.pi/4)*r*(1 if a%2==0 else .22)) for a in range(8)],random.choice(['#e7ceff','#fef8d5','#a6fff4']))
    size=(1800 if H<2800 else 2220) if vert else (1030 if H<1150 else 1240)
    ob=dragon.resize((size,size),Image.Resampling.LANCZOS)
    im.paste(ob,((W-size)//2 if vert else 1390-size//2,H-size+(138 if vert else 42)),ob)
    def big(x,y,s,n,c):
        text(d,x,y+20,s,n,ink,19);text(d,x,y,s,n,c,14)
    def say(x,y,n,ww):
        hh=int(n*1.7)
        d.rounded_rectangle((x-ww//2,y-hh//2,x+ww//2,y+hh//2),hh//2,'#adf7e5',ink,11)
        if vert:
            d.polygon([(x+112,y+hh//2-31),(x+201,y+hh//2+43),(x+203,y+hh//2-33)],ink)
            d.polygon([(x+71,y+hh//2-70),(x+190,y+hh//2+21),(x+189,y+hh//2-55)],'#adf7e5')
        else:
            d.polygon([(x+ww//2-40,y+11),(x+ww//2+46,y+hh//2-11),(x+ww//2-65,y+hh//2-7)],ink)
            d.polygon([(x+ww//2-89,y-12),(x+ww//2+13,y+hh//2-24),(x+ww//2-91,y+hh//2-19)],'#adf7e5')
        text(d,x+18,y,'退吧。',n,ink)
    if vert:
        top=276 if H<2800 else 460
        big(900,top,'我要退订',292,'#fffdf4')
        big(900,top+312,'ChatGPT',315,'#ffdf6e')
        say(379,top+747,158,618)
    else:
        top=H//2
        big(502,top-233,'我要退订',205,'#fffdf4')
        big(510,top+4,'ChatGPT',198,'#ffdd74')
        say(440,top+282,136,630)
    im.resize((w,h),Image.Resampling.LANCZOS).save(out,quality=94,subsampling=0)
for target in ['B站','小红书']:
    for k,w,h in ([('16x9',1920,1080),('4x3',1600,1200)] if target=='B站' else [('3x4',1242,1656),('9x16',1080,1920)]):
        cover(w,h,target+'/封面-'+k+'.jpg')


