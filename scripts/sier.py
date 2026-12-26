"""Sierwerk voor Hotel De Draak: bladeren, consoles, letters, hekjes en de vergulde draak. Wordt met exec ingelezen na vrij.py. Gevelassen in mm: x naar rechts, -y naar de straat, z omhoog."""
def blad(p,a,L,w,h,til=0.):
    """gewelfd blad in het gevelvlak: voet p=(x,z), richting a (rad); driehoeken"""
    c,s=math.cos(a),math.sin(a); f=lambda u,v,y:(p[0]+u*c-v*s,-y-til,p[1]+u*s+v*c); m=[(0,0),(.10,.24),(.27,.43),(.48,.5),(.68,.42),(.87,.21),(1,0)]; t=[]; q=[f(L*u,w*v,h*.25) for u,v in m]; r=[f(L*u,-w*v,h*.25) for u,v in m]; n=[f(L*u,0,h*(.5+.9*math.sin(math.pi*u))) for u,_ in m]
    for i in range(6): t+=[(q[i+1],q[i],n[i]),(q[i+1],n[i],n[i+1]),(r[i],r[i+1],n[i]),(r[i+1],n[i+1],n[i])]
    lo=[(x,til*0+12,z) for x,_,z in q]; lr=[(x,12,z) for x,_,z in r]
    for i in range(6): t+=[(q[i],q[i+1],lo[i+1]),(q[i],lo[i+1],lo[i]),(r[i+1],r[i],lr[i]),(r[i+1],lr[i],lr[i+1])]
    return t
def bolk(c,r,k=(1,1,1),n=12,m=8):
    u=np.linspace(0,2*np.pi,n+1); v=np.linspace(-np.pi/2,np.pi/2,m+1); P=lambda a,b:(c[0]+r*k[0]*math.cos(b)*math.cos(a),c[1]+r*k[1]*math.cos(b)*math.sin(a),c[2]+r*k[2]*math.sin(b)); t=[]
    for i in range(n):
        for j in range(m): t+=[(P(u[i],v[j]),P(u[i+1],v[j]),P(u[i+1],v[j+1])),(P(u[i],v[j]),P(u[i+1],v[j+1]),P(u[i],v[j+1]))]
    return t
def spm(t): return [tuple((-x,y,z) for x,y,z in q[::-1]) for q in t]
def sch_(t,dx=0,dy=0,dz=0): return [tuple((x+dx,y+dy,z+dz) for x,y,z in q) for q in t]
def twijg(p0,a0,L,krom,n,bl,bw,h,zaad=1):
    """gebogen tak met onregelmatige bladen en besjes, elk blad net anders"""
    g=np.random.default_rng(zaad); t=[]; x,z=p0; a=a0; st=L/n
    for i in range(n):
        k=1-.45*i/n
        for e in(-1,1): t+=blad((x,z),a+e*(.62+g.uniform(-.14,.14)),bl*k*g.uniform(.86,1.12),bw*k*g.uniform(.9,1.1),h*g.uniform(.8,1.15),6*((i+(e>0))%3))
        if i%2: t+=bolk((x+20*math.sin(a),-h*.6,z-20*math.cos(a)),bw*.19*k,n=8,m=5)
        nx,nz=x+st*math.cos(a),z+st*math.sin(a); t+=blad((x,z),a,st*1.15,bw*.32,h*.7); x,z=nx,nz; a+=krom/n
    return t+blad((x,z),a,bl*.8,bw*.8,h)
def rol(P,r,dicht=False,n=8,vn=None):                                   # ronde staaf langs een kromme (mm)
    P=np.array(P,float); P=P[np.r_[True,np.linalg.norm(np.diff(P,axis=0),axis=1)>1e-3]]; return veeg(P,[(r*math.cos(t),r*math.sin(t)) for t in np.arange(n)*2*math.pi/n],vn=vn,dicht=dicht)
