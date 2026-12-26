"""Vervangt na buurt.py het blokje van het oude stadhuis (3DBAG) in lokaal/buurt.npz door de hoofdvormen uit ons eigen model oude-stadhuis:
muren met raamopeningen, topgevel, bordes, daken en de poort boven de St. Annastraat. Zonder metselwerk, beelden, kleur of opschrift: het blijft een grijs buurpand.
Gebruik: python3 stadhuis_blok.py [map van oude-stadhuis]"""
import json,math,os,re,sys,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else R+'/../../oude-stadhuis'
Z=np.load(S+'/renders/scene.npz'); K=json.load(open(R+'/lokaal/plek.json')); B=json.load(open(R+'/lokaal/buurt_3dbag.json')); Q=dict(np.load(R+'/lokaal/buurt.npz'))
WEL=re.compile(r'massa|Voorgevel - muur|natuurstenen kruis|natuurstenen kr|[Gg]las( glas)?$|gelede boog|gelede omlijsting|Waterlijst|waterlijst|Kantelen|Topgevel - (voluten$|lijsten|omlijstingen)|[Bb]ordes - (treden|borst|hoek)|omlijsting (vensterrij|onderbouw)|ontlastingsbogen|Doorgang - balken|Trapdakkapel - (romp|dekstenen|leien kap)|^Dak |Luikdakkapel - (kastje|spitsje|luik rood)|rollaag|Schoorsteen \d|kroonlijst|Platte daken|Trapgevel .* dekstenen|bakgoten|- goot|- goten|Vensterdorpel')
DAK=re.compile(r'^Dak |Platte|leien k|spitsje|kastje')
H=math.radians(11.98); c,s=math.cos(H),math.sin(H); dx,dy=78568.6-K['O'][0],390093.6-K['O'][1]; dz=8.6-K['N']      # assen van oude-stadhuis (lok.py daar)
T,k=[],[]
for i,m in enumerate(json.loads(str(Z['meta']))):
    if not WEL.search(m[0]) or re.search('Boogveld|Grote Markt|[Ll]antaarn',m[0]): continue
    v=Z['v%d'%i].astype(float); f=Z['f%d'%i]
    for M in Z['m%d'%i]:
        p=(v@M[:3,:3].T+M[:3,3])/1000; p=np.c_[p[:,0]*c-p[:,1]*s+dx,p[:,0]*s+p[:,1]*c+dy,p[:,2]+dz]; t=p[f]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); L=np.linalg.norm(n,axis=1); g=L>1e-7; t,n,L=t[g],n[g],L[g]
        T.append(t); k.append(np.where(n[:,2]/L>.96,2,1) if DAK.search(m[0]) else np.zeros(len(t),int))
T=np.concatenate(T).astype(np.float32); k=np.concatenate(k); id_=[n for n,o in enumerate(B) if '0748100000005608' in o['id']][0]; h=Q['i']!=id_
np.savez_compressed(R+'/lokaal/buurt.npz',t=np.concatenate([Q['t'][h],T]),k=np.concatenate([Q['k'][h],k]).astype(np.uint8),i=np.concatenate([Q['i'][h],np.full(len(T),id_)]).astype(np.uint16)); print('oude stadhuis:',(~h).sum(),'driehoeken eruit,',len(T),'erin; onder',T[...,2].min(),'boven',T[...,2].max())
W=np.load(R+'/lokaal/bomen.npy'); np.save(R+'/lokaal/bomen.npy',W[~((W[:,2]<5)&(W[:,1]<-15))])      # lage punten op de markt zijn parasols, geen bomen
