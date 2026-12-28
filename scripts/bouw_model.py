"""Hotel De Draak (De Draak + St. Joris), Grote Markt 36-38, Bergen op Zoom - FreeCAD-model van de buitenkant, toestand omstreeks 2010 (voor de brand van 2013).
Draaien: scripts/bouw.sh. Document in mm. x = oost, y = noord, z = 0 = stoep voor het hotel (NAP +9,10 m). Elke gevel is getekend in eigen assen: u naar rechts, -y naar de straat, z omhoog.
Herkomst van de maten: [F] teruggerekend uit twee foto's (gezamenlijke camera-oplossing, ca. 2-3 cm), [L] laserhoogte, [B] BAG-omtrek, [O] luchtfoto, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Hotel_De_Draak'
for f_ in('gereedschap','bekleding','vrij','hulp','sier'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
sys.path.insert(0,ROOT+'/scripts/lokaal'); import lok
from scipy import ndimage
uu=shapely.union_all; tr2=shapely.affinity.translate
G1,G2,G3,G4,G5,G9='1 De Draak','2 St. Joris','3 Daken','4 Zij- en achterkant','5 Portiek en draak','9 Straat'
TINT['pan']=['panr0','panr1','panr2']; TINT['wbk']=['witbak0','witbak1','witbak2']; STEEN['wbk']=(208,208,8,7); TINT['zbk']=['zij0','zij1','zij2']; STEEN['zbk']=(208,208,9,8)
RW=lambda s:[(-3000+i*62.,-3000+(i+1)*62.,s) for i in range(400)]
# ================================================================ plaats [B]
hk,hj=math.radians(13.82),math.radians(17.4); O0=np.array([5.19,-17.05]); rm=lambda a,o=O0:App.Matrix(math.cos(a),-math.sin(a),0,o[0]*1000, math.sin(a),math.cos(a),0,o[1]*1000, 0,0,1,0, 0,0,0,1)
MD,MJ=rm(hk),rm(hj); ri=lambda a:np.array([math.cos(a),math.sin(a)]); W,WJ=8290,5420
FL,FR,E1,E2,RR,RL=O0,O0+ri(hk)*8.29,np.array([8.69,-1.17]),np.array([6.85,4.35]),np.array([.17,17.91]),np.array([-7.21,14.55]); DR=[FL,FR,E1,E2,RR,RL]
JL=O0-ri(hj)*5.42; ld=np.array([-.384,.923]); rd=(RL-FL)/np.linalg.norm(RL-FL); J3,J4=JL+ld*10.7,FL+rd*10.4; A3,A4=JL+ld*20.2,FL+rd*19.6
class Vak:
    """verzamelt onderdelen in gevelassen per naam en zet ze als een object op hun plaats"""
    def __init__(s,M,g,pre=''): s.M,s.g,s.d,s.t,s.p=M,g,{},{},pre
    def __call__(s,nm,kl,*q): s.d.setdefault((nm,kl),[]).extend(x for l in q for x in(l if isinstance(l,(list,tuple)) else [l]))
    def m(s,nm,kl,T): s.t.setdefault((nm,kl),[]).append(np.asarray(T,float).reshape(-1,3,3))
    def rij(s,nm,kl,T,p): mesh(s.p+nm,T,s.g,kl,[s.M*schuif(*q) for q in p])       # zelfde onderdeel vaker geplaatst
    def uniek(s,n,k):
        if n in OB and n+' ('+k+')' in OB: raise ValueError('dubbele naam '+n)
    def klaar(s):
        for (n,k),l in s.d.items(): s.uniek(s.p+n,k); zet(s.p+n if s.p+n not in OB else s.p+n+' ('+k+')',_tr(comp(l),s.M),s.g,k)
        M=nm4(s.M)
        for (n,k),l in s.t.items(): s.uniek(s.p+n,k); mesh(s.p+n if s.p+n not in OB else s.p+n+' ('+k+')',zetm(np.concatenate(l),M),s.g,k)
def ringp(P,b): return P.difference(P.buffer(-b,join_style=2))
def gordijn(x0,x1,z0,z1,y,st=26,a=9):                                   # geplooide vitrage
    n=max(8,int((x1-x0)/st)); f=lambda i:y+a*math.sin(i*2.1)+a*.5*math.sin(i*.9+x0); xs=np.linspace(x0,x1,n+1); t=[]
    for i in range(n): a_,b_,c_,d_=(xs[i],f(i),z0),(xs[i+1],f(i+1),z0),(xs[i+1],f(i+1),z1),(xs[i],f(i),z1); t+=[(a_,b_,c_),(a_,c_,d_)]
    return t
def raam(F,nm,cx,hw,z0,z1,tus=(),roe=(),fw=50,mid=100,sw=35,y=95,kl='kozijnwit',ruit='vitrage',lood=(),twee=True):
    """venster: kozijn, tussendorpels tus=[(z,hoogte)], per vak twee draairamen met roeden roe (hoogten), geplooide vitrage of glas in lood"""
    K=sbox(cx-hw,z0,cx+hw,z1); zs=[z0+fw]+[v for z,h in tus for v in(z,z+h)]+[z1-fw]; L=[]
    for r,(a,b) in enumerate(zip(zs[::2],zs[1::2])):
        for x0,x1 in(((cx-hw+fw,cx-mid/2),(cx+mid/2,cx+hw-fw)) if (twee is True or r in(twee or ())) else ((cx-hw+fw,cx+hw-fw),)): L.append((x0,x1,a,b,r))
    F(nm+' - kozijnen',kl,pp(K.difference(uu([sbox(a,c,b,d) for a,b,c,d,_ in L])),y-28,y+60))
    for a,b,c,d,r in L:
        S=sbox(a,c,b,d); G_=S.buffer(-sw,join_style=2); F(nm+' - ramen',kl,pp(S.difference(G_),y-6,y+42)); F(nm+' - ramen',kl,pp(G_.difference(G_.buffer(-9,join_style=2)),y+4,y+34)); x0,z_,x1,z2=G_.bounds
        for q in roe:
            if z_+90<q<z2-90: F(nm+' - ramen',kl,box(x0,x1,y+4,y+36,q-13,q+13))
        if r in lood:
            t=[]; n,k=max(2,round((x1-x0)/135)),max(2,round((z2-z_)/135))
            for i in range(1,n): t.append(van(box(x0+(x1-x0)*i/n-4,x0+(x1-x0)*i/n+4,y+20,y+30,z_,z2)))
            for i in range(1,k): t.append(van(box(x0,x1,y+20,y+30,z_+(z2-z_)*i/k-4,z_+(z2-z_)*i/k+4)))
            F.m(nm+' - loodstrips','lood',np.concatenate(t)); F(nm+' - glas','glas',box(x0,x1,y+26,y+30,z_,z2))
        elif ruit=='vitrage': F.m(nm+' - vitrage','vitrage',gordijn(x0,x1,z_,z2,y+32,a=5))
        else: F(nm+' - glas',ruit,box(x0,x1,y+26,y+30,z_,z2))
def groef(x,b,z0,z1,y,n=4,d=16):                                        # gegroefde pilaster
    P=sbox(x-b/2,z0,x+b/2,z1); g=[sbox(x-b/2+b*(i+.5)/n-b*.16/n*2,z0+40,x-b/2+b*(i+.5)/n+b*.16/n*2,z1-40) for i in range(n)]; return [pp(P,-y+d,0),pp(P.difference(uu(g)),-y,-y+d)]
def paneel(x0,x1,z0,z1,y,b=34,d=14): S=sbox(x0,z0,x1,z1); return [pp(ringp(S,b),-y-d,-y),pp(ringp(S.buffer(-b*.35,join_style=2),b*.45),-y-d-7,-y-d)]
def prof(z0,z1,e,x0,x1,trap=((0,.35,.35),(.35,.62,.6),(.62,.8,.86),(.8,1,1.))): return [box(x0-(e*c if x0<=x1 else 0),x1+e*c,-e*c,0,z0+(z1-z0)*a,z0+(z1-z0)*b) for a,b,c in trap]    # geprofileerde lijst met omgaande einden
# ================================================================ 1. voorgevel De Draak [F]
D=Vak(MD,G1,'De Draak - '); BX=[1070,3060,5060,7070]; ZE=13980
VEN=[(700,2740),(3330,5420),(6450,9370),(10500,12500)]                    # raamopeningen per bouwlaag
gat=[sbox(x-650,a,x+650,b) for x in BX for i,(a,b) in enumerate(VEN) if not(i==0 and x<2000)]+[sbox(500,-300,2010,2760)]
D('Voorgevel - muur','gevelwit',pp(sbox(0,-300,W,13560).difference(uu(gat)),0,380))
# ---- hardstenen plint in blokken
for a,b in((2010,3870),(3870,5900),(5900,W)):
    for x0,x1 in((a+3,(a+b)/2-3),((a+b)/2+3,b-3)): D('Voorgevel - plint','hardsteen',box(x0,x1,-62,0,-300,600),profiel([(0,600),(-62,600),(-62,612),(-30,640),(0,640)],x0,x1))
PIL=[4010,6045,8035]; PB=[(x,370 if x<8000 else 350) for x in PIL]+[(1985,330),(95,190)]
for x,b in PB:
    if x>1000: D('Voorgevel - plint','hardsteen',box(x-b/2-45,x+b/2+45,-135,0,-300,585),box(x-b/2-25,x+b/2+25,-112,0,585,610))
    z=[610,1530,2440,3370,4330,5320] if x>1000 else [3300,4330,5320]
    for a,c in zip(z,z[1:]): D('Voorgevel - pilasters begane grond en 1e verdieping','steenlicht',box(x-b/2,x+b/2,-88,0,a+2,c-2))
    if x>1000: D('Voorgevel - pilasters begane grond en 1e verdieping','steenlicht',*[box(x-b/2-e,x+b/2+e,-88-e,0,a,c) for a,c,e in((612,668,32),(668,700,22),(700,735,10))])
    D('Voorgevel - pilasters begane grond en 1e verdieping','steenlicht',*[box(x-b/2-e,x+b/2+e,-88-e,0,a,c) for a,c,e in((5285,5310,14),(5360,5400,18),(5400,5440,34),(5440,5500,48))])
# ---- vensters, omlijstingen en borstweringen
SMV=Vak(MD,G1+'/Vensters','De Draak - ')
for k,x in enumerate(BX):
    if k: raam(SMV,'Begane grond',x,610,730,2720,roe=(1420,2060),mid=100)
    raam(SMV,'1e verdieping',x,610,3380,5400,tus=[(4650,80)],mid=100); raam(SMV,'2e verdieping',x,625,6470,9350,tus=[(8570,85)],roe=(7870,),mid=108); raam(SMV,'3e verdieping',x,625,10520,12480,roe=(11800,),mid=108)
    for i,(a,b) in enumerate(VEN):
        if i==0 and not k: continue
        D('Vensternissen','gevelwit',pp(sbox(x-680,a-30,x+680,b+30).difference(sbox(x-(608 if i<2 else 623),a+28,x+(608 if i<2 else 623),b-18)),64,150))
        O=sbox(x-650,a,x+650,b); R_=O.buffer(85 if i<3 else 70,join_style=2).difference(O).intersection(sbox(x-900,a,x+900,b+90)); D('Voorgevel - vensteromlijstingen','gevelwit',pp(R_,-26,0),pp(O.buffer(34,join_style=2).difference(O).intersection(sbox(x-900,a,x+900,b+40)),-40,-26))
    if k: D('Voorgevel - lijsten en borstweringen','gevelwit',prof(2752,2830,62,x-760,x+760),paneel(x-690,x+690,2865,3205,0),prof(3225,3330,70,x-735,x+735)); D('Voorgevel - dorpels','hardsteen',box(x-690,x+690,-70,60,660,706))
    D('Voorgevel - lijsten en borstweringen','gevelwit',paneel(x-640,x+640,6225,6400,0,24,10),box(x-700,x+700,-58,40,6405,6448),box(x-690,x+690,-40,40,10462,10500)); D('Voorgevel - loodstroken','lood',box(x-640,x+640,-30,60,6448,6456),box(x-640,x+640,-30,60,3330,3338),box(x-640,x+640,-30,60,10500,10508))
# ---- fascia met de naam en eerste lijst
D('Voorgevel - lijsten en borstweringen','gevelwit',box(0,W,-92,0,5500,5985),box(0,W,-102,0,5494,5525),profiel([(0,5985),(-100,5985),(-112,6010),(-112,6040),(-150,6062),(-185,6085),(-200,6090),(-200,6135),(-188,6150),(0,6185)],-30,W+40))
NAAMB=woord('HOTELDEDRAAK',[(1205,300),(1685,325),(2060,325),(2420,290),(2815,290),(3560,305),(4060,285),(4800,325),(5265,330),(5690,345),(6125,345),(6560,335)],545,5497); D.m('Naam - vergulde letters','goud',np.array(sch_(NAAMB,0,-128))); D('Naam - stiften','ijzer',*[buis((x,-130,z),(x,-90,z),7) for x in range(1280,6900,460) for z in(5560,5960)])
# ---- 2e verdieping: dubbele pilasters met acanthusconsoles, fries met ranken
PP2=[205,1850,2170,3835,4205,5850,6200,7870]
for x in PP2:
    D('2e verdieping - pilasters','gevelwit',box(x-92,x+92,-46,0,6185,9160),paneel(x-82,x+82,6480,9120,46,20,10),*[box(x-92-e,x+92+e,-46-e,0,a,c) for a,c,e in((6185,6330,26),(6330,6360,14))])
D.rij('2e verdieping - acanthusconsoles','gevelwit',acanthus(178,700,150),[(x,0,9850) for x in PP2])
ca,cb=cartouche(); D.rij('2e verdieping - friesornament','gevelwit',ca,[(x,-6,9665) for x in BX]); D.rij('2e verdieping - vergulde schilden','goud',cb,[(x,-10,9665) for x in BX])
D('Voorgevel - lijsten en borstweringen','gevelwit',box(0,W,-22,0,9455,9500),box(0,W,-34,0,9835,9860),profiel([(0,9860),(-60,9860),(-70,9885),(-150,9905),(-170,9940),(-215,9950),(-215,10000),(-200,10020),(0,10055)],-40,W+30),box(0,W,-28,0,10055,10340),profiel([(0,10340),(-60,10340),(-85,10365),(-120,10372),(-120,10425),(-105,10440),(0,10462)],-25,W+25))
# ---- 3e verdieping: brede pilasters, fries, leeuwenconsoles, kroonlijst
PC=[(150,280),(2010,440),(4010,440),(6040,440),(8060,400)]
for x,b in PC:
    D('3e verdieping - pilasters','gevelwit',box(x-b/2,x+b/2,-50,0,10462,12640),paneel(x-min(b,270)/2+20,x+min(b,270)/2-20,10600,12440,50,30,16)); D('3e verdieping - pilasters','gevelwit',box(x-b/2-14,x+b/2+14,-62,0,10462,10530))
D('3e verdieping - fries','gevelwit',profiel([(0,12640),(-52,12640),(-52,12675),(-70,12690),(-70,12720),(-95,12745),(-110,12780),(-110,12800),(0,12830)],0,W),box(0,W,-20,0,13470,13557),*[q for a,b in zip([x for x,_ in PC],[x for x,_ in PC][1:]) for q in paneel(a+230,b-230,12880,13330,0,40,16)])
lw,lg=leeuw(300,1060,380); D.rij('Kroonlijst - leeuwenconsoles','gevelwit',lw,[(x,0,13556) for x,_ in PC]); D.rij('Kroonlijst - vergulde druppels','goud',lg,[(x,0,13560) for x,_ in PC])
klos=comp([profiel([(0,0),(-330,0),(-330,-70),(-300,-95),(-250,-105),(-215,-150),(-150,-175),(-60,-185),(-40,-230),(0,-230)],-68,68),box(-82,82,-345,0,-28,0)]); xs=[a+(b-a)*(i+.5)/5+(b-a)*0 for a,b in zip([x for x,_ in PC],[x for x,_ in PC][1:]) for i in range(5)]; xs=[a+(b-a)*i/5 for a,b in zip([x for x,_ in PC],[x for x,_ in PC][1:]) for i in range(1,5)]
reeks('De Draak - kroonlijst, klossen',klos,[MD*schuif(x,0,13557) for x in xs],G1,'gevelwit')
KP=[(-.02,13.56),(.36,13.56),(.36,13.60),(.39,13.62),(.39,13.80),(.42,13.82),(.44,13.90),(.50,13.95),(.50,14.00),(-.02,14.03)]; D('Kroonlijst','gevelwit',omloop(KP,[(.42,0),(W/1000,0),(W/1000,.75)])); D('Kroonlijst - zinken goot','zink',omloop([(.05,14.03),(.485,14.0),(.485,14.045),(.45,14.05),(.05,14.06)],[(.42,0),(W/1000,0),(W/1000,.75)]))
HZ,HG=hek_draak(); PH=[(x,-62,z) for x in BX for z in(3345,6460,10512) if not(z<4000 and x<2000)]; D.rij('Hekjes - smeedijzer','zwart',HZ,PH); D.rij('Hekjes - vergulde bloemen','goud',HG,PH)
spot=comp([box(-14,14,-190,0,-10,10),_tr(Part.makeCylinder(62,150,V(0,0,0),V(0,0,1)),App.Matrix(1,0,0,0, 0,.9,-.42,-190, 0,.42,.9,-30, 0,0,0,1)),Part.makeCylinder(70,18,V(0,-262,100),V(0,-.42,.9))]); reeks('Gevelspots',spot,[MD*schuif(x,-40,z) for x in(2010,4010,6040) for z in(6290,10680)]+[MJ*schuif(x,-20,z) for x in(-3880,-2110) for z in(3300,9760)],G1+'/Verlichting','gevelwit')
D.klaar(); SMV.klaar()
# ================================================================ 5. portiek [F] en vergulde draak
P5=Vak(MD,G5); PX,PK=1250,850
kolom=lat((230,0),(230,95),(222,110),(232,130),(232,165),(205,190),(196,205),(186,222),(188,900),(178,1500),(164,2010),(178,2018),(178,2045),(164,2052),(164,2110),(182,2125),(205,2160),(212,2175),(212,2190),n=36)
P5.rij('Portiek - zuilen','steenlicht',kolom,[(PX+s*PK,-880,560) for s in(-1,1)])
for s in(-1,1):
    c=PX+s*PK; P5('Portiek - hardstenen voeten','hardsteen',box(c-265,c+265,-1150,-610,-150,560)); P5('Portiek - hardstenen voeten','hardsteen',box(c-250,c+250,-606,0,-150,430)); P5('Portiek - zuilen, dekplaten','steenlicht',box(c-215,c+215,-1095,-665,2750,2815)); P5('Portiek - zijwanden','gevelwit',box(c-110,c+110,-300,0,430,2815)); P5('Portiek - zijwanden','steenlicht',box(c-190,c+190,-330,-300,560,2815))
E=Polygon([(PX-PK-190,-1075),(PX+PK+190,-1075),(PX+PK+190,0),(PX-PK-190,0)]); om_=lambda e:[(PX-PK-190-e,0),(PX-PK-190-e,-1075-e),(PX+PK+190+e,-1075-e),(PX+PK+190+e,0)]
P5('Portiek - hoofdgestel','steenlicht',*[prisma(om_(e),a,b) for a,b,e in((2815,2850,8),(2850,2885,18),(2885,2915,40),(2915,3100,0),(3100,3125,16),(3125,3150,34),(3150,3180,52),(3180,3290,95))])
zt=3790; hb=PK+190+95; helling=math.atan2(zt-3290,hb); T_=Polygon([(PX-hb,3290),(PX+hb,3290),(PX,zt)])
P5('Portiek - fronton','steenlicht',pp(Polygon([(PX-hb+150,3286),(PX+hb-150,3286),(PX,zt-60)]),-1040,-100),*[pp(T_.difference(T_.buffer(-a,join_style=2)).difference(sbox(PX-hb+a*2.2,3280,PX+hb-a*2.2,3290+a)) ,-y,-100) for a,y in((45,1185),(80,1150),(110,1110),(135,1075))])
P5('Portiek - loden dak','lood',pp(shapely.LineString([(PX-hb-55,3290-24),(PX,zt+22),(PX+hb+55,3290-24)]).buffer(20,cap_style=2,join_style=2),-1215,0)); P5('Portiek - loden dak','lood',*[_tr(box(-22,22,-1220,0,0,34),App.Matrix(1,0,0,PX+s*300*k, 0,1,0,0, 0,0,1,zt+22-abs(300*k)*math.tan(helling), 0,0,0,1)) for s in(-1,1) for k in range(1,4)])
P5('Portiek - binnenzijde','gevelwit',box(PX-740,PX+740,-1000,-20,2790,2814)); P5('Portiek - lamp','lamp',Part.makeCylinder(95,40,V(PX,-560,2752),V(0,0,1)))
P5('Draak - zwarte sokkel','zwartsteen',box(PX-430,PX+430,-880,-370,3480,3985),box(PX-450,PX+450,-900,-350,3985,4020))
# ---- ingang: diepe nis met donkere deuren [F]; indeling van de deuren aangenomen
P5('Ingang - nis','gevelwit',box(500,560,380,1000,0,2760),box(1950,2010,380,1000,0,2760),box(500,2010,0,1000,2700,2760)); P5('Ingang - vloer','hardsteen',box(500,2010,-1300,1000,-120,8),box(PX-1150,PX+1150,-1350,-600,-120,4))
dv=sbox(560,8,1950,2700); lv=[sbox(620,60,1235,2120),sbox(1275,60,1890,2120),sbox(620,2200,1890,2640)]
P5('Ingang - deuren','deurzwart',pp(dv.difference(uu(lv)),860,930),*[pp(ringp(q,70),880,920) for q in lv[:2]]); P5('Ingang - glas','glas',*[pp(q,898,904) for q in lv]); P5('Ingang - deurgrepen','goud',*[buis((x,850,850),(x,850,1450),13) for x in(1215,1295)],*[buis((x,850,z),(x,890,z),9) for x in(1215,1295) for z in(870,1430)])
P5('Ingang - deurmat','zwart',box(640,1870,60,820,8,18)); P5('Portiek - menukast','zwart',box(1880,1950,-360,-330,1450,1950),box(1870,1960,-368,-360,1440,1960)); P5('Portiek - asbak','staaldonker',box(2290,2410,-520,-400,0,780)); P5('Portiek - asbak','goud',box(2310,2390,-524,-520,560,680))
dg,dw,dz=draak(5.); mD=MD*schuif(PX-10,-640,4020)*rm(math.radians(-46),(0,0)); mD.scale(1,1,1); K_=nm4(mD); K_[:3,:3]*=.97
for n,t,k in(('Draak - verguld beeld',dg,'goud'),('Draak - tanden',dw,'kozijnwit'),('Draak - tong en ogen',dz,'zwart')): mesh(n,zetm(t,K_),G5,k)
P5.klaar()
# ================================================================ 2. voorgevel St. Joris [F]
J=Vak(MJ,G2,'St. Joris - '); JV=Vak(MJ,G2+'/Vensters','St. Joris - '); PJ=[-5170,-3890,-2150,-360]; BJ=[(-4540,430),(-3065,660),(-1270,665)]      # penanten; vakken (hart, halve breedte)
g0=[sbox(-5010,0,-4090,4060),sbox(-3725,1380,-2415,4030),sbox(-1935,1380,-600,4030)]; g1=[sbox(x-h-10,5010,x+h+10,8080) for x,h in BJ]; g2=[sbox(x-h-10,9600,x+h+10,11960) for x,h in BJ]
J('Gevel - muur','jorisgroen',pp(sbox(-WJ,-300,0,13400).difference(uu(g0+g1+g2)),0,380))
# ---- plint van hardsteen met kelderlichten
vr=[sbox(-3480,40,-2660,190),sbox(-1640,40,-800,180)]
for a,b in((-4090,-2150),(-2150,0)): J('Gevel - plint','hardsteen',pp(sbox(a+3,-300,b-3,640).difference(uu(vr)),-70,0),pp(sbox(a+3,640,b-3,1220),-34,0),profiel([(0,1220),(-55,1220),(-88,1245),(-88,1335),(-70,1355),(0,1378)],a+3,b-3),profiel([(0,640),(-70,640),(-34,668),(0,668)],a+3,b-3))
J('Gevel - plint','hardsteen',box(-WJ,-5010,-70,0,-300,640),box(-WJ,-5010,-40,0,640,1220),box(-WJ-10,-5010,-88,0,1240,1370)); J('Gevel - kelderlichten','zwart',*[pp(q,-20,-8) for q in vr]); J('Gevel - kelderlichten','ijzer',*[box(x-5,x+5,-46,-34,a.bounds[1],a.bounds[3]) for a in vr for x in np.arange(a.bounds[0]+60,a.bounds[2]-20,75)])
for x,b in((-3890,370),(-2150,400),(-360,380)): J('Gevel - plint','hardsteen',box(x-b/2,x+b/2,-104,0,-300,655),*paneel(x-b/2+25,x+b/2-25,720,1180,34,26,12),box(x-b/2-12,x+b/2+12,-112,0,1240,1372))
# ---- begane grond: penanten met schijnvoegen
zv_=[1378,1720,2080,2420,2760,3080,3420,3750]
for x,b in((-5170,300),(-3895,370),(-2155,400),(-365,370)):
    for a,c in zip(zv_,zv_[1:]): J('Begane grond - penanten','jorisgroen',profiel([(0,a+10),(-34,a+10),(-46,a+22),(-46,c-22),(-34,c-10),(0,c-10)],x-b/2,x+b/2))
    J('Begane grond - penanten','jorisgroen',box(x-b/2,x+b/2,-32,0,1378,4800))
for x,h in BJ: J('Begane grond - witte panelen','gevelwit',pp(sbox(x-h*.90,4215,x+h*.90,4725),-24,0)); J('Begane grond - witte panelen','jorisgroen',pp(sbox(x-h*.90-30,4185,x+h*.90+30,4755).difference(sbox(x-h*.90,4215,x+h*.90,4725)),-14,0))
for i,(x,h) in enumerate(BJ): J.m('Begane grond - guirlandes','gevelwit',np.array(sch_(slinger(h*.62*(1 if i else 1.25),230,3+i),x,-26,4480)))
raam(JV,'Winkelramen',-3070,655,1380,4030,tus=[(3175,110)],mid=108,ruit='glasdonker',twee=(0,),fw=66); raam(JV,'Winkelramen',-1268,667,1380,4030,tus=[(3175,110)],mid=108,ruit='glasdonker',twee=(0,),fw=66); J('Begane grond - raamdorpels','gevelwit',*[box(x-h,x+h,-30,60,1378,1415) for x,h in((-3070,655),(-1268,667))])
# ---- deur met stoep
J('Ingang St. Joris - deur','deurzwart',pp(sbox(-5010,400,-4090,4060).difference(uu([sbox(-4950,3210,-4150,4000)])),150,220),*paneel(-4900,-4200,1520,2980,-150,40,12),*paneel(-4900,-4200,560,1420,-150,40,12)); J('Ingang St. Joris - bovenlicht','glas',box(-4950,-4150,190,196,3210,4000)); JV.m('Ingang St. Joris - glas in lood','lood',np.concatenate([van(box(-4950+100*i-4,-4950+100*i+4,180,190,3210,4000)) for i in range(1,8)]+[van(box(-4950,-4150,180,190,3210+z-4,3210+z+4)) for z in(130,260,390,520,650)]+[rol(vlk(boogl(-4550,3610,150,150,0,360,30),182),8,True)]))
J('Ingang St. Joris - tussendorpel','jorisgroen',profiel([(150,3060),(110,3060),(90,3090),(90,3160),(110,3200),(150,3210)],-5010,-4090)); J('Ingang St. Joris - stoep','hardsteen',box(-5080,-4060,-330,400,-200,75),box(-5040,-4075,-200,400,75,185),box(-5010,-4090,-70,400,185,295),box(-5010,-4090,20,400,295,400))
def letters(t,h,x,z,font='DejaVu Serif',**k):
    P=Polygon()
    for p in TextPath((0,0),t,size=100,prop=FontProperties(family=font,**k)).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; q=h/(a[3]-a[1]); P=shapely.affinity.scale(P,q,q,origin=(0,0)); a=P.bounds; return tr2(P,x-(a[0]+a[2])/2,z-(a[1]+a[3])/2)
J('Ingang St. Joris - naam','kozijnwit',pp(letters('St. Joris',115,-4555,2830,style='italic').buffer(.8),134,138)); J('Ingang St. Joris - deurknop','goud',Part.makeSphere(38,V(-4160,110,1450)),buis((-4160,110,1450),(-4160,150,1450),14))
J('Gevel - bordjes','gevelwit',box(-3965,-3815,-56,-46,2180,2330)); J('Gevel - bordjes','goud',pp(shapely.Point(-3890,2255).buffer(48).difference(shapely.Point(-3890,2255).buffer(34)),-60,-56)); J('Gevel - bordjes','zwart',Part.makeCylinder(150,30,V(-3890,-46,1865),V(0,-1,0)),box(-3990,-3790,-60,-46,1490,1570)); J('Gevel - bordjes','vlagrood',box(-450,-270,-56,-46,1770,2110)); J('Gevel - bordjes','vlagblauw',box(-450,-290,-56,-46,1410,1610))
# ---- balkon op vier voluutconsoles
J.rij('Balkon - voluutconsoles','gevelwit',voluut(230,1060,440),[(x,0,4800) for x in(-5185,-3890,-2105,-290)])
J('Balkon - plaat','gevelwit',*[box(-WJ+30-e,15+e,-500-e,0,a,b) for a,b,e in((4800,4835,-20),(4835,4862,0),(4862,4890,28),(4890,4905,45),(4905,4985,62))])
BP=[-5190,-3870,-2010,-125]
for x in BP:
    J('Balkon - postamenten','gevelwit',box(x-125,x+125,-560,-310,4985,5070),box(x-108,x+108,-543,-327,5070,5100),box(x-96,x+96,-531,-339,5100,5640),*[box(x-96-e,x+96+e,-531-e,-339+e,a,b) for a,b,e in((5640,5665,18),(5665,5735,42),(5735,5760,22))],*[_tr(s,schuif(0,-531,0)) for s in paneel(x-62,x+62,5160,5590,0,18,10)])
J.rij('Balkon - bollen','gevelwit',lat((62,0),(62,18),(34,34),(30,52),(62,72),(86,105),(92,140),(82,180),(55,210),(28,222),(20,240),(6,250),n=24),[(x,-435,5760) for x in BP])
for i,(a,b) in enumerate(zip(BP,BP[1:])): z_,g_=hek_joris(b-a-190,640,2 if i==0 else 3); J.m('Balkon - smeedijzeren hek','zwart',np.array(z_)+np.array([(a+b)/2,-435,5020])); J.m('Balkon - vergulde lelies','goud',np.array(g_)+np.array([(a+b)/2,-435,5020]))
# ---- 1e verdieping
for i,(x,h) in enumerate(BJ): raam(JV,'1e verdieping',x,h,5010,8070,tus=[(7200,95)],roe=(),mid=108,ruit='glas',lood=(0,1),twee=(0,1) if i else (),fw=62); J('1e verdieping - vensteromlijstingen','gevelwit' if False else 'jorisgroen',pp(sbox(x-h-10,5010,x+h+10,8080).buffer(60,join_style=2).difference(sbox(x-h-10,4000,x+h+10,8080)),-18,0))
def pil(z0,zm,z1,z2,b,nm,kl='jorisgroen'):
    for x in PJ: J(nm,kl,*groef(x,b,z0+150,zm,58)); J(nm,kl,*[box(x-b/2-e,x+b/2+e,-58-e,0,a,c) for a,c,e in((z0,z0+120,18),(z0+120,z0+150,8),(zm,zm+34,14),(zm+34,zm+60,24),(z1,z1+40,12),(z1+40,z1+90,26),(z1+90,z2,40))],box(x-b/2,x+b/2,-58,0,zm+60,z1),*paneel(x-b/2+24,x+b/2-24,zm+130,z1-70,58,18,9))
pil(4985,6910,8050,8200,250,'1e verdieping - pilasters')
J('1e verdieping - lijsten','gevelwit',profiel([(0,8200),(-70,8200),(-82,8225),(-100,8240),(-100,8275),(-125,8300),(-125,8322),(0,8345)],-WJ+40,-70)); J('1e verdieping - fries','jorisgroen',*[q for x in PJ for q in groef(x,190,8345,8790,40,3)])
for i,(x,h) in enumerate(BJ): J.m('1e verdieping - friesornament','jorisgeel',np.array(sch_(friesrank(h*1.55,5+i),x,0,8540)))
J('1e verdieping - lijsten','gevelwit',profiel([(0,8790),(-70,8790),(-80,8815),(-130,8835),(-150,8850),(-150,8905),(-138,8920),(0,8945)],-WJ+20,-30),box(-WJ+70,-60,-50,0,8945,9460),*[pp(ringp(Polygon([(x-h-60,8945),(x+h+60,8945),(x+h+60,8990),(x+h+10,9010),(x+h-30,9075),(x-h+30,9075),(x-h-10,9010),(x-h-60,8990)]),16),-62,-50) for x,h in BJ],box(-WJ+200,-190,-58,-50,9200,9212)); J('2e verdieping - dorpel','hardsteen',profiel([(0,9460),(-90,9460),(-130,9490),(-130,9585),(0,9602)],-WJ+10,-20))
# ---- 2e verdieping
for i,(x,h) in enumerate(BJ): raam(JV,'2e verdieping',x,h,9610,11680,tus=[(11020,85)],mid=125,lood=(1,),twee=(0,),fw=62); J('2e verdieping - neggen','jorisgroen',box(x-h-10,x+h+10,70,380,11680,11960)); w=2*h-30; z_,g_=hek_joris(w,500,2 if i==0 else 3); J.m('2e verdieping - hekjes','zwart',np.array(z_)+np.array([x,-20,9612])); J.m('2e verdieping - vergulde lelies','goud',np.array(g_)+np.array([x,-20,9612]))
for x in PJ: J('2e verdieping - pilasters','jorisgroen',box(x-128,x+128,-50,0,9602,11970),*[box(x-128-e,x+128+e,-50-e,0,a,c) for a,c,e in((9602,9720,14),(11925,11945,10),(11970,12010,22),(12010,12060,34),(12060,12200,46),(12200,12240,70))])
J('2e verdieping - lijsten','jorisgroen',box(-WJ+60,-50,-30,0,12000,12080),box(-WJ+60,-50,-52,0,12180,12215)); reeks('St. Joris - 2e verdieping, tandlijst',comp([profiel([(0,0),(-70,0),(-70,-55),(-52,-72),(-30,-80),(0,-80)],-38,38)]),[MJ*schuif(x,-30,12180) for a,b in zip(PJ,PJ[1:]) for x in np.linspace(a+215,b-215,max(3,round((b-a-430)/160)+1))],G2,'jorisgroen')
J('2e verdieping - lijsten','jorisgroen',profiel([(0,12215),(-90,12215),(-105,12245),(-150,12265),(-165,12300),(-165,12340),(-185,12365),(-185,12400),(0,12430)],-WJ+20,-20))
# ---- attiek en kroonlijst
J('Attiek - pilasters','gevelwit',*[q for x in PJ for q in groef(x,190,12430,12980,46,3)],*[box(x-95-e,x+95+e,-46-e,0,a,c) for x in PJ for a,c,e in((12430,12500,10),(12980,13015,12),(13015,13060,26),(13100,13160,20))]); J('Attiek - witte panelen','gevelwit',*[pp(sbox((a+b)/2-(b-a)/2+230,12540,(a+b)/2+(b-a)/2-230,12975),-22,0) for a,b in zip(PJ,PJ[1:])])
J('Kroonlijst - architraaf','jorisgroen',profiel([(0,13060),(-24,13060),(-24,13100),(-45,13110),(-45,13140),(0,13150)],-WJ+30,-20),box(-WJ+20,-10,-50,0,13290,13345)); reeks('St. Joris - kroonlijst, tandjes',box(-19,19,-105,0,0,92),[MJ*schuif(x,0,13200) for x in np.arange(-WJ+60,-20,68)],G2,'jorisgroen')
for x in PJ: J('Kroonlijst - klossen','jorisgroen',profiel([(0,13347),(-420,13347),(-420,13290),(-385,13255),(-330,13250),(-290,13190),(-200,13160),(0,13150)],x-90,x+90),box(x-108,x+108,-435,0,13322,13346))
KJ=[(-.02,13.35),(.45,13.35),(.45,13.40),(.47,13.42),(.47,13.56),(.50,13.59),(.55,13.66),(.58,13.68),(.58,13.75),(-.02,13.80)]; J('Kroonlijst','gevelwit',omloop(KJ,[(-WJ/1000,.5),(-WJ/1000,0),(.02,0),(.02,.35)])); J('Kroonlijst - zinken goot','zink',omloop([(.05,13.78),(.565,13.75),(.565,13.80),(.05,13.83)],[(-WJ/1000,.5),(-WJ/1000,0),(.02,0),(.02,.35)]))
J('Hemelwaterafvoer','zink',buis((-WJ+45,-70,12900),(-WJ+45,-70,300),40),buis((-WJ+45,-380,13350),(-WJ+45,-70,12900),40),*[box(-WJ-5,-WJ+95,-115,0,z,z+25) for z in range(700,12800,1700)],Part.makeCylinder(52,600,V(-WJ+45,-70,-100),V(0,0,1)))
J.klaar(); JV.klaar()
# ---- drie vlaggenstokken op het balkon [F]; vlaggen hangen slap
def vlag(a,b,kl,L=2350.,hs=1500.,zaad=1,ex=1):
    """banen van boven naar onder langs de stok; kl = [(kleur, deel)]"""
    a,b=np.array(a,float),np.array(b,float); d=(a-b)/np.linalg.norm(a-b); n,m=46,40; g=np.random.default_rng(zaad); f1,f2=g.uniform(0,6,2); S,T=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,m+1),indexing='ij'); tr_=T**.75
    mg=np.clip(T*1.9,0,1)[...,None]; P=b+np.array([0,0,-120.])+S[...,None]*(hs*(1-.45*tr_))[...,None]*(d*(1-mg)+np.array([ex*.8,.25,d[2]*.35])*mg); P[...,2]-=L*T*(1-.12*S)+S*T*180; vo=(28+95*T)*np.sin(T**.6*3); P[...,1]-=vo*np.sin(S*17+f1+T*1.4)+40*T; P[...,0]+=vo*.75*np.cos(S*17+f2*.3+T*1.1)+g.uniform(-60,60)*T
    z=0; r=[]
    for k,w_ in kl:
        i0,i1=round(z*n),round((z+w_)*n); z+=w_; Q=P[i0:i1+1]; A_,B_,C_,D_=Q[:-1,:-1],Q[1:,:-1],Q[1:,1:],Q[:-1,1:]; t=np.concatenate([np.stack([A_,B_,C_],2).reshape(-1,3,3),np.stack([A_,C_,D_],2).reshape(-1,3,3)]); nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); nn/=np.linalg.norm(nn,axis=1)[:,None,None][:,0]+1e-9; r.append((k,np.concatenate([t,t[:,::-1]+nn[:,None]*-3])))
    return r
FV=Vak(MJ,G2+'/Vlaggen'); VT={}
for i,(a,b,kl) in enumerate((((-3330,-470,5100),(-4340,-2500,9350),[('kozijnwit',.34),('vlaggroen',.36),('kozijnwit',.30)]),((-3060,-470,5100),(-2930,-2650,9600),[('vlagrood',.334),('kozijnwit',.333),('vlagblauw',.333)]),((-2850,-470,5100),(-1500,-2500,9400),[('vlagrood',.40),('kozijnwit',.12),('vlaggroen',.06),('kozijnwit',.12),('vlagrood',.30)]))):
    q=np.array(b,float)-np.array(a,float); q/=np.linalg.norm(q); FV('Vlaggenstokken','gevelwit',Part.makeCone(36,24,(V(*b)-V(*a)).Length,V(*a),V(*q))); FV('Vlaggenstokken - bollen','goud',Part.makeSphere(62,V(*(np.array(b)+q*50))),Part.makeCone(26,4,140,V(*(np.array(b)+q*95)),V(*q))); FV('Vlaggenstokken - beugels','ijzer',Part.makeCylinder(52,90,V(*(np.array(a)+q*330)),V(*q)),box(a[0]-60,a[0]+60,-520,-400,4985,5110))
    for k,t in vlag(a,b,kl,zaad=3+i,ex=1 if i==0 else -1): FV.m('Vlag %d - %s'%(i+1,k),k,t)
FV.klaar()
# ================================================================ 3. daken [L]
pol=lambda q:Polygon([tuple(p) for p in q]); f3=lambda P,p:(p[0],p[1],zv(P,p))
def vlak_(a,b,z,s):                                                     # dakvlak vanaf gootlijn a-b (linksom), helling s; geeft (gx,gy,c) voor z=gx x+gy y+c
    d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]]); return(s*n[0],s*n[1],z-s*(n@a))
def dak(nm,om,pl_,z0,soort,uit=.12,weg=()):                       # weg: grondvlakken (m) waar geen dak ligt, zoals onder een dakkapel die op de goot staat
    P=pol(om).buffer(uit,join_style=2); R=[]
    for p in pl_:
        r=P
        for q in pl_:
            if q is not p: r=r.intersection(hv(p,q))
        R.append(r)
    S=[]
    for p,r in zip(pl_,R):
        if r.is_empty: continue
        for g_ in weg: r=r.difference(g_)
        c=[tuple(q) for q in list(shapely.geometry.polygon.orient(r).exterior.coords)[:-1]]; S.append(veelvlak([[(x*1000,y*1000,z0*1000) for x,y in c][::-1],[(x*1000,y*1000,max(z0+.01,zv(p,(x,y)))*1000) for x,y in c]]+[[(c[i][0]*1000,c[i][1]*1000,z0*1000),(*[v*1000 for v in c[(i+1)%len(c)]],z0*1000),(*[v*1000 for v in c[(i+1)%len(c)]],max(z0+.01,zv(p,c[(i+1)%len(c)]))*1000),(c[i][0]*1000,c[i][1]*1000,max(z0+.01,zv(p,c[i]))*1000)] for i in range(len(c))]))
        n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u); Q=[V(x*1000,y*1000,zv(p,(x,y))*1000) for x,y in c]; o=min(Q,key=lambda q:q.z); Pv=Polygon([((q-o).dot(u),(q-o).dot(w)) for q in Q]).buffer(0)
        if soort=='pan': golf((o,u,w,n),Pv,G3+'/'+nm)
        else: bekleed((o,u,w,n),Pv,DAKRIJ['lei'],G3+'/'+nm)
    N_=[]
    for i in range(len(pl_)):
        for j in range(i):
            l=R[i].buffer(1e-6).intersection(R[j].buffer(1e-6))
            if l.is_empty or l.length<.6: continue
            c=np.array(l.minimum_rotated_rectangle.exterior.coords)[:4]; e=max(((a,b) for a in c for b in c),key=lambda q:np.linalg.norm(q[0]-q[1])); N_.append((f3(pl_[i],e[0]),f3(pl_[i],e[1])))
    zet(nm+' - dakvlak',comp(S),G3,'panr' if soort=='pan' else 'leidonker'); return R,N_
def voet(M,x,b,y): return Polygon([(q.x/1000,q.y/1000) for q in(M*V(x+e,f,0) for e,f in((-b/2+4,-400),(b/2-4,-400),(b/2-4,y+150),(-b/2+4,y+150)))]).buffer(0)
SD=1.285; PD=[vlak_(DR[i],DR[(i+1)%6],13.98 if i==0 else 13.85,1.42 if i in(0,4) else SD) for i in range(6)]
RD_,ND=dak('De Draak',DR,PD,13.62,'pan',.10,[voet(MD,4070,2060,60)]); dz_=lambda p:min(zv(q,p) for q in PD); zet('De Draak - nok- en hoekvorsten',comp([s for a,b in ND for s in vorst(a,b)]),G3,'panr'); print('nok De Draak',max(max(a[2],b[2]) for a,b in ND))
SJ=[JL,O0,J4,J3]; PJ_=[vlak_(JL+ri(hj+math.pi/2)*.12,O0+ri(hj+math.pi/2)*.12,13.80,1.25),vlak_(O0,J4,13.62,.72),vlak_(J4,J3,13.8,1.25),vlak_(J3,JL,13.62,.72)]
_,NJ=dak('St. Joris',SJ,PJ_,13.6,'lei',0.,[voet(MJ,-2750,1420,150)]); jz=lambda p:min(zv(q,p) for q in PJ_); zet('St. Joris - loden hoeken en nok',comp([buis(tuple(np.array(a)*1000),tuple(np.array(b)*1000),58) for a,b in NJ]),G3,'loodwit'); print('nok St. Joris',max(max(a[2],b[2]) for a,b in NJ))
# ---- dakkapellen: doos met deksel, wangen en raam; M = voorvlak onderkant midden
def kapel(nm,M,b,h,diep,fronton=False,kl='gevelwit',n=1,wang='leidonker',dakkl='zink',st=90,kruis=False,goot=None,slab=None):
    """st: breedte stijlen; kruis: een raam met vier ruiten; goot: (diepte, hoogte) van de zinken strook tot de goot; slab: (hoogte dakvlak bij de voorkant, helling) voor een loodslab over de pannen"""
    F=Vak(M,G3+'/Dakkapellen'); O=sbox(-b/2+st,70,b/2-st,h-60); F(nm+' - front',kl,pp(sbox(-b/2,-700,b/2,h).difference(O),0,70)); F(nm+' - romp',wang,box(-b/2+12,b/2-12,190,diep,-700,h-10),box(-b/2+12,-b/2+60,70,190,-700,h-10),box(b/2-60,b/2-12,70,190,-700,h-10)); w=(b-2*st)/n
    for i in range(n): raam(F,nm,-b/2+st+w*(i+.5),w/2,70,h-60,fw=30,mid=56 if n==1 else 34,sw=40,y=48,roe=((h+10)/2,) if n>1 or kruis else (),twee=n==1 and b>1300 and not kruis)
    for i in range(n if n>1 or kruis else 0): F(nm+' - ramen','kozijnwit',box(-b/2+st+w*(i+.5)-12,-b/2+st+w*(i+.5)+12,52,84,140,h-130))
    if kruis: F(nm+' - front',kl,*[box(e*(b/2-st/2)-st/2+18,e*(b/2-st/2)+st/2-18,-28,0,-120,h-20) for e in(-1,1)],box(-b/2-14,b/2+14,-44,0,h-62,h-8))
    if goot: F(nm+' - gootstrook','zink',box(-b/2,b/2,-goot[0],0,goot[1]-45,goot[1]))
    if slab: zt,hl=slab; F(nm+' - loodslab','loodwit',profiel([(0,zt+55),(-7,zt+55),(-7,zt+7),(-170,zt+7-163*hl),(-170,zt-163*hl),(0,zt)],-b/2-45,b/2+45))
    if fronton:
        zt=h+500; T=Polygon([(-b/2-150,h+20),(b/2+150,h+20),(0,zt)]); F(nm+' - front',kl,pp(T.buffer(-70,join_style=2),-20,60),pp(T.difference(T.buffer(-60,join_style=2)),-190,60),pp(T.difference(T.buffer(-95,join_style=2)),-120,60),box(-b/2-130,b/2+130,-170,60,h-30,h+40),box(-b/2-90,b/2+90,-120,60,h-70,h-30)); F(nm+' - dak',dakkl,pp(shapely.LineString([(-b/2-175,h+18),(0,zt+18),(b/2+175,h+18)]).buffer(16,cap_style=2,join_style=2),-200,diep+400)); F(nm+' - romp',wang,pp(T.buffer(-20,join_style=2),60,diep+300))
    else: F(nm+' - deksel',kl,box(-b/2-110,b/2+110,-150,diep,h,h+45),box(-b/2-140,b/2+140,-180,diep,h+45,h+105)); F(nm+' - dak',dakkl,box(-b/2-120,b/2+120,-160,diep,h+105,h+118))
    F.klaar()
kapel('Dakkapel voor',MD*schuif(4070,60,13990),2060,1330,1900,True,n=2,goot=(112,68))
kapel('Dakkapel St. Joris',MJ*schuif(-2750,150,13900),1420,1150,2380,st=235,kruis=True,goot=(205,-65))      # [F] op de goot, een raam met vier ruiten tussen brede stijlen
def opdak(px,py,vl):                                               # luchtfoto 2026 -> dakpunt; dak helt in de foto ca. 0,45 m per m hoogte naar het noorden
    a=max((q for s in ND for q in s),key=lambda q:-q[1]-(0 if q[2]>18 else 99)); x=a[0]+(px-935)/42; dy=-(py-1310)/42; y=a[1]+dy; x0=x
    for _ in range(80): z=min(zv(PD[i],(x,y)) for i in vl); y=.5*y+.5*(a[1]+.45*a[2]+dy-.45*z); x=.5*x+.5*(x0+.05*(a[2]-z))
    return x,y,z,min(vl,key=lambda i:zv(PD[i],(x,y)))
hw,ho=math.atan2(*(RL-FL)[::-1]),math.atan2(*(E1-FR)[::-1]); hr=lambda p:hw+math.pi/2+math.pi if False else None
def opgoot(i,t,z): p=PD[i]; n=np.array(p[:2])/np.linalg.norm(p[:2]); a=DR[i]+(DR[(i+1)%6]-DR[i])*t; q=a+n*(z-zv(p,a))/np.linalg.norm(p[:2]); return q[0],q[1],z,i
def opM(x,y,z,i,dw=0): p=PD[i]; n=np.array([-p[0],-p[1]]); n/=np.linalg.norm(n); return plaats((n[0],n[1],0),x*1000+n[0]*dw,y*1000+n[1]*dw,z*1000)
def iv(x,y): return min(range(6),key=lambda i:zv(PD[i],(x,y)))
UP=.19                                                             # onderkant raam net boven de pannen
for k,(px,py) in enumerate(((545,605),(612,612),(600,722),(665,740),(785,1050),(890,615),(925,700),(525,318),(612,272))):
    x,y,z,i=opdak(px,py,(5,)) if k<5 else opgoot(*((3,.30,15.6),(3,.13,15.6),(4,.36,15.4),(4,.66,15.4))[k-5]); print('kapel',k,round(x,2),round(y,2),round(z,2),i); kapel('Dakkapel %d'%(k+1),opM(x,y,z-.35+UP,i,250),1150,1150,1250,wang='zink',slab=(1000*(.35-UP-.25*math.hypot(*PD[i][:2])+.082*math.hypot(1,*PD[i][:2])),math.hypot(*PD[i][:2])))
def dakraam(nm,x,y,z,i,b=.62,h=.9):
    p=PD[i]; n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u); M=App.Matrix(u.x,-n.x,w.x,x*1000, u.y,-n.y,w.y,y*1000, u.z,-n.z,w.z,z*1000, 0,0,0,1); F=Vak(M,G3+'/Dakramen'); S=sbox(-b*500,-h*500,b*500,h*500); F('%s - rand'%nm,'zinkdonker',pp(ringp(S.buffer(70,join_style=2),130),-110,20)); F('%s - glas'%nm,'glaslicht',pp(S.buffer(-50,join_style=2),-92,0)); F('%s - gootstuk'%nm,'zink',pp(S.buffer(140,join_style=2).difference(S),-66,0)); F.klaar()
for k,(px,py) in enumerate(((760,955),(810,1105),(670,885),(825,457),(995,922),(1020,1005),(1070,1130))): dakraam('Dakraam %d'%(k+1),*(opdak(px,py,(5,)) if k<3 else opgoot(*((3,.62,16.6),(2,.5,16.8),(1,.86,16.8),(1,.25,16.4))[k-3])),*((.6,1.0) if k<2 else (.45,.6)))
# ---- schoorstenen [O, hoogte aangenomen] en piron
def schoor(nm,x,y,h_,b,d,z0,z1): M=rm(h_,(x,y)); z0,z1=z0*1000,z1*1000; bekl=[box(-b/2,b/2,-d/2,d/2,z0,z1)]; zet(nm+' - kern',_tr(comp(bekl),M),G3+'/Schoorstenen','bakvoeg'); [bekleed((V(*(M*V(*o))),V(*(M*V(*u)-M*V(0,0,0))),V(0,0,1),V(*(M*V(*n)-M*V(0,0,0)))),sbox(0,z0,l,z1),RW('bak'),G3+'/Schoorstenen') for o,u,n,l in(((-b/2,-d/2,0),(1,0,0),(0,-1,0),b),((b/2,-d/2,0),(0,1,0),(1,0,0),d),((b/2,d/2,0),(-1,0,0),(0,1,0),b),((-b/2,d/2,0),(0,-1,0),(-1,0,0),d))]; zet(nm+' - kap en potten',_tr(comp([box(-b/2-60,b/2+60,-d/2-60,d/2+60,z1,z1+90)]+[Part.makeCone(110,90,380,V(x_,0,z1+90)) for x_ in(np.linspace(-b/2+170,b/2-170,max(1,int(b/330))) if b>400 else (0,))]),M),G3+'/Schoorstenen','panr')
q=FL+rd*4.2+np.array([-.55,-.1]); schoor('Schoorsteen St. Joris',q[0],q[1],hk,1000,520,13.6,15.9); q=RR+(RL-RR)*.12+(FR-RR)/np.linalg.norm(FR-RR)*1.; schoor('Schoorsteen achter',q[0],q[1],hk,700,560,13.6,17.6)
top=max((q for s in ND for q in s),key=lambda q:-q[1]-(0 if q[2]>18 else 99)); zet('De Draak - spits op de nok',buis((top[0]*1000,top[1]*1000,top[2]*1000),(top[0]*1000,top[1]*1000,top[2]*1000+900),9),G3,'ijzer')
# ================================================================ 4. zij- en achterkant: hoofdvorm [B,L], achtergevel wit geschilderde baksteen [foto RCE], vensters grotendeels aangenomen
kern=pol(DR).buffer(-.55,join_style=2); voor=pol([FL,FR,FR+np.array([-ri(hk)[1],ri(hk)[0]])*1.05,FL+np.array([-ri(hk)[1],ri(hk)[0]])*1.05]); pl2=lambda P,a,b:comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,a*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(b-a)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.02])
zet('De Draak - kern',pl2(kern.difference(voor),-1.4,13.8),G4,'donker')
def wand(nm,A,B,z0,z1,ops=(),kl='wbk',rij_='wbk',d=520,u0=0,u1=None,zb=None,ruitk='vitrage'):
    """muur van A naar B (van buiten van links naar rechts) met vensters (u,z,b,h) in m; losse stenen of pleister"""
    M,L,_=vlak(A,B); u1=L if u1 is None else u1; P=sbox(u0,z0*1000,u1,z1*1000); g=[sbox((u-b/2)*1000,z*1000,(u+b/2)*1000,(z+h)*1000) for u,z,b,h in ops]; P=P.difference(uu(g)) if g else P; F=Vak(M,G4); F(nm+' - muur',{'wbk':'witbak0','zbk':'bakvoeg'}.get(rij_,kl),pp(P,0,d))
    if rij_ in STEEN: bekleed(assen(M),P if zb is None else P.intersection(sbox(-1e6,zb*1000,1e6,1e6)),RW(rij_),G4+'/'+nm)
    for u,z,b,h in ops: raam(F,nm+' vensters',u*1000,b*500,z*1000,(z+h)*1000,tus=[((z+h*.66)*1000,70)] if h>1.5 else (),roe=(),fw=52,mid=95,y=95,twee=b>.75); F(nm+' - dorpels','hardsteen',box((u-b/2-.06)*1000,(u+b/2+.06)*1000,-60,95,z*1000-70,z*1000))
    F.klaar(); return M
LE=float(np.linalg.norm(E1-FR)); L2=float(np.linalg.norm(E2-E1)); L3=float(np.linalg.norm(RR-E2)); LR=float(np.linalg.norm(RL-RR))
ra=lambda l:[(u,z,1.05,h) for u in l for z,h in((1.0,1.9),(4.0,1.9),(7.1,1.9),(10.2,1.6))]
wand('Zijgevel steeg, voor',FR,E1,-1.2,13.9,[(u,z,1.05,h) for u in(9.3,12.) for z,h in((1.0,1.9),(4.0,1.9),(7.1,1.9),(10.2,1.6))],rij_='zbk',u0=0,zb=-1.2); wand('Zijgevel steeg, midden',E1,E2,-1.2,13.9,ra((1.5,4.1)),rij_='zbk'); wand('Zijgevel steeg, achter',E2,RR,-1.3,13.9,ra((2.2,5.2,8.2,11.6)),rij_='zbk')
wand('Achtergevel',RR,RL,-1.2,13.9,[(2.1,5.6,1.25,1.9),(5.7,5.6,1.25,1.9),(2.1,8.6,1.25,1.8),(5.7,8.6,1.25,1.8),(2.1,11.4,1.1,1.5),(5.7,11.4,1.1,1.5),(2.1,1.0,1.25,2.)])
LW=float(np.linalg.norm(RL-FL)); wand('Westgevel',RL,FL,-.5,13.9,[(u,z,1.1,1.6) for u in(3.,6.8,11.5) for z in(9.4,)]+[(3.,5.9,1.1,1.7),(6.8,5.9,1.1,1.7),(17.5,9.4,1.1,1.5),(20.5,9.4,1.1,1.5)],zb=3.9,u1=(LW-.45)*1000)
for nm,A,B in(('steeg voor',FR,E1),('steeg midden',E1,E2),('steeg achter',E2,RR),('achter',RR,RL),('west',RL,FL)):
    M,L,_=vlak(A,B); F=Vak(M,G4+'/Goten'); x0=760 if nm=='steeg voor' else 0; F('Goot '+nm,'gevelwit',profiel([(0,13560),(-60,13560),(-90,13620),(-230,13640),(-230,13850),(0,13850)],x0,L-(500 if nm=='west' else 0))); F('Goot '+nm+' - zink','zink',box(x0,L-(500 if nm=='west' else 0),-250,0,13850,13880)); F('Goot '+nm+' - regenpijp','zink',buis((L-350 if nm!='west' else 500,-70,13560),(L-350 if nm!='west' else 500,-70,4300 if nm=='west' else -900),42)); F.klaar()
# ---- achterhuis van St. Joris
AP=pol([J3,J4,A4,A3]); JF=pol(SJ); zet('St. Joris - voorhuis kern',pl2(JF.buffer(-.02).difference(pol([JL,O0,O0+ri(hj+math.pi/2)*1.0,JL+ri(hj+math.pi/2)*1.0])),-.6,13.62),G4,'gevelwit'); wand('St. Joris - achterwand',J4,J3,8.4,13.75,[(2.3,10.9,2.0,1.3),(2.3,8.9,1.3,1.2)],rij_='wbk',d=60)
zet('St. Joris - tussenlid',pl2(AP,-.6,8.35),G4,'gevelwit'); zet('St. Joris - tussenlid dak',pl2(AP.buffer(.05).difference(pol(DR)),8.35,8.42),G4,'dakleer'); zet('St. Joris - tussenlid dakrand',pl2(AP.buffer(.08,join_style=2).difference(AP.buffer(-.22,join_style=2)).difference(pol(DR)).difference(JF),8.35,8.62),G4,'zink')
c=(J3+J4+A3+A4)/4-rd*2.2; F=Vak(rm(math.atan2(rd[1],rd[0])-math.pi/2,c),G4+'/Lichtkap'); F('Lichtkap - opstand','zink',box(-1500,1500,-1000,1000,8400,8650)); F('Lichtkap - glas','glaslicht',profiel([(-960,8650),(960,8650),(960,8760),(-960,9000)],-1460,1460)); F('Lichtkap - roeden','kozijnwit',*[profiel([(-1000,8640),(1000,8640),(1000,8785),(-1000,9028)],x-22,x+22) for x in np.linspace(-1478,1478,6)],box(-1500,1500,-1010,-960,8640,9035),box(-1500,1500,960,1010,8640,8790)); F.klaar()
OMB=Polygon(PLEK_['omtrek'] if 'PLEK_' in globals() else lok.K['omtrek']).buffer(0); REST=OMB.difference(pol(DR).buffer(.06)).difference(JF.buffer(.06)).difference(AP.buffer(.02)); REST=uu([g for g in getattr(REST,'geoms',[REST]) if g.area>4 and g.centroid.y>0]).buffer(-.02).buffer(.02)
gA,gB=np.array([-9.75,12.35]),np.array([-14.6,18.0]); gd_=(gB-gA)/np.linalg.norm(gB-gA); GL=float(np.linalg.norm(gB-gA)); CR=pol([gA+np.array([-gd_[1],gd_[0]])*1.35,gA-np.array([-gd_[1],gd_[0]])*1.35,gB-np.array([-gd_[1],gd_[0]])*1.35,gB+np.array([-gd_[1],gd_[0]])*1.35])
zet('Achterhuis - onderbouw',pl2(REST,-1.2,3.75),G4,'bakvoeg'); zet('Achterhuis - dakleer',pl2(REST.buffer(-.18),3.75,3.82),G4,'dakleer'); zet('Achterhuis - dakrand',pl2(REST.buffer(.03,join_style=2).difference(REST.buffer(-.2)),3.75,3.93),G4,'zink')
rc=[np.array(q) for q in shapely.geometry.polygon.orient(shapely.simplify(REST if REST.geom_type=='Polygon' else max(REST.geoms,key=lambda g:g.area),.05)).exterior.coords]
for i,(a,b) in enumerate(zip(rc,rc[1:])):
    if np.linalg.norm(b-a)>.4: M,L,_=vlak(a,b); bekleed(assen(M),sbox(0,-1200,L,3750),RW('zbk'),G4+'/Achterhuis')
# ---- verbindingsgang op het achterhuis [foto RCE, O]: zinken felsdak, houten beschot, lint van ramen
F=Vak(rm(math.atan2(gd_[1],gd_[0]),gA),G4+'/Verbindingsgang'); L=GL*1000; b=1350
F('Gang - wanden','beschot2',box(0,L,-b,b,3750,4500)); F('Gang - glas','glas',box(60,L-60,-b+50,b-50,4500,5350)); n=7
F('Gang - kozijnen','kozijnwit',*[box(L*i/n-45*(i==n),L*i/n+45*(i<n) if i else 45,-b-10,b+10,4500,5350) for i in range(n+1)],box(0,L,-b-14,b+14,4470,4530),box(0,L,-b-14,b+14,5290,5390)); F.m('Gang - beschotnaden','donker',np.concatenate([van(box(x-4,x+4,s*b-(6 if s<0 else 0),s*b+(6 if s>0 else 0),3830,4470)) for x in np.arange(120,L,140) for s in(-1,1)]))
F('Gang - felsdak','zink',pp(Polygon([(-b-220,5380),(b+220,5380),(0,6250)]),0,L).copy() if False else _tr(pp(Polygon([(-b-220,5380),(b+220,5380),(0,6250)]),-L-150,150),App.Matrix(0,-1,0,0, 1,0,0,0, 0,0,1,0, 0,0,0,1))); F('Gang - felsen','zinkdonker',*[_tr(pp(shapely.LineString([(-b-225,5385),(0,6262),(b+225,5385)]).buffer(16,cap_style=2,join_style=2),-x-10,-x+10),App.Matrix(0,-1,0,0, 1,0,0,0, 0,0,1,0, 0,0,0,1)) for x in np.arange(-140,L+150,420)]); F.klaar()
# ================================================================ 9. straat: stoep met band, keien; maaiveld uit de laserhoogte
def erf(r,st=.8):
    g=ndimage.gaussian_filter(lok.vol(lok.T)-lok.N,3.); xs=np.arange(-r,r+.01,st); X,Y=np.meshgrid(xs,xs); Z=ndimage.map_coordinates(g,[(lok.h-lok.O[1]-Y)*2-.5,(X+lok.O[0]-lok.a)*2-.5],order=1,mode='nearest'); vv=(X-O0[0])*-math.sin(hk)+(Y-O0[1])*math.cos(hk); Z=np.where(vv<4,np.minimum(Z,.0)-.13,Z-.03); w=np.clip((r-np.maximum(abs(X),abs(Y)))/6,0,1); Z=Z*w-.65*(1-w); q=np.stack([X,Y,Z],-1)*1000
    a,b,c,d=q[:-1,:-1],q[:-1,1:],q[1:,1:],q[1:,:-1]; return np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)])
mesh('Bestrating',erf(38.),G9,'keien'); S9=Vak(MD,G9)
for i in range(-9,9):
    for k in range(5): S9('Stoep - tegels','tegelstoep',box(i*1000+4+(k%2)*500,min((i+1)*1000-4+(k%2)*500,8996),-2900+k*600+4,-2900+(k+1)*600-4,-160,0))
S9('Stoep - band','hardsteen',*[box(i*1000+3,(i+1)*1000-3,-3080,-2904,-350,-4) for i in range(-9,9)]); S9('Stoep - onderlaag','voeg',box(-9000,9000,-2900,100,-300,-12)); S9.klaar()
# ================================================================ bekleding wegschrijven
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
print('driehoeken',sum(len(t) for t in MES.values())); opslaan()