# ---------------------------------------------------------------- vergulde letters: ronde staven, zoals op de foto [F]
def letter(c,b,h,w=74):
    x0,x1,m=w/2,b-w/2,b/2; y0,y1=w/2,h-w/2; L=shapely.LineString; r=min(m-w/2,h*.28)
    boog_=lambda cx,cy,rx,ry,a,e,n=22:[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(math.radians(a),math.radians(e),n)]
    S={'H':[[(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)],[(x0,h*.52),(x1,h*.52)]],'O':[boog_(m,h-w/2-r,r,r,0,180)+boog_(m,w/2+r,r,r,180,360)+[(x1,h-w/2-r)]],'T':[[(x0-8,y1),(x1+8,y1)],[(m,y1),(m,y0)]],
       'E':[[(x1,y1),(x0,y1),(x0,y0),(x1,y0)],[(x0,h*.52),(x1-26,h*.52)]],'L':[[(x0,y1),(x0,y0),(x1,y0)]],'D':[[(x0,y0),(x0,y1)]+boog_(m,h-w/2-r,x1-m,r,90,0)+boog_(m,w/2+r,x1-m,r,0,-90)+[(x0,y0)]],
       'R':[[(x0,y0),(x0,y1)]+boog_(m,h*.755-w*.15,x1-m,h*.245-w*.35,90,-90)+[(x0,h*.51-w*.0+w*.2)],[(m*1.05,h*.51+w*.2),(x1,y0)]],'A':[[(x0-4,y0),(m,y1),(x1+4,y0)],[(x0+b*.14,h*.29),(x1-b*.14,h*.29)]],'K':[[(x0,y0),(x0,y1)],[(x1,y1),(x0,h*.40)],[(x0+b*.24,h*.56),(x1,y0)]]}[c]
    return [L(q) for q in S]
def woord(t,pl,h,z,w=74):                                         # pl = [(x links, breedte)]
    r=[]; st=7.; R_=w/2
    for c,(x,b) in zip(t,pl):                                              # half ronde staven met rechte koppen, als doorlopend oppervlak
        P=uu([q.buffer(R_,cap_style=2,join_style=2 if c not in'ODR' else 1) for q in letter(c,b,h,w)]); x0,z0,x1,z1=P.bounds; X=np.arange(x0-14,x1+15,st); Y=np.arange(-R_*.95-52-14,14,st); Z=np.arange(z0-14,z1+15,st)
        gx,gz=np.meshgrid(X,Z,indexing='ij'); q=shapely.points(gx,gz); d=shapely.distance(P.boundary,q); s_=np.where(shapely.contains_xy(P,gx,gz),-d,d); u=np.clip(-s_,0,R_); hg=52+.95*np.sqrt(np.maximum(R_**2-(R_-u)**2,0))
        F=np.maximum(np.maximum(s_[:,None,:],(-Y)[None,:,None]-hg[:,None,:]),Y[None,:,None]); T=huid(F,np.array([X[0],Y[0],Z[0]]),st); r+=list(T+np.array([x,0,z]))
    return r
