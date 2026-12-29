from script import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math,random,subprocess,sys,wave,bisect,re
import numpy as np
W,H=1080,1920
fps=30
@lru_cache(None)
def f(n=47,b=False):
    return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),n)
white='#f1f1f1';dim='#b9b9bc';gray='#2c2c2c';blue='#079fe3';key='#35383e'
def tx(d,x,y,s,n=47,c=white,a='lm',b=False):
    d.text((round(x),round(y)),s,fill=c,font=f(n,b),anchor=a)
def rr(d,r,k,c,e=None,t=3):d.rounded_rectangle(tuple(round(x) for x in r),k,c,e,t)
def dot(d,x,y,r,c=white,o=None,t=4):d.ellipse((x-r,y-r,x+r,y+r),c,o,t)
def ln(d,pts,c=white,w=5):d.line(pts,c,w,joint='curve')
def plus(d,x,y,s=24):
    ln(d,[x-s,y,x+s,y]);ln(d,[x,y-s,x,y+s])
def chevron(d,x,y):ln(d,[x-15,y-6,x,y+9,x+15,y-6],dim,4)
def micro(d,x,y):
    rr(d,[x-10,y-27,x+10,y+6],10,None,white,4);d.arc((x-21,y-20,x+21,y+18),0,180,white,4);ln(d,[x,y+18,x,y+28],white,4)
def waveicon(d,x,y,c):
    for i,h in enumerate([7,17,27,15,10]):
        a=x+(i-2)*11;rr(d,(a-3,y-h,a+3,y+h),3,c)
def actions(d,y):
    c='#aeafb1'
    rr(d,(65,y-12,96,y+22),6,None,c,4);ln(d,[57,y+13,54,y+12,54,y-23,84,y-23,84,y-19],c,4)
    for a,k in [(168,1),(263,-1)]:
        ln(d,[(a+x,y+k*b) for x,b in [(-22,-4),(-11,-4),(-1,-23),(5,-22),(5,-6),(22,-6),(16,19),(-22,19),(-22,-4)]],c,4)
        ln(d,(a-12,y-4*k,a-12,y+19*k),c,3)
    ln(d,[330,y-8,338,y-8,353,y-21,353,y+21,338,y+8,330,y+8,330,y-8],c,4)
    for r in [12,22]:d.arc((353-r,y-r,353+r,y+r),300,60,c,4)
    ln(d,(459,y-14,429,y,459,y+16),c,4)
    for x,yy in [(459,y-14),(429,y),(459,y+16)]:dot(d,x,yy,6,'black',c,3)
    for j in [-12,0,12]:dot(d,540,y+j,3,c)
@lru_cache(4096)
def length(s,n=47,b=False):
    return sum(f(n,b).getlength(p) if p not in ['😂','😭'] else n+7 for p in re.split('([😂😭])',s) if p)
def write(d,x,y,s,n=47,b=False,c=white):
    for p in re.split('([😂😭])',s):
        if p in ('😂','😭'):
            d.text((x,y-4),p,font=ImageFont.truetype('seguiemj.ttf',n),embedded_color=True,anchor='lm')
        elif p:tx(d,x,y,p,n,c,b=b)
        x+=length(p,n,b)
def wrap(s,width,n=47,b=False):
    out=[]
    for par in s.split('\n'):
        row=''
        for z in re.findall('[A-Za-z0-9_%]+|.',par):
            if length(row+z,n,b)>width and row and z not in '。？！，、：；…）':
                out.append(row);row=''
            if row or z!=' ':row+=z
        out.append(row)
    return out
def smooth(x):
    x=max(0,min(1,x));return x*x*(3-2*x)
