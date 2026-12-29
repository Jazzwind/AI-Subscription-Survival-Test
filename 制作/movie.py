from art import *
from timeline import *
import sys,subprocess,wave
from math import sin,cos,pi
FPS=30
def clamp(x):return max(0,min(x,1))
def ease(x):return 1-(1-clamp(x))**3
def timing(t,k,s):
    if k=='U' and t not in (0,12.1):return min(1.48,len(s)*.071)
    if k in ['A','!']:return min(1.03,len(s)*.045)
    return 0
@lru_cache(120)
def style(v,k,s):
    n=(51 if v else 47) if k=='U' else (56 if v else 52)
    if k=='!': n=95 if len(s)<10 else 62
    if k.isdigit():n=46
    if k=='+':n=53;s=s.split('|')[0]
    weight=900 if k=='!' else 650
    avail=(970 if v else 1100) - (224 if k.isdigit() else 260 if k=='+' else 175)
    while max(font(n,weight).getlength(l) for l in s.splitlines())>avail:n-=1
    width=max(font(n,weight).getlength(l) for l in s.splitlines())
    return n,weight,width,round(n*1.36)
@lru_cache(24)
def screen(v,i):
    W,H=(1080,1920) if v else (1920,1080)
    im=back(W,H).copy();d=ImageDraw.Draw(im)
    t,label,title,punch,lines=scenes[i]
    x,y,w,h=(55,570,970,1030) if v else (754,103,1100,856)
    box(d,(x-1,y+13,x+w+1,y+h+13),52,'#060d21')
    box(d,(x,y,x+w,y+h),52,panel,'#384e74',3)
    oval(d,x+58,y+59,11,11,mint)
    txt(d,x+87,y+55,'ChatGPT' if i==0 else 'Codex',39,white,800)
    txt(d,x+w-45,y+54,label,34,dim,600,'rm')
    d.line((x+40,y+114,x+w-40,y+114),'#29395b',3)
    yy=y+h-79
    for j in range(3):oval(d,x+56+21*j,yy+9,5,5,dim)
    txt(d,x+w-46,yy+6,'BV1rt25zVEmT' if i==0 else ('独立提问  /  共 10 次' if i in [5,6,7] else '真实对话重排'),29,dim,600,'rm')
    bx,by=(280,341) if v else (380,609)
    for j,(a,b,r) in enumerate([(-.45,-.24,18),(.44,-.32,27),(.45,.1,13),(-.43,.24,29)]):
        size=416 if v else 566
        star(d,bx+size*a,by+size*b,r,[white,lemon,mint,lemon][j])
    cx=734 if v else 380;cy=245 if v else 147
    txt(d,cx,cy,title,75 if v else 72,white,850,'mm')
    ns=89 if v else 94
    while font(ns,900).getlength(punch)>(525 if v else 640):ns-=1
    txt(d,cx,cy+107,punch,ns,lemon,900,'mm')
    if not v:
        oval(d,bx,883,207,17,'#0a1536')
    return im,x,y,w,h,bx,by
@lru_cache(180)
def card(v,k,s,count):
    n,weight,width,step=style(v,k,s)
    w=970 if v else 1100
    a=k.isdigit();usr=k=='U'
    height=(149 if v else 120) if k=='+' else ((147 if v else 117) if a else step*(s.count('\n')+1)+52)
    im=Image.new('RGBA',(w,height));d=ImageDraw.Draw(im)
    col=white
    if k=='+':
        name,num=s.split('|')
        box(d,(38,4,w-38,height-8),27,'#1c2a49')
        txt(d,73,height/2-9,name,n,white,700)
        txt(d,w-82,height/2-12,num,81,lemon if num=='0' else mint,900,'rm')
    else:
        if a:
            col=lemon if k=='02' else white
            if k=='02':box(d,(26,1,w-26,height-2),24,'#3c3540')
            box(d,(44,height/2-33,128,height/2+33),17,lemon if k=='02' else '#24395c')
            txt(d,86,height/2-5,k,37,ink if k=='02' else mint,900,'mm')
            x=155
        elif usr:
            x=w-width-78
            box(d,(x-34,4,w-42,height-5),36,'#255bd6')
        else:
            x=94
            box(d,(47,23,59,height-25),6,lemon if k=='!' else mint)
            if k=='!':col=lemon
        segments=s[:count].split('\n')
        for j,l in enumerate(segments):
            y=height/2+step*(j-s.count('\n')/2)-n*.095
            txt(d,x,y,l,n,col,weight)
            if j+1==len(segments) and count<len(s):
                xx=x+font(n,weight).getlength(l)+4
                box(d,(xx,y-n*.41,xx+4,y+n*.55),2,white)
    return im