# ---------------------------------------------------------------- hekjes voor de vensters van De Draak [F]: 3 waaiers met vergulde bloemen, C-krullen, bovenrand van kleine krullen
def spiraal(x,z,r,a0,n,s=1,k=.86): return [(x+r*(1-k*t)*math.cos(math.radians(a0)+s*t*n*2*math.pi),z+r*(1-k*t)*math.sin(math.radians(a0)+s*t*n*2*math.pi)) for t in np.linspace(0,1,int(18*n)+4)]
def hek_draak(B=1400,H=715):
    zw=[];gd=[]; y=-6; b=B/2-55; Y=lambda q:vlk(q,y)
    for z,h_,d in((H-14,14,24),(H-150,7,10),(26,9,14)): zw.append(van(box(-B/2 if z>H-20 else -b,B/2 if z>H-20 else b,y-d/2,y+d/2,z-h_,z+h_)))
    for x in(-b,b): zw.append(van(box(x-10,x+10,y-10,y+10,20,H-20)))
    for s in(-1,1): zw.append(van(box(min(s*b,s*B/2),max(s*b,s*B/2),y-7,y+7,H*.47,H*.47+16)))      # muurankers
    n=3; st=2*b/n; zt=H-157
    for i in range(1,n): zw.append(van(box(-b+st*i-7,-b+st*i+7,y-7,y+7,26,zt)))
    for i in range(n):
        c=-b+st*(i+.5)
        zw.append(rol(Y([(c-st/2+12,zt*.62)]+boogl(c,zt*.62,st/2-12,zt*.34,180,0,18)+[(c+st/2-12,zt*.62)]),5.5))                                  # boog
        for s in(-1,1):
            zw.append(rol(Y(bez((c+s*(st/2-14),zt*.60),(c+s*(st/2-20),zt*.40),(c+s*st*.10,zt*.40),(c+s*8,34),n=14)),5.5))              # zijden van de lier
            zw.append(rol(Y(spiraal(c+s*st*.30,108,74,90 if s>0 else 90,1.5,-s)),5)); zw.append(rol(Y(spiraal(c+s*st*.35,246,44,-90,1.2,s)),4.5)); zw.append(rol(Y(spiraal(c+s*st*.40,zt*.80,26,200 if s<0 else -20,1.2,s)),4))
            gd.append(rol(Y([(c+s*8,zt*.44),(c+s*46,zt*.43),(c+s*76,zt*.50),(c+s*84,zt*.58)]),6)); gd.append(np.array(bolk((c+s*85,y,zt*.60),12,n=8,m=6)))
        for a in(-58,-30,0,30,58):                                         # waaier van vergulde kelkjes
            L=170 if a else 185; e=(c+L*math.sin(math.radians(a)),zt*.50+L*math.cos(math.radians(a))*.98); m_=(c+L*.55*math.sin(math.radians(a*.72)),zt*.50+L*.55*math.cos(math.radians(a*.72))); gd.append(rol(Y(bez((c,zt*.50),m_,e,n=7)),4.2)); gd.append(np.array(bolk((e[0],y,e[1]),11,(1,1,1.25),n=8,m=6)))
        gd.append(lat((3,-26),(17,-20),(21,-4),(13,10),(19,20),(8,32),(1,34),n=10,o=(c,y,zt*.47))); gd.append(np.array([q for a in(1.571,.95,2.19) for q in sch_(blad((c,58),a,86,30,12),0,y-4)]))
        zw.append(rol(Y([(c,110),(c,zt*.42)]),4.5))
    m=5; s5=2*b/m
    for i in range(m):                                                  # bovenrand
        c=-b+s5*(i+.5)
        for s in(-1,1): zw.append(rol(Y(spiraal(c+s*s5*.20,H-92,40,90,1.35,-s)),4.5)); zw.append(rol(Y(bez((c+s*s5*.20,H-52),(c+s*s5*.47,H-36),(c+s*s5*.47,H-138),n=9)),4.5))
        zw.append(np.array(bolk((c,y,H-92),12,n=8,m=6)))
    return np.concatenate(zw),np.concatenate(gd)
# hekjes van Sint-Joris [F]: vierpassen met krullen; balkonhek = 1 rij hoger
def hek_joris(B,H,n,rand=True):
    zw=[];gd=[]; y=0; Y=lambda q:vlk(q,y); st=B/n
    for z,h_ in((H-9,9),(H-48,5),(16,7)): zw.append(van(box(-B/2,B/2,y-9,y+9,z-h_,z+h_)))
    for x in(-B/2+7,B/2-7): zw.append(van(box(x-7,x+7,y-7,y+7,0,H)))
    h=H-70; zm=16+h/2
    for i in range(n):
        c=-B/2+st*(i+.5)
        for sx in(-1,1):
            for sz in(-1,1):                                             # vierpas
                k=bez((c+sx*(st/2-3),zm),(c+sx*(st/2-3),zm+sz*h*.26),(c+sx*st*.27,zm+sz*h*.20),n=9)+0; k2=bez((c+sx*st*.27,zm+sz*h*.20),(c+sx*st*.24,zm+sz*h*.47),(c,zm+sz*h*.47),n=9); zw.append(rol(Y(np.concatenate([k,k2[1:]])),5.5))
            zw.append(rol(Y(spiraal(c+sx*(st*.5-h*.17),zm+h*.33,h*.13,90,1.4,sx)),4.5)); zw.append(rol(Y([(c+sx*(st*.5-h*.17),zm+h*.46),(c+sx*st*.12,zm+h*.47)]),4.5))
            gd.append(rol(Y(np.concatenate([bez((c,22),(c+sx*6,zm-h*.10),(c+sx*h*.13,zm-h*.06),n=8),np.array(spiraal(c+sx*h*.13,zm-h*.15,h*.09,90,1.3,-sx))[1:]])),4.5)); gd.append(rol(Y(np.concatenate([bez((c,22),(c+sx*h*.06,zm-h*.36),(c+sx*h*.15,zm-h*.27),n=7),np.array(spiraal(c+sx*h*.15,zm-h*.34,h*.07,90,1.2,-sx))[1:]])),4))
        gd.append(np.array(sch_(blad((c,zm-h*.16),math.pi/2,h*.24,22,9),0,-3))); zw.append(np.array(bolk((c,y,zm+h*.47),9,n=8,m=5)))
        if i<n-1: zw.append(rol(Y(boogl(c+st/2,H-28,14,14,0,360,14)),4,True))
    return np.concatenate(zw),np.concatenate(gd)