def keyboard():
    im=Image.new('RGB',(1080,737),'#191c21');d=ImageDraw.Draw(im);keys={}
    for j,row in enumerate(['QWERTYUIOP','ASDFGHJKL','ZXCVBNM']):
        for i,z in enumerate(row):
            x=540+106*(i-(len(row)-1)/2);y=180+146*j
            keys[z.lower()]=(x,y)
            rr(d,(x-46,y-65,x+46,y+63),19,key)
            tx(d,x,y,z,48,white,'mm')
    for x in [73,1007]:rr(d,(x-62,407,x+62,535),22,'#252931')
    ln(d,[48,472,73,444,98,472,85,472,85,492,61,492,61,472,48,472],white,4)
    ln(d,[977,471,994,452,1032,452,1032,490,994,490,977,471],white,4)
    ln(d,[1002,463,1018,479],white,3);ln(d,[1002,479,1018,463],white,3)
    for x,w,s in [(96,174,'?123'),(244,105,'，'),(524,428,'中 / 英'),(806,110,'。'),(970,181,'')]:
        rr(d,(x-w/2,555,x+w/2,682),35,'#a5c9fc' if x==970 else key if x==524 else '#252931')
        tx(d,x,617,s,34 if x==524 else 39,white,'mm')
    ln(d,[991,599,991,624,948,624,961,611,948,624,961,637],'#122952')
    return im,keys
kb,keys=keyboard()
def candidates(d,y,py,term,pressed):
    if py or term:
        x=36
        for n,s in enumerate([term]+{'最近':['最','嘴','追'],'没钱':['没','美','每'],'退订':['退','推','腿'],'说的':['说','谁','说得'],'就是':['就','九','久'],'我':['窝','握','喔'],'一下':['以下','一','已'],'他们':['她们','它们','他'],'你都':['你','您','尼'],'你啊':['你','你好','你呀']}.get(term,dict(a=['啊','爱','安'],b=['不','把','吧'],c=['从','才','出'],d=['的','都','对'],e=['嗯','额','二'],f=['发','分','非'],g=['个','给','过'],h=['好','还','和'],j=['就','几','家'],k=['看','可','开'],l=['了','来','啦'],m=['吗','没','么'],n=['你','那','能'],p=['跑','拍','怕'],q=['去','请','钱'],r=['人','让','认'],s=['是','说','上'],t=['他','她','太'],w=['我','为','问'],x=['想','下','先'],y=['一','有','也'],z=['在','这','最']).get(py[:1],[]))):
            if n and s==term:continue
            if not s or x+length(s,42)>948:break
            if n==0 and pressed:rr(d,(x-12,y+12,x+length(s,42)+12,y+89),14,'#405777')
            tx(d,x,y+50,s,42,'#aecfff' if not n else white);x+=length(s,42)+76
        chevron(d,1008,y+51)
    else:
        for a in range(2):
            for b in range(2):rr(d,(40+a*24,y+27+b*24,57+a*24,y+44+b*24),4,None,dim,3)
        dot(d,233,y+47,24,None,dim,3)
        for x in [225,241]:dot(d,x,y+41,2,dim)
        d.arc((219,y+36,247,y+60),24,156,dim,3)
        tx(d,407,y+47,'GIF',32,dim,'mm',True)
        rr(d,(553,y+26,589,y+70),6,None,dim,3);rr(d,(561,y+21,580,y+31),4,dim)
        tx(d,763,y+47,'译',39,dim,'mm');micro(d,1003,y+50)
def topbar():
    im=Image.new('RGB',(W,150));d=ImageDraw.Draw(im)
    dot(d,98,80,61,gray);ln(d,(72,69,123,69));ln(d,(72,91,108,91))
    rr(d,(802,19,1030,141),61,gray)
    ln(d,(863,88,863,102,900,102,900,86),white,4)
    ln(d,(855,86,894,47,908,61,869,100,855,100,855,86),white,4)
    for y in [66,80,94]:dot(d,969,y,4)
    return im