def render(t,v):
    i=max(j for j,s in enumerate(scenes) if t>=s[0])
    start,label,title,punch,lines=scenes[i]
    base,x,y,w,h,bx,by=screen(v,i)
    im=base.copy();d=ImageDraw.Draw(im)
    last,m=max(z for z in moods if z[0]<=t);age=t-last
    size=414 if v else 554
    angle=round(2.6*sin(t*2.85)+7*sin(13*age)*math.exp(-4*age))
    bob=sin(t*3.4)*9-24*sin(age*12)*math.exp(-age*3)
    ob=bot(m,size,angle,(t+.1)%3.3<.127)
    paste(im,ob,bx,by+bob)
    hh=[card(v,k,s,len(s)).height for _,k,s in lines]
    gap=(24 if v else 15) if i not in [5,6,7] else 5
    yy=y+135+(h-226-sum(hh)-gap*(len(lines)-1))*.43
    for j,(time,k,s) in enumerate(lines):
        dt=t-time;dur=timing(time,k,s)
        if dt<0:
            if dt>-.52 and k in ('A','!'):
                for q in range(3):oval(d,x+70+q*31,yy+49+8*sin(13*t+q*1.6),8,8,mint)
            break
        count=min(len(s),int(len(s)*dt/dur)+1) if dur else len(s)
        o=card(v,k,s,count)
        off=1-ease(dt/.28)
        im.paste(o,(round(x+off*(36 if k=='U' else -23)),round(yy+off*27)),o)
        yy+=hh[j]+gap
    barwidth=910 if v else 1760
    left=(im.width-barwidth)//2;bottom=1664 if v else 1012
    for j,scene in enumerate(scenes):
        a=scene[0];b=scenes[j+1][0] if j<len(scenes)-1 else duration
        l=left+barwidth*a/duration;r=left+barwidth*b/duration-10
        box(d,(l,bottom,r,bottom+9),4,'#34456a')
        if t>a:box(d,(l,bottom,l+(r-l)*clamp((t-a)/(b-a)),bottom+9),4,mint)
    return im
def mix():
    # Short non-musical UI clicks, notifications and soft transient sounds
    rate=48000
    buf=np.zeros(rate*duration);rng=np.random.default_rng(42)
    def click(t,kind):
        idx=int(rate*t)
        u=np.arange(int(rate*.28))/rate
        if kind=='key':
            z=(rng.normal(size=u.size)*.35+np.sin(2*pi*rng.uniform(680,980)*u))*.053*np.exp(-u*205)
        elif kind=='pop':
            z=.18*np.sin(2*pi*(405*u+1550*u*u))*np.exp(-u*27)
        elif kind=='hit':
            z=(np.sin(2*pi*(95*u+3.6*(1-np.exp(-70*u))))+.21*rng.normal(size=u.size)*np.exp(-u*72))*.31*np.exp(-u*19)
        else:
            z=.115*np.sin(2*pi*(1100*u-1800*u*u))*np.exp(-u*32)
        buf[idx:idx+len(u)]+=z* np.minimum(u*850,1)
    for st,_,_,_,lines in scenes:
        for t,k,s in lines:
            if k=='U':
                for u in np.arange(t,t+timing(t,k,s),.096):click(u,'key')
                click(t+timing(t,k,s),'pop')
            elif k in ['!','+']:click(t,'hit')
            else:click(t,'ping')
    with wave.open('素材/交互音效.wav','wb') as f:
        f.setparams((1,2,rate,0,'NONE','NONE'));f.writeframes((buf*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','素材/score.wav','-i','素材/交互音效.wav','-filter_complex','[0:a]volume=4dB,afade=t=out:st=59:d=1.9[a];[a][1:a]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.9:level=false','-ar','48000','素材/混音.wav'],check=True)
def movie(v):
    out='小红书/退订求生欲测试-竖版.mp4' if v else 'B站/退订求生欲测试-横版.mp4'
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920' if v else '1920x1080','-r',str(FPS),'-i','-','-i','素材/混音.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-threads','6','-c:a','aac','-b:a','224k','-movflags','+faststart',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for f in range(FPS*duration):
        p.stdin.write(render(f/FPS,v).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError(out)
def tests(v):
    w,h=(324,576) if v else (576,324)
    board=Image.new('RGB',(w*3,h*3))
    for j,t in enumerate([4.9,11.65,17.25,23.6,30.4,39,47.3,53.3,60]):
        im=render(t,v)
        board.paste(im.resize((w,h),Image.Resampling.LANCZOS),(w*(j%3),h*(j//3)))
    board.save('核验/'+('竖' if v else '横')+'版分镜.jpg',quality=94)
if __name__=='__main__':
    args=sys.argv[1:] or ['mix','test','wide','tall']
    if 'mix' in args:mix()
    if 'test' in args:tests(False);tests(True)
    if 'wide' in args:movie(False)
    if 'tall' in args:movie(True)