# ---------------------------------------------------------------- consoles
def acanthus(b,h,d):                                                 # console 2e verdieping: voluut boven, blad eronder [F]; bovenkant z=0
    q=[profiel([(0,0),(-d,0),(-d*1.02,-h*.10),(-d*.92,-h*.22),(-d*.62,-h*.34),(-d*.55,-h*.5),(-d*.62,-h*.64),(-d*.5,-h*.8),(-d*.42,-h*.84),(0,-h*.84)],-b*.42,b*.42),box(-b*.6,b*.6,-d*1.12,0,0,h*.07),box(-b*.56,b*.56,-d*.62,0,-h*.90,-h*.84),box(-b*.62,b*.62,-d*.74,0,-h,-h*.90)]
    t=[van(comp(q))]
    for s in(-1,1): t.append(rol([(s*b*.30+p,-d*1.02-4,-h*.15+z) for p,z in spiraal(0,0,h*.10,90,1.4,-s)],b*.045)); t.append(rol([(s*b*.42,-d*.5+p,-h*.15+z) for p,z in spiraal(0,0,h*.11,180,1.5,1)],b*.05))
    f=[(-.36,.50,1.95,.30),(.36,.50,1.19,.30),(-.2,.62,1.75,.34),(.2,.62,1.39,.34),(0,.74,1.571,.42),(-.3,.78,2.2,.2),(.3,.78,.94,.2)]
    for x,z,a,L in f: t.append(np.array(sch_(blad((x*b,-h*z),a-math.pi if False else -a+math.pi*0 if False else a,h*L,b*.34,d*.30),0,-d*.52)))
    for k in range(3): t.append(np.array(bolk((0,-d*.98+d*.13*k,-h*(.12+.085*k)),b*.10,n=8,m=6)))
    return np.concatenate(t)
