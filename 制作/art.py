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
@lru_cache(160)
def bot(mood='happy',size=600,angle=0,blink=False):
    im=Image.new('RGBA',(800,800));d=ImageDraw.Draw(im)
    # enamel shell, antenna and headphones
    d.line((396,186,362,83),ink,24);d.line((396,186,362,83),white,10)
    oval(d,362,79,43,43,lemon,ink,13);oval(d,349,67,11,10,white)
    for x in [93,707]:
        box(d,(x-60,287,x+60,468),52,'#229886',ink,16)
        box(d,(x-43,306,x+43,414),37,mint)
    box(d,(83,145,717,589),159,'#9fb4cc',ink,17)
    box(d,(96,154,704,543),148,white)
    box(d,(135,215,665,516),112,'#82d4c8',ink,11)
    box(d,(144,236,656,510),103,ink)
    box(d,(170,254,630,419),82,'#112543')
    for x in [224,576]:
        oval(d,x,425,32,13,red)
        for i in [-12,7]: d.line((x+i-4,432,x+i+4,418),'#ffb6a2',5)
    for x in [282,518]:
        if blink:box(d,(x-34,344,x+34,357),6,mint)
        elif mood in ['happy','wallet','laugh']:
            d.arc((x-44,322,x+44,428),195,345,mint,21)
        elif mood=='cry':
            d.line((x-47,360,x+44,360),mint,18)
            box(d,(x-23,367,x+23,529),16,'#57beff')
            d.line((x-9,384,x-9,499),'#aeeaff',7)
        elif mood=='shock':
            oval(d,x,351,52,54,white);oval(d,x+7,355,19,22,ink)
        elif mood=='think':
            box(d,(x-18,318,x+27,392),21,mint)
            d.line((x-37,286 if x<400 else 312,x+37,301 if x<400 else 296),mint,12)
        else:box(d,(x-23,306,x+23,400),22,mint)
    if mood=='cry':d.arc((360,399,440,478),204,336,mint,13)
    elif mood=='shock':oval(d,400,426,23,30,mint)
    elif mood=='laugh':
        d.chord((347,359,453,462),0,180,red);d.line((352,414,448,414),white,12)
    elif mood=='think':box(d,(365,419,435,431),6,mint)
    else:d.arc((352,360,448,442),16,164,mint,15)
    # compact body
    box(d,(245,568,555,751),72,'#9fb4cc',ink,16)
    box(d,(259,584,541,715),57,white)
    box(d,(344,617,456,678),26,ink)
    for i in range(3):oval(d,371+29*i,647,8,8,[red,lemon,mint][i])
    if mood=='wallet':
        for x,rot in [(309,16),(442,-14)]:
            ob=Image.new('RGBA',(246,182));dd=ImageDraw.Draw(ob)
            box(dd,(7,7,238,174),12,'#82f0a5',ink,11)
            box(dd,(25,24,220,157),8,None,'#268272',6)
            oval(dd,122,90,48,55,'#278971')
            txt(dd,121,80,'¥',72,white,900,'mm')
            paste(im,ob.rotate(rot,expand=True),x,593)
        box(d,(181,570,620,769),45,'#b94229',ink,16)
        box(d,(190,580,607,740),33,'#ff8045')
        box(d,(207,596,588,729),25,None,'#ffc76e',5)
        box(d,(452,620,624,708),33,lemon,ink,12)
        oval(d,504,664,17,17,ink)
    for x in [182,618]:
        oval(d,x,630,73,73,'#9fb4cc',ink,14)
        oval(d,x,616,59,52,white)
        for j in [-14,14]:box(d,(x+j-4,634,x+j+4,671),4,ink)
    if mood in ('happy','wallet','laugh'):
        star(d,660,143,57,lemon);star(d,725,214,27,white);star(d,86,196,33,mint)
    if mood=='shock':
        for x,y in [(610,50),(706,102),(761,198)]:d.line((552,190,x,y),lemon,21)
    if mood=='think':txt(d,642,83,'?',151,lemon,900,'mm',10)
    return im.rotate(angle,Image.Resampling.BICUBIC).resize((size,size),Image.Resampling.LANCZOS)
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
        paste(im,bot('wallet',1100 if H<2400 else 1170,-7),882,top+1025)
        sticker(im,394,top+650,'退吧。',148,10,white)
    else:
        y=H//2
        paste(im,bot('wallet',753,-7),1208,y+57)
        sticker(im,1260,y-285,'退吧。',98,-6,white)
        sticker(im,430,y-281,'实测 10 个 AI 子代理',47,4,mint)
        headline(460,y-71,'我要退订',182,white);headline(457,y+139,'ChatGPT',176,lemon)
    im.resize((w,h),Image.Resampling.LANCZOS).save(dest,quality=95,subsampling=0,optimize=True)
if __name__=='__main__':
    for loc in ['B站','小红书']:
        for ratio,w,h in ([('16x9',1920,1080),('4x3',1600,1200)] if loc=='B站' else [('3x4',1242,1656),('9x16',1080,1920),('4x3',1600,1200),('16x9',1920,1080)]):
            cover(loc+'/封面-'+ratio+'.jpg',w,h)



