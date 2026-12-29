from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image,ImageFilter
import cv2
sheet=Image.open(Path(__file__).resolve().parents[2]/'素材/AI娘素材库/contact-sheet.png').convert('RGB')
@lru_cache(160)
def sprite(row,col,size):
    x=192*col;y=230*row+22
    p=np.array(sheet.crop((x,y,x+192,y+208)))
    iy,ix=np.indices((208,192))
    bg=255-23*((iy//16+ix//16)%2)
    dist=np.max(np.abs(p.astype(int)-bg[...,None]),axis=2)
    valid=(ix>0)&(ix<191)&(iy>0)&(iy<207)&~((ix<20)&(iy<18))
    fg=((dist>=3)&valid).astype('uint8')
    n,lab,stats,_=cv2.connectedComponentsWithStats(fg,8)
    mask=(lab==1+stats[1:,4].argmax()).astype('uint8')
    # Keep interior white fabric opaque while leaving open spaces between curls.
    n,lab,stats,_=cv2.connectedComponentsWithStats(1-mask,8)
    mask[stats[lab,4]<120]=1
    sealed=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    contours,_=cv2.findContours(sealed,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(mask,contours,-1,1,cv2.FILLED)
    border=mask-cv2.erode(mask,np.ones((3,3),np.uint8))
    alpha=np.clip(np.where(border,dist/27,mask)*255,0,255).astype('uint8')
    ob=Image.fromarray(np.dstack((p,alpha)))
    ob=ob.resize((round(size*192/208),size),Image.Resampling.LANCZOS)
    return ob.filter(ImageFilter.UnsharpMask(1.5,72,4))
# Start, animation row, frame order, seconds per pose, number of repeats.
clips=[
(0,6,'0012345',.21,2),(2.25,4,'01234',.17,1),(3.35,8,'012345',.26,1),
(5.6,3,'012123',.2,1),(7.9,6,'012345',.29,1),(10.4,5,'01234567',.21,1),
(12.6,8,'345543',.22,1),(14.3,3,'01212123',.23,1),
(17.9,6,'012345',.25,1),(19.75,5,'0123334567',.24,1),(22.3,8,'012345',.26,1),
(24.35,9,'012343210',.15,1),(26.55,6,'012345',.3,1),(29,4,'01234',.19,1),
(31.1,7,'012345',.18,1),(32.6,3,'01212123',.21,1),(34.6,8,'012345',.24,1),
(35.95,7,'012345',.23,2),(39.45,6,'012345',.23,2),
(42.4,7,'012345',.22,2),(45.55,3,'012123',.22,1),(47.7,6,'012345',.2,1),
(49.05,5,'0123334567',.25,1),(51.85,3,'01212123',.24,1),
(53.9,8,'012345',.32,1),(56.7,4,'01234',.18,1),(57.72,0,'101',.23,1),
(58.55,3,'01212123',.24,1),(60.5,0,'11',.3,1)]
def pose(t,size):
    start,row,seq,pace,reps=max(z for z in clips if z[0]<=t)
    i=int((t-start)/pace)
    if i>=len(seq)*reps:
        row=0;seq='000234522001';i=int(t*5)
    return sprite(row,int(seq[i%len(seq)]),size)


