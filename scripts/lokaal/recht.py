"""Foto recht van voren zetten op een gevelvlak, met raster van 0,5 m. recht.py foto(0/1) D|J diepte z0 z1 uit.jpg [px per m]"""
import sys,json,glob,os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
from scipy.spatial.transform import Rotation as Ro
H=os.path.dirname(os.path.abspath(__file__)); i,vl,y,z0,z1,uit=int(sys.argv[1]),sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; k=float(sys.argv[7]) if len(sys.argv)>7 else 130
c=np.array(json.load(open(H+'/camera.json'))[i]); F=(glob.glob(H+'/../../referentie/*Sint_Joris*')+glob.glob(H+'/../../referentie/*20324569*'))[i]; im=np.array(Image.open(F).convert('RGB'))
B=5.11; an=np.arctan2(-.303,4.884); b0,b1=(-.4,8.8) if vl=='D' else (-5.6,.5)
u=np.arange(b0,b1,1/k); z=np.arange(z1,z0,-1/k); U,Z=np.meshgrid(u,z)
if vl=='D': X=np.stack([U,np.full(U.shape,y),Z],-1)
else: X=np.stack([U*np.cos(an)-y*np.sin(-an)*0+0*U,U*np.sin(-an)*-1*-1*0+(-U)*np.sin(an)*1+y,Z],-1)
q=Ro.from_rotvec(c[1:4]).apply(X.reshape(-1,3))+c[4:7]; px=q[:,0]/q[:,2]*c[0]*3000+c[7]*1000; py=q[:,1]/q[:,2]*c[0]*3000+c[8]*1000
o=np.stack([ndimage.map_coordinates(im[...,j],[py,px],order=1).reshape(U.shape) for j in range(3)],-1); I=Image.fromarray(o.astype('uint8')); D=ImageDraw.Draw(I)
for a in np.arange(np.ceil(b0*2)/2,b1,.5): D.line([((a-b0)*k,0),((a-b0)*k,I.height)],fill=(255,0,0) if a%1==0 else (255,150,150),width=1); D.text(((a-b0)*k+2,2),'%.1f'%a,fill=(255,0,0))
for a in np.arange(np.ceil(z0*2)/2,z1,.5): D.line([(0,(z1-a)*k),(I.width,(z1-a)*k)],fill=(0,0,255) if a%1==0 else (120,150,255),width=1); D.text((2,(z1-a)*k+1),'%.1f'%a,fill=(0,0,255))
I.save(uit,quality=90)
