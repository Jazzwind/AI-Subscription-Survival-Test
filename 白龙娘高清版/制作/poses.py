from functools import lru_cache
from pathlib import Path
from PIL import Image
from math import sin,pi,exp
folder=Path(__file__).resolve().parents[1]/'素材'
sheets=[Image.open(folder/p).convert('RGBA') for p in ['表情A.png','表情B.png','挥手零钱包.png']]
@lru_cache(30)
def sprite(index,size):
    if index==8:ob=sheets[2]
    else:
        sheet=sheets[index//4]
        side=sheet.width//2
        x=(index%2)*side;y=(index//2%2)*side
        ob=sheet.crop((x,y,x+side,y+side))
    assert size<=ob.height
    return ob.resize((size,size),Image.Resampling.LANCZOS)
# 0 微笑 1 挥手 2 哭 3 笑 4 思考 5 惊讶 6 账单 7 摊手 8 零钱包
beats=[(0,4),(2.25,5),(3.7,3),(5.6,0),(6.4,6),(7.9,4),(10.4,5),(12.6,3),
(14.3,1),(15.1,8),(17.9,4),(19.75,2),(21.9,8),(24.35,5),(25.55,4),
(27.9,0),(29,1),(31.1,6),(32.6,1),(34.6,8),(35.9,6),(37.9,4),(39.45,4),
(41.1,0),(42.4,1),(43.7,6),(45.55,8),(47.7,5),(49.05,2),(50.45,6),
(51.85,1),(53.9,4),(55.2,3),(56.7,7),(58.55,0),(59.6,3)]
def reaction(t,size):
    start,i=max(z for z in beats if z[0]<=t)
    age=t-start
    # Quick reaction followed by a short settling movement.
    lift=0
    if i in (1,3,5):
        p=age/(.32 if i==3 else .46)
        if p<1:lift=4*p*(1-p)*.049
        elif i==3 and p<2:lift=4*(p-1)*(2-p)*.025
    if i==2:lift=.006*sin(age*35)
    if i==7:lift=-.014*sin(min(age/.5,1)*pi)
    return sprite(i,size),round(size*lift)