def leeuw(b,h,d):
    """grote kroonlijstconsole [F]: leeuwenkop onder een schelp, ring in de bek, lijf met bladen, twee vergulde druppels; bovenkant z=0"""
    q=[profiel([(0,0),(-d,0),(-d,-h*.09),(-d*.90,-h*.16),(-d*.80,-h*.28),(-d*.62,-h*.40),(-d*.42,-h*.52),(-d*.36,-h*.66),(-d*.42,-h*.76),(-d*.42,-h*.86),(0,-h*.86)],-b*.36,b*.36),box(-b*.56,b*.56,-d*1.08,0,-h*.035,0),box(-b*.5,b*.5,-d*1.03,0,-h*.075,-h*.035),box(-b*.5,b*.5,-d*.56,0,-h*.80,-h*.765),box(-b*.5,b*.5,-d*.56,0,-h*.90,-h*.865)]
    t=[van(comp(q))]; zk=-h*.215; yk=-d*.93; e=b*.40
    kop=klei([('b',(0,yk,zk),(e*.95,e*.8,e*1.05)),('b',(0,yk-e*.72,zk-e*.32),(e*.52,e*.45,e*.36)),('b',(0,yk-e*1.05,zk-e*.12),(e*.27,e*.2,e*.18)),('b',(-e*.42,yk-e*.70,zk+e*.30),(e*.34,e*.25,e*.16)),('b',(e*.42,yk-e*.70,zk+e*.30),(e*.34,e*.25,e*.16)),('b',(-e*.45,yk-e*.55,zk-e*.25),(e*.35,e*.34,e*.3)),('b',(e*.45,yk-e*.55,zk-e*.25),(e*.35,e*.34,e*.3)),('b',(0,yk-e*.62,zk-e*.78),(e*.36,e*.3,e*.22)),('b',(-e*.4,yk-e*.86,zk+e*.10),(e*.12,e*.12,e*.09),0,0,'gat') if False else ('b',(0,yk-e*.8,zk+e*.12),(e*.17,e*.24,e*.42))],e*.085,e*.12)
    t.append(kop)
    for i in range(15):                                                  # manen, elke lok anders
        a=math.radians(-60+300*i/14); r=e*(.95+.08*(i%2)); p=(r*math.cos(a),yk+e*.05,zk+r*math.sin(a)*1.05); u=(math.cos(a+.25*(-1)**i),0,math.sin(a+.25*(-1)**i)); t.append(klei([('k',p,(p[0]+u[0]*e*.42,p[1]+e*.05,p[2]+u[2]*e*.5),e*.24,e*.07)],e*.11,e*.06))
    for i in range(7): a=math.radians(20+140*i/6); t.append(np.array(sch_(blad((0,-h*.105),a,h*.10,b*.17,d*.10),0,-d*.98)))                  # schelp erboven
    t.append(rol([(e*.62*math.cos(x),yk-e*.80-e*.1*math.sin(x),zk-e*1.25+e*.62*math.sin(x)) for x in np.arange(20)*2*math.pi/20],e*.10,True))
    for i,(z,w) in enumerate(((.47,.62),(.55,.55),(.63,.46))):
        for s in(-1,1): t.append(np.array(sch_(blad((0,-h*z),-math.pi/2+s*.55,h*.13,b*.30*w/.5,d*.16),0,-d*(.44-.04*i))))
    t.append(rol([(0,-d*.50,-h*.42),(0,-d*.46,-h*.52),(0,-d*.42,-h*.64),(0,-d*.46,-h*.75)],b*.07))
    for x in(-.28,-.14,0,.14,.28): t.append(np.array(sch_(blad((x*b,-h*.905),-math.pi/2+x*1.5,h*.10,b*.20,d*.16),0,-d*.30)))
    g=np.concatenate([np.array(bolk((s*b*.21,-d*.50,-h*.833),b*.13,(1,.9,1))) for s in(-1,1)]); return np.concatenate(t),g
def voluut(b,h,d):
    """balkonconsole Sint-Joris [F]: grote S-voluut met parelrij, gegroefd onderstuk en schelpvoet; bovenkant z=0"""
    p=[(0,0),(-d,0),(-d*1.05,-h*.08),(-d*1.03,-h*.20),(-d*.90,-h*.31),(-d*.66,-h*.40),(-d*.50,-h*.45),(-d*.42,-h*.52),(-d*.36,-h*.70),(-d*.33,-h*.84),(-d*.30,-h*.88),(0,-h*.88)]
    t=[van(comp([profiel(p,-b*.40,b*.40),box(-b*.5,b*.5,-d*.55,0,-h*.475,-h*.45),box(-b*.46,b*.46,-d*.42,0,-h*.885,-h*.855)]+[box(x*b-b*.045,x*b+b*.045,-d*(.41)-6,-d*.2,-h*.84,-h*.49) for x in(-.28,-.14,0,.14,.28)]))]
    for s in(-1,1):
        t.append(rol([(s*b*.41,-d*.62+u,-h*.19+z) for u,z in spiraal(0,0,h*.155,180,1.9,1)],b*.055)); t.append(rol([(s*b*.41,-d*.40+u,-h*.415+z) for u,z in spiraal(0,0,h*.065,180,1.4,1)],b*.045)); t.append(van(Part.makeCylinder(h*.03,b*.1,V(s*b*.41-b*.05,-d*.62,-h*.19),V(1,0,0))))
        t.append(rol([(s*b*.30,y-5,z) for y,z in p[1:7]],b*.05))
    for i in range(11): k=i/10; j=1+k*5; a,f=int(j) if j<6 else 5,j-int(j) if j<6 else 1.; y=p[a][0]+(p[a+1][0]-p[a][0])*f; z=p[a][1]+(p[a+1][1]-p[a][1])*f; t.append(np.array(bolk((0,y-4,z),b*(.115-.045*k),n=8,m=6)))
    for i in range(7): a=math.radians(-160+140*i/6); t.append(np.array(sch_(blad((0,-h*.875),a,h*.115,b*.26,d*.20),0,-d*.20)))
    t.append(np.array(bolk((0,-d*.26,-h*.90),b*.2,n=10,m=7))); return np.concatenate(t)