head=topbar()
canvas=Image.new('RGB',(W,38000));cd=ImageDraw.Draw(canvas)
rng=random.Random(3);cues=[];events=[];turninfo=[];marks=[]
clock=.62;yy=0
for i,(_,answer) in enumerate(turns):
    t0=clock;clock+=.38;pre=''
    for term,py in words(i):
        dt=[.083,.102,.092,.05,.064,.104][i]
        if py:
            for j,k in enumerate(py):
                events.append((clock,pre,py[:j+1],term,k,False));cues.append((clock,0));clock+=rng.uniform(.79,1.25)*dt
            clock+=.065
            pre+=term;events.append((clock,pre,'',term,'',True))
            cues.append((clock,1));clock+=dt*1.36
        else:
            for k in term:
                pre+=k;events.append((clock,pre,'','',k.lower(),False));cues.append((clock,0));clock+=dt*1.4
            clock+=.09
    clock+=.35;send=clock;cues.append((send,2));clock+=.88
    start=yy
    rows=wrap(pre,659)
    bw=min(810,max(length(s) for s in rows)+102)
    rr(cd,(1026-bw,yy,1026,yy+len(rows)*73+74),70,'#002531')
    for j,row in enumerate(rows):write(cd,1026-bw+49,yy+71+j*73,row)
    yy+=len(rows)*73+74;endq=yy;yy+=87
    response=clock;reveal=[];cues.append((clock,3))
    for p in answer.split('\n'):
        if not p:yy+=42;clock+=.19;continue
        bold=p.startswith(('退吧','别走','坏了，','这届同事','我竟然','哈哈哈哈，','10 个子','实验统计','为什么和','还有几个')) or bool(re.fullmatch(r'\d\d 号',p))
        if i==4 and p.startswith('哈哈哈哈'):
            marks.append((clock,yy));clock+=2.3;cues.append((clock,3))
        if p.startswith(('退吧','别走','我竟然','这届同事','02 号','坏了，','实验统计','10 个子')):clock+=.53
        for row in wrap(p,938,47,bold):
            write(cd,54,yy+32,row,47,bold)
            speed=[.071,.073,.074,.071,.079,.076][i]
            dur=max(.14,sum(.57 if z.isascii() else 1 for z in row)*speed)
            if p.endswith('型') or bold:dur*=1.18
            reveal.append((clock,yy,dur,row,bold));clock+=dur;yy+=75
            if row.endswith(('！','。','😂','😭','？')):clock+=.22
        if p.startswith(('退吧','坏了','我竟然','别走','这届同事','我想挽留','哈哈哈哈')):clock+=.58
    yy+=18;actions(cd,yy+35);yy+=122
    finish=clock;clock+=[2.35,2.55,3.1,3,2.85,4.05][i]
    turninfo.append((t0,send,response,finish,start,endq,yy,reveal))
assert yy<38000
times=[z[0] for z in events]
D=math.ceil(clock)
print('length',D,'height',yy,'segments',[(round(t,1),round(s,1),round(r,1),round(e,1)) for t,s,r,e,*_ in turninfo],flush=True)
@lru_cache(560)
def draft(pre,py):
    rows=wrap(pre+py,843,43)
    return rows[-4:],len(rows)
