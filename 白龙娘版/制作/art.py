from PIL import Image, ImageFont, ImageDraw,ImageFilter,ImageOps
import numpy as np, random, math, os
from functools import lru_cache
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
ink='#080f27';mint='#65f4cb';lemon='#ffdf55';red='#ff657c';white='#fffdf0';dim='#a6b6d2';panel='#101830'
@lru_cache(140)
def font(s,w=800):
    f=ImageFont.truetype('C:/Windows/Fonts/NotoSansSC-VF.ttf',int(s))
    f.set_variation_by_axes([w])
    return f
def txt(d,x,y,s,n,c=white,w=800,a='lm',b=0,bc=ink):
    d.text((round(x),round(y)),s,font=font(n,w),fill=c,anchor=a,stroke_width=b,stroke_fill=bc)
def box(d,rect,r,c,edge=None,k=0):
    d.rounded_rectangle(tuple(map(round,rect)),r,c,edge,k)
def oval(d,x,y,r,h,c,e=None,k=0):
    d.ellipse((x-r,y-h,x+r,y+h),c,e,k)
def star(d,x,y,s,c):
    d.polygon([(x+math.cos(i*math.pi/4)*s*(1 if i%2==0 else .29),y+math.sin(i*math.pi/4)*s*(1 if i%2==0 else .29)) for i in range(8)],c)
def paste(im,ob,x,y):
    im.paste(ob,(round(x-ob.width/2),round(y-ob.height/2)),ob)
from dragon import sprite,pose
@lru_cache(8)
def back(W,H,poster=False):
    y,x=np.ogrid[:H,:W]
    rad=np.hypot((x/W-(.72 if poster else .21)),(y/H-.55)*.78)
    a=np.clip(1-rad*1.52,0,1)**1.5
    if poster:a+=np.where(np.cos(np.arctan2(y-H*.55,x-W*.73)*24)>0,.125,0)
    rgb=([43,80,221],[38,114,33]) if poster else ([9,15,39],[35,62,133])
    im=Image.fromarray(np.clip(np.array(rgb[0])+a[:,:,None]*rgb[1],0,255).astype('uint8'))
    d=ImageDraw.Draw(im,'RGBA')
    step=26 if poster else 41
    for j in range(0,H,step):
        for i in range(0,W,step):oval(d,i,j,3 if poster else 2,3 if poster else 2,(192,214,255,43))
    return im
def sticker(im,x,y,s,fs,angle,col,fg=ink):
    w=round(font(fs,900).getlength(s)+fs*1.4)
    ob=Image.new('RGBA',(w+40,fs*2+45));d=ImageDraw.Draw(ob)
    box(d,(15,25,w+23,fs*2+26),fs//2,ink)
    box(d,(10,10,w+18,fs*2+12),fs//2,col,ink,9)
    txt(d,14+w/2,fs+3,s,fs,fg,900,'mm')
    paste(im,ob.rotate(angle,Image.Resampling.BICUBIC,expand=True),x,y)
def cover(dest,w,h):
    vert=h>w
    H=round(1600*h/w);im=back(1600,H,True).copy();d=ImageDraw.Draw(im)
    random.seed(55)
    for i in range(32):
        x=random.randrange(25,1580);y=random.randrange(25,H-20)
        if i%2:star(d,x,y,random.randint(12,43),random.choice([mint,white,lemon]))
        else:d.line((x,y,x+random.choice([-18,18]),y+32),random.choice([red,mint,lemon]),14)
    def headline(x,y,s,n,col):
        for off,sw in [(20,16),(0,14),(0,1)]:txt(d,x,y+off,s,n,ink if off else col,900,'mm',sw,ink if sw>1 else col)
    if vert:
        top=H*.46-419 if H<2400 else H*.46-368
        sticker(im,800,top-318,'实测 10 个 AI 子代理',72,3,mint)
        headline(800,top-32,'我要退订',302,white);headline(800,top+275,'ChatGPT',303,lemon)
        paste(im,sprite(3,2,990 if H<2400 else 1160),940,top+1040)
        sticker(im,394,top+650,'退吧。',148,10,white)
    else:
        y=H//2
        paste(im,sprite(3,2,668 if H<1000 else 800),1220,y+95)
        sticker(im,1235,y-(322 if H<1000 else 394),'退吧。',89,-6,white)
        sticker(im,430,y-281,'实测 10 个 AI 子代理',47,4,mint)
        headline(460,y-71,'我要退订',182,white);headline(457,y+139,'ChatGPT',176,lemon)
    im.resize((w,h),Image.Resampling.LANCZOS).save(dest,quality=95,subsampling=0,optimize=True)
if __name__=='__main__':
    for loc in ['B站','小红书']:
        for ratio,w,h in ([('16x9',1920,1080),('4x3',1600,1200)] if loc=='B站' else [('3x4',1242,1656),('9x16',1080,1920),('4x3',1600,1200),('16x9',1920,1080)]):
            cover(loc+'/封面-'+ratio+'.jpg',w,h)