def cartouche(r=105):                                                # schelpkader rond de vergulde bol + ranken [F]
    t=[]; g=np.random.default_rng(7)
    for i in range(9): a=math.radians(20+140*i/8); t+=blad((r*.55*math.cos(a),r*.55*math.sin(a)),a,r*.95,r*.42,30,6*(i%2))
    for s in(-1,1):
        t+=list(rol(vlk(spiraal(s*r*.95,-r*.35,r*.42,90,1.4,-s),-16),11)); t+=list(rol(vlk([(s*r*.4,r*1.0),(s*r*.95,r*.55),(s*r*.95,0),(s*r*.55,-r*.62),(0,-r*.95)],-18),13))
        u=twijg((r*1.0,-r*.25),-.10,430,-.35,6,112,46,26,3+s)+twijg((r*.8,-r*.1),.25,260,-.9,4,92,40,22,9+s)+twijg((r*.7,-r*.6),-.55,240,.7,4,86,38,20,14+s); t+=u if s>0 else spm(u)
    return np.array(t),np.array(bolk((0,-22,-4),r*.56,(1,.75,1.15),n=20,m=12))
def slinger(b,h,zaad=1):                                             # gipsen guirlande op de witte panelen van Sint-Joris [F]
    g=np.random.default_rng(zaad); t=[]; P=[(x*b/2,h*(.32-.62*(1-x*x))) for x in np.linspace(-1,1,17)]
    for i,(x,z) in enumerate(P): 
        for k in range(3): a=g.uniform(0,6.28); t+=blad((x+g.uniform(-9,9),z+g.uniform(-9,9)),a,g.uniform(40,62),g.uniform(20,28),14,4*(k%2))
        if i%2: t+=bolk((x,-12,z),13,n=8,m=5)
    for s in(-1,1): t+=list(rol(vlk([(s*b/2,h*.30),(s*b*.54,h*.44),(s*b*.60,h*.30),(s*b*.57,h*.02),(s*b*.62,-h*.18)],-10),6))+twijg((s*b*.5,h*.34),math.pi/2+s*.5,60,-s*1.,2,44,20,12,zaad+4)
    return np.array(t)
def friesrank(b,zaad=1):                                             # liggend ornament op het groene fries van Sint-Joris [F]
    t=list(rol(vlk(boogl(0,0,b*.20,34,0,360,28),-10),7,True))+bolk((0,-14,0),26,(1.5,.7,.8))
    for s in(-1,1): u=twijg((b*.18,-4),.25,b*.36,-.9,4,58,24,14,zaad)+list(rol(vlk([(b*.2,0),(b*.34,-22),(b*.46,4),(b*.52,30)],-8),5)); t+=u if s>0 else spm(u)
    for a in(.6,1.1,1.571,2.04,2.54): t+=blad((0,26),a,52,22,12)
    return np.array(t)