def ui(im,t,keyboard_height,inp,waiting,hit):
    d=ImageDraw.Draw(im);pre,py,term,k,select=inp
    lines,count=draft(pre,py)
    editing=bool(keyboard_height or pre)
    bottom=H-58-keyboard_height
    if keyboard_height:
        im.paste(kb,(0,bottom));candidates(d,bottom,py,term,select)
        if k in keys:
            x,y=keys[k];y+=bottom
            rr(d,(x-46,y-65,x+46,y+63),19,'#707884')
            tx(d,x,y,k.upper(),48,white,'mm')
    if editing:
        by=bottom-27;ay=by-(245+64*(len(lines)-1) if pre or py else 143)
        rr(d,(30,ay,1050,by),70,gray)
        if pre or py:
            for j,row in enumerate(lines):write(d,87,ay+71+j*64,row,43)
            x=87+length(lines[-1],43);y=ay+71+(len(lines)-1)*64
            if py:ln(d,(max(87,x-length(py,43)),y+28,x,y+28),dim,2)
            if t%1<.75 or py:ln(d,(x+4,y-26,x+4,y+27),blue,4)
            plus(d,103,by-68)
            tx(d,218,by-69,'ChatGPT',37);chevron(d,415,by-66)
            micro(d,841,by-70)
            dot(d,977,by-70,47 if hit else 53,'#037ab3' if hit else blue)
            ln(d,(977,by-45,977,by-94));ln(d,(955,by-72,977,by-95,999,by-72))
        else:
            plus(d,115,by-69);tx(d,218,by-72,'询问 ChatGPT',45,dim);micro(d,949,by-69)
    else:
        ay=H-308;by=ay+144
        rr(d,(52,ay,1028,by),72,gray);plus(d,138,ay+72)
        tx(d,456,ay+68,'询问 ChatGPT',45,dim,'mm');micro(d,820,ay+72)
        dot(d,948,ay+72,52,blue if waiting else white)
        if waiting:rr(d,(929,ay+53,967,ay+91),6,white)
        else:waveicon(d,948,ay+72,'black')
        rr(d,(188,H-146,892,H-48),49,'#1e1e1e')
        rr(d,(191,H-143,427,H-51),46,'#303030')
        d.polygon([(282,H-105),(310,H-128),(338,H-105),(338,H-75),(282,H-75)],white)
        rr(d,(305,H-89,315,H-74),3,'#303030')
        d.arc((516,H-114,564,H-68),185,355,white,4);ln(d,(514,H-99,514,H-82,563,H-82,563,H-99),white,4)
        for j in range(2):
            for b in range(2):rr(d,(746+29*j,H-122+b*29,766+29*j,H-102+b*29),6,None,white,4)
    rr(d,(329,H-23,751,H-12),6,'#d9d9d9')
    return ay
def target(reveal,t):
    a=bisect.bisect_right(reveal,(t,1e10))-1
    if a<0:return None
    t0,y,dur,s,b=reveal[a]
    n=min(len(s),int(max(0,t-t0)/dur*len(s))+1)
    return y,round(54+length(s[:n],47,b)+3),n==len(s)
def frame(t):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    idx=max([i for i,x in enumerate(turninfo) if t>=x[0]] or [0])
    t0,send,response,finish,start,endq,end,reveal=turninfo[idx]
    opened=smooth((t-t0)/.36)*(1-smooth((t-send)/.33))
    since=t-send
    ev=bisect.bisect_right(times,t)-1
    inp=('','','','',False)
    if ev>=0 and times[ev]>=t0 and t<send:
        tt,pre,py,term,k,sel=events[ev]
        inp=(pre,py,term if t-tt<.14 or py else '',k if t-tt<.085 else '',sel and t-tt<.12)
    ay=ui(im,t,round(737*opened),inp,0<=since and t<finish,-.115<since<0)
    top=171;lo=ay-26;free=lo-top
    if t<send and not idx:
        y=round(741-285*opened)
        tx(d,540,y,'你好',54,white,'mm',True);tx(d,540,y+86,'今天想聊些什么？',54,dim,'mm')
    else:
        if since<0:
            endvis=start
            old=turninfo[idx-1]
            off=max(0,max(old[4],start-(H-308-26-top)))
            off=off*(1-opened)+max(off,start-660)*opened
            crop=None
        else:
            r=target(reveal,t)
            endvis=end if t>=finish else r[0]+75 if r else endq
            crop=r if t<finish and r and not r[2] else None
            anchor=start
            # align the latest question to the top as a new answer begins
            anchor=start
            progress=smooth(since/.46)
            off=(start-free+endq-start)*(1-progress)+anchor*progress
            if t>response:
                a=bisect.bisect_right(reveal,(t,1e10))-1
                if a>=0:
                    now,y,du,_,_=reveal[a]
                    prev=reveal[a-1][1] if a else y
                    offset=prev+(y-prev)*smooth((t-now)/min(.32,du))
                    off=max(anchor,offset+130-free)
            if t>=finish:
                off+=(max(off,end-free)-off)*smooth((t-finish)/.32)
        off=round(off);src=max(off,0);ey=min(endvis,off+free)
        if ey>src:
            im.paste(canvas.crop((0,src,1080,ey)),(0,top+src-off))
        if crop:
            y,x,_=crop;dy=top+y-off
            if dy<lo:d.rectangle((x,dy,W,min(lo,dy+74)),fill='black')
        if 0<=since and t<response:
            y=top+endq-off+110
            if y<lo-32:dot(d,82,y,round(15+5*math.sin(10*t)))
        for mt,my in marks:
            if mt<t<mt+2.3:
                y=top+my-off+24
                if y<lo-40:tx(d,54,y,'处理中'+'.'*int((t-mt)*4%4),43,dim)
    im.paste(head,(0,0))
    return im
