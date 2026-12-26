"""Standpunten van twee foto's en maten van de Draakgevel samen uitrekenen. Gevelassen: u langs de gevel (0 = grens met Sint-Joris, 8.29 = Sint-Annastraat), y naar binnen, z omhoog; meter."""
import numpy as np,json,os
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
H=os.path.dirname(os.path.abspath(__file__)); LW=8.29
# (foto, xpix, ypix, u-index, z-index, y): foto 0 = Parsifal2000, 1 = RCE 20324569
o={'a1':(0,1300,400),'a2':(0,1250,1350),'a3':(0,1150,2150),'b1':(1,700,80),'b2':(1,700,1100)}; P=[]
def r(s,z,q):
    for (x0,y0,x1,y1),k in q:
        f,a,b=o[s]; P.append((f,a+x0,b+y0,2*k,z,-.10)); P.append((f,a+x1,b+y1,2*k+1,z,-.10))
r('a1',0,[((113,755,367,802),0),((457,825,691,872),1),((780,890,997,933),2),((1080,950,1284,992),3)])
r('b1',0,[((95,968,277,930),0),((348,913,547,870),1),((625,853,842,806),2),((928,788,1167,733),3)])
r('a2',1,[((150,519,427,552),0),((523,567,779,598),1),((871,610,1107,640),2),((1190,653,1411,680),3)])
r('b2',1,[((95,502,279,478),0),((347,470,549,443),1),((628,433,847,404),2),((932,390,1173,359),3)])
r('a3',2,[((631,385,888,402),1),((997,407,1229,421),2),((1334,427,1543,439),3)])
r('b2',2,[((366,922,555,910),1),((639,905,852,892),2),((938,888,1177,875),3)])
# hoeken van de gevel: u=LW bij grond (plint rechtsonder), randen
G=[(0,1150+1720,2150+1258,LW,'g'),]
E=[(0,1250+88,1350+110,0),(0,1250+75,1350+720,0),(0,1300+62,400+900,0),(1,700+50,1100+230,0),(1,700+47,1100+620,0),(1,700+58,80+1060,0),
   (0,1300+1366,400+1150,LW),(0,1250+1497,1350+870,LW),(1,700+1252,80+900,LW),(1,700+1243,1100+600,LW)]
SZ=[(3000,4000),(2322,2870)]
def proj(c,X):
    f,rv,t,pp=c[0]*3000,c[1:4],c[4:7],c[7:9]; q=Ro.from_rotvec(rv).apply(X)+t; return np.c_[q[:,0]/q[:,2]*f+pp[0]*1000,q[:,1]/q[:,2]*f+pp[1]*1000]
def cams(p): return [np.r_[p[0:7],1.5,2.0],np.r_[p[7:14],p[14],p[15]]]
def res(p):
    C=cams(p); U=p[16:24]; Z=p[24:27]; e=[]
    for i in(0,1):
        q=[a for a in P if a[0]==i]; X=np.array([(U[a[3]],a[5],Z[a[4]]) for a in q]); e+=list((proj(C[i],X)-np.array([a[1:3] for a in q])).ravel())
        for a in E:
            if a[0]!=i: continue
            z=np.array([0.,8.,14.]); L=proj(C[i],np.c_[np.full(3,a[3]),np.zeros(3),z]); d=L[2]-L[0]; n=np.array([-d[1],d[0]])/np.hypot(*d); e.append(((np.array(a[1:3])-L[0])@n)*1.)
    e+=list((proj(C[0],np.array([[LW,-.1,0.]]))-np.array([[G[0][1],G[0][2]]])).ravel())
    e+=[(p[14]-1.161)*40,(p[15]-1.435)*4]
    return np.array(e)
def start(cx,cy,cz,yaw,pitch,roll,f):
    # camera kijkt langs +y; cv-assen: x rechts, y omlaag, z vooruit
    R0=np.array([[1,0,0],[0,0,-1],[0,1,0.]]); R=Ro.from_euler('zxy',[roll,pitch,yaw],degrees=True).as_matrix()@R0; return np.r_[f,Ro.from_matrix(R).as_rotvec(),-R@np.array([cx,cy,cz])]
U0=[.5,1.9,2.6,3.9,4.7,6.,6.7,7.9]; best=None
for y1 in(-12,-17):
    for p1 in(20,-20):
        for w in(25,-25):
            for rl in(10,-10):
                p=np.r_[start(-1,y1,1.6,w*.5,p1,rl,1.),start(9,-14,1.6,-w,p1*.6,0,.9),1.161,1.435,U0,12.,9.,5.]
                s=least_squares(res,p,loss='soft_l1',f_scale=6,max_nfev=300)
                if best is None or s.cost<best.cost: best=s; print(y1,p1,w,rl,round(s.cost,1),flush=True)
p=best.x; e=res(p); print('rms px',np.sqrt((e**2).mean()),'max',abs(e).max()); print('U',p[16:24].round(3)); print('Z rail',p[24:27].round(3))
for c in cams(p): R=Ro.from_rotvec(c[1:4]).as_matrix(); print('f',c[0]*3000,'pos',(-R.T@c[4:7]).round(2),'pp',c[7:9])
json.dump([list(c) for c in cams(p)],open(H+'/camera.json','w'))