# ---------------------------------------------------------------- de vergulde draak op het portiek [F], ca. 1,45 m; kijkt naar rechts, poot geheven
def draak(st=6.):
    """zittende draak; lokaal: z=0 onderkant poten, +x = kijkrichting, -y = naar de straat"""
    A_=lambda *p:np.array(p,float); K=[]
    romp=[(30,0,150,172),(58,0,270,176),(80,-4,400,166),(82,-6,520,148),(62,-6,640,132),(26,-6,745,108),(-8,-6,845,90),(-34,-6,935,78),(-44,-6,1015,70),(-30,-6,1085,64),(6,-6,1130,60)]     # rug, borst en hals
    for p,q in zip(romp,romp[1:]): K.append(('k',p[:3],q[:3],p[3],q[3]))
    K+=[('b',(-30,0,190),(180,170,170)),('b',(-95,-100,215),(112,70,165)),('b',(-95,100,215),(112,70,165))]                         # romp en dijen
    for s in(-1,1):
        K+=[('k',(-112,s*122,150),(-52,s*140,50),62,38),('k',(-60,s*142,34),(70,s*158,24),34,26)]                               # achterpoten
        K+=[('k',(75,s*158,24),(118,s*(158+f),14),20,9) for f in(-34,0,34)]
        K.append(('k',(40,s*110,610),(60,s*120,560),74,60))
    K+=[('k',(60,-125,600),(140,-178,430),62,42),('k',(140,-178,430),(128,-182,235),42,29),('k',(128,-182,235),(138,-184,60),29,28),('k',(138,-184,46),(182,-190,26),32,25)]+[('k',(178,-190,26),(236,-190+f,12),20,8) for f in(-36,0,36)]   # steunpoot
    K+=[('k',(60,112,600),(178,140,520),56,38),('k',(178,140,520),(268,140,640),36,27),('k',(268,140,640),(300,138,745),27,24),('k',(300,138,745),(318,136,790),30,26)]+[('k',(318,136,790),q,17,7) for q in((392,112,822),(400,140,790),(372,168,836),(262,128,838))]     # geheven poot
    # kop: snuit schuin omhoog, open bek
    K+=[('b',(22,-6,1158),(78,58,54)),('k',(40,-6,1172),(150,-6,1205),50,30),('k',(150,-6,1205),(196,-6,1226),30,22),('b',(196,-6,1236),(24,26,17)),('k',(40,-6,1122),(138,-6,1112),30,17),('k',(138,-6,1112),(176,-6,1122),17,10)]
    for s in(-1,1): K+=[('b',(62,-6+s*36,1202),(28,17,15)),('k',(-20,-6+s*42,1180),(-122,-6+s*66,1196),25,5),('k',(-26,-6+s*46,1150),(-96,-6+s*64,1138),19,4)]
    T=[klei(K,st,34)]
    v=T[0]
    # staart langs de rug omhoog, met pijlpunt
    sp=np.array([(-110,40,130),(-205,55,95),(-262,60,190),(-232,46,420),(-186,30,640),(-196,20,860),(-172,14,1080),(-196,10,1240),(-172,8,1330)],float); from scipy.interpolate import splprep,splev
    tc,_=splprep(sp.T,s=0); q=np.array(splev(np.linspace(0,1,60),tc)).T; T.append(veeg(q,[(math.cos(a),math.sin(a)) for a in np.arange(14)*math.pi/7],schaal=np.array([62*(1-i/59)**.9+13 for i in range(60)])))
    e=q[-1]; T.append(np.array(sch_([tuple((x,y*1.,z) for x,y,z in t) for t in blad((e[0]+8,e[2]-20),1.15,185,84,26)]+[tuple((x,-y,z) for x,y,z in t[::-1]) for t in blad((e[0]+8,e[2]-20),1.15,185,84,26)],0,e[1])))
    # rugkam en stekels
    rug=[(p[0]-p[3]*.93,p[2]) for p in romp[1:]]
    for i in range(len(rug)-1):
        for k in range(3): u=(i+k/3)/(len(rug)-1); a,b=rug[i],rug[i+1]; x,z=a[0]+(b[0]-a[0])*k/3,a[1]+(b[1]-a[1])*k/3; h=52-26*u; T.append(klei([('k',(x+14,-5,z),(x-h,-5,z+h*.55),h*.33,4)],5,4))
    # buikschilden: dwarse ribbels aan de voorkant
    for i in range(20):
        u=i/19*8.6; j=min(int(u),len(romp)-2); f=u-j; c=A_(*romp[j][:3])*(1-f)+A_(*romp[j+1][:3])*f; r=romp[j][3]*(1-f)+romp[j+1][3]*f; T.append(rol([(c[0]+(r+3)*math.cos(a),c[1]+(r+3)*math.sin(a),c[2]-r*.10*math.cos(a)*1.2+r*.12) for a in np.linspace(-.95,.95,13)],max(r*.085,6)))
    # schubben op flanken, hals en dijen
    n0=0; g=np.random.default_rng(4)
    from scipy.spatial import cKDTree
    c=v.mean(1); nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; kd=cKDTree(c)
    for i in range(26):
        u=i/25*9.4; j=min(int(u),len(romp)-2); f=u-j; q0=A_(*romp[j][:3])*(1-f)+A_(*romp[j+1][:3])*f; r=romp[j][3]*(1-f)+romp[j+1][3]*f; m=max(8,int(r*4.0/46))
        for k in range(m):
            a=math.radians(62+236*(k+.5*(i%2))/m); d=A_(math.cos(a),math.sin(a),0); _,ix=kd.query(q0+d*r*1.05); p,w=c[ix],nn[ix]
            if p[2]<175 or w[2]>.8 or abs(np.linalg.norm(p-q0)-r)>r*.45: continue
            t_=A_(0,0,1)-w*w[2]; t_/=np.linalg.norm(t_)+1e-9; z_=np.cross(w,t_); s=26+r*.07; Q=lambda x,y,h:p+z_*x*s+t_*y*s+w*h; o=[Q(-.55,.45,1),Q(.55,.45,1),Q(.62,-.1,7),Q(0,-.75,13),Q(-.62,-.1,7)]; m_=Q(0,-.05,13)
            T.append(np.array([(o[k_],m_,o[(k_+1)%5]) for k_ in range(5)])[:,::-1]); T.append(np.array([(o[k_],o[(k_+1)%5],Q(0,-.1,-3)) for k_ in range(5)])[:,::-1])
    # vleugels: vingers met gewelfde huid ertussen, geschulpte rand
    def vleugel(s):
        o=A_(-62,s*70,640); el=A_(-95,s*225,960); pt=A_(-110,s*372,1215); E=[pt,A_(-160,s*508,1080),A_(-185,s*560,905),A_(-180,s*528,725),A_(-150,s*425,585),A_(-100,s*235,500)]; q=[rol([o,(o+el)/2+A_(-8,s*6,10),el],24,n=10),rol([el,(el+pt)/2+A_(-4,0,16),pt],17,n=10)]; hs=[pt,el,el,(el*.8+o*.2),(el*.45+o*.55),o]
        for a,b in zip(hs[1:],E[1:]): q.append(np.concatenate([rol([a+(b-a)*t+A_(0,s*22*math.sin(math.pi*t),16*math.sin(math.pi*t)),a+(b-a)*(t+.25)+A_(0,s*22*math.sin(math.pi*(t+.25)),16*math.sin(math.pi*(t+.25)))],13*(1-t)+4,n=8) for t in(0,.25,.5,.75)])); q.append(klei([('k',b,b+(b-a)/np.linalg.norm(b-a)*34,8,2)],4,2))
        for i in range(5):
            a0,b0,a1,b1=hs[i],E[i],hs[i+1],E[i+1]; n,m=9,9; G=np.zeros((n,m,3))
            for x in range(n):
                f=x/(n-1)
                for y in range(m):
                    t=y/(m-1)*(1-.20*math.sin(math.pi*f)); p0=a0+(b0-a0)*t+A_(0,s*22,16)*math.sin(math.pi*t); p1=a1+(b1-a1)*t+A_(0,s*22,16)*math.sin(math.pi*t); G[x,y]=p0*(1-f)+p1*f-A_(0,s*30,0)*math.sin(math.pi*f)*(.3+.7*t)
            for off,om in((0,False),(5,True)):
                H_=G+A_(0,off,0); a,b,c_,d=H_[:-1,:-1],H_[1:,:-1],H_[1:,1:],H_[:-1,1:]; w=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]); q.append(w if om else w[:,::-1])
        return np.concatenate(q)
    T+=[vleugel(-1),vleugel(1)]
    # klauwen, neusgaten en schub-kragen langs de kaak
    for s in(-1,1): T.append(klei([('b',(204,-6+s*13,1250),(8,6,6))],3,2))
    wit=[]
    for s in(-1,1):
        for i in range(7): x=78+i*17; wit.append(klei([('k',(x,-6+s*(27-i*2.2),1176+i*4.6),(x+3,-6+s*(26-i*2.2),1154+i*4.6),6.5,1.5)],2.4,1)); wit.append(klei([('k',(x-8,-6+s*(21-i*1.8),1128-i*1.4),(x-6,-6+s*(21-i*1.8),1148-i*1.),5.5,1.5)],2.4,1))
    tong=rol([(60,-6,1140),(120,-6,1144),(180,-6,1152),(215,-6,1146)],8); ogen=np.concatenate([np.array(bolk((72,-6+s*50,1198),9)) for s in(-1,1)])
    return np.concatenate(T),np.concatenate(wit),np.concatenate([tong,ogen])