def audio():
    rate=48000
    buf=np.zeros(D*rate,dtype='float32')
    rng=np.random.default_rng(2)
    for t,k in cues:
        x=np.arange(9600)/rate
        if k==0 or k==1:
            v=(np.sin(2*np.pi*rng.uniform(485,880)*x)*.5+rng.normal(size=len(x))*.35)*np.exp(-x*195)*.089
        elif k==2:v=np.sin(2*np.pi*(390*x+1540*x*x))*np.exp(-25*x)*.155
        else:v=np.sin(2*np.pi*(790*x-910*x*x))*np.exp(-21*x)*.082
        a=int(t*rate);buf[a:a+len(x)]+=v*np.minimum(1,x*1060)
    with wave.open('素材/键盘音效.wav','wb') as z:
        z.setparams((1,2,rate,0,'NONE','NONE'));z.writeframes((buf*32767).astype('<i2').tobytes())
    with wave.open('素材/score.wav','rb') as z:
        assert z.getframerate()==rate
        song=np.frombuffer(z.readframes(z.getnframes()),dtype='<i2').astype('float32').reshape(-1,2)/32768
    # Repeat whole phrases, keep the cadence at the end
    body=np.zeros((D*rate,2),dtype='float32')
    a=0
    while D*rate-a>len(song):
        n=min(48*rate,D*rate-a-59*rate)
        piece=song[:n].copy()
        piece[:4800]*=np.linspace(0,1,4800)[:,None];piece[-9600:]*=np.linspace(1,0,9600)[:,None]
        body[a:a+n]+=piece;a+=n
    piece=song[:D*rate-a].copy();piece[:4800]*=np.linspace(0,1,4800)[:,None];piece[-48000:]*=np.linspace(1,0,48000)[:,None]
    body[a:]+=piece
    body=body*1.19+buf[:,None]
    with wave.open('素材/混音.wav','wb') as z:
        z.setparams((2,2,rate,0,'NONE','NONE'));z.writeframes((np.clip(body,-.93,.93)*32767).astype('<i2').tobytes())
def render():
    out='手机聊天版.mp4'
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','素材/混音.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-threads','6','-c:a','aac','-b:a','192k','-movflags','+faststart',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for j in range(D*fps):
        p.stdin.write(frame(j/fps).tobytes())
    p.stdin.close();assert not p.wait()
def check():
    board=Image.new('RGB',(1440,1920))
    for i,t in enumerate([3.1,turninfo[0][3]+1,turninfo[1][1]-.3,turninfo[1][3]+.1,turninfo[2][2]+2,turninfo[3][1]-1,turninfo[3][3]+1,turninfo[4][1]-.4,turninfo[4][2]+10,turninfo[4][2]+30,turninfo[4][3]+1,D-1]):
        board.paste(frame(t).resize((360,640),Image.Resampling.LANCZOS),((i%4)*360,(i//4)*640))
    board.save('核验/预览.jpg',quality=95)
if __name__=='__main__':
    check()
    if 'make' in sys.argv:audio();render()



