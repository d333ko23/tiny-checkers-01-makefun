import json,os,urllib.request as u
def post(p,b):return json.load(u.urlopen(u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
M=0xFFFFFFFF;bl=int.bit_length
NB=[];LS=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r%2);nb=[];ls=[]
 for dr,df in ((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   nb.append(1<<(r2*4+((f2-(r2%2))//2)));r3,f3=r+2*dr,f+2*df
   ls.append(r3*4+((f3-(r3%2))//2) if 0<=r3<8 and 0<=f3<8 else -1)
  else:nb.append(0);ls.append(-1)
 NB.append(nb);LS.append(ls)
ZB=[[hash((p,i)) for i in range(32)] for p in range(4)];ZT=ZB[0][1]
_v=[int.from_bytes(_W[j:j+2],'little',signed=True) for j in range(0,258,2)];PV=[_v[p*32:p*32+32] for p in range(4)];TP=_v[128]

def dm(sq,cur,occ,foe,cap,fwd,cm,mv,path):
 for d in fwd:
  mb=NB[cur][d]&foe;land=LS[cur][d]
  if mb and land>=0 and not occ>>land&1:
   lb=1<<land;nc=cap|mb;b=len(mv)
   if not lb&cm:dm(sq,land,(occ^(1<<cur)^mb)|lb,foe^mb,nc,fwd,cm,mv,path+(land,))
   if len(mv)==b:mv.append((sq|land<<5|nc<<10|((1<<42) if lb&cm else 0),path+(land,)))
def gm(st):
 t=st[4];men,kings=st[t*2],st[t*2+1];fwd,cm=((0,1),0xF0000000) if t==0 else ((2,3),15)
 occ=sum(st[:4]);foe=occ^(men|kings);mv=[];PRS=((men,fwd,cm),(kings,(0,1,2,3),0))
 for pcs,fw,cmm in PRS:
  p=pcs
  while p:
   l=p&-p;sq=bl(l)-1;p^=l;dm(sq,sq,occ,foe,0,fw,cmm,mv,(sq,))
 if mv:return mv
 empty=~occ&M
 for pcs,fw,cmm in PRS:
  p=pcs
  while p:
   l=p&-p;sq=bl(l)-1;p^=l
   for d in fw:
    lb=NB[sq][d]&empty
    if lb:tsq=bl(lb)-1;mv.append((sq|tsq<<5|((1<<42) if lb&cmm else 0),(sq,tsq)))
 return mv
def ap(st,m):
 t,nc,sc,h=st[4:]
 s0=m&31;s1=m>>5&31;cap=m>>10&M;src=1<<s0;dst=1<<s1;B=list(st[:4])
 p=t*2+(B[t*2]&src==0);q=p+(m>>42)
 B[p]^=src;B[q]|=dst;sc+=PV[q][s1]-PV[p][s0];h^=ZB[p][s0]^ZB[q][s1]
 for fp in (2-t*2,3-t*2):
  c=cap&B[fp]
  while c:
   l=c&-c;i=bl(l)-1;sc-=PV[fp][i];h^=ZB[fp][i];c^=l
  B[fp]&=~cap
 return (*B,1-t,0 if cap else nc+1,sc,h^ZT)
MT=99999;TT={};ND=[0];BG=[0];BMV=[0]
def sr(st,depth,al,be,ply):
 ND[0]+=1
 if ND[0]>BG[0]:raise StopIteration
 if st[5]>=40:return 0
 if depth<=0:
  moves=gm(st)
  if not moves:return ply-MT
  if not moves[0][0]>>10&M:return (st[6] if st[4]==0 else -st[6])+TP
 else:
  ed,esc,tmv=TT.get(st[7],(0,0,-1))
  if ed>=depth:return esc
  moves=gm(st)
  if not moves:return ply-MT
  moves.sort(key=lambda x:(x[0]!=tmv,-(x[0]>>10).bit_count()))
 best=-MT;bmv=moves[0][0]
 for i,(m,pth) in enumerate(moves):
  ns=ap(st,m)
  if i==0:sc=-sr(ns,depth-1,-be,-al,ply+1)
  else:
   sc=-sr(ns,depth-1,-al-1,-al,ply+1)
   if al<sc<be:sc=-sr(ns,depth-1,-be,-al,ply+1)
  if sc>best:
   best=sc;bmv=m
   if ply==0:BMV[0]=(m,pth)
  if sc>al:al=sc
  if al>=be:break
 TT[st[7]]=(depth,best,bmv)
 return best
BUD=[x*650 for x in b'\x02\x02\x03\x04\x06\x09\x0c\x0e\x10\x13\x11\x16']
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 budget=BUD[min(g.get("level",6),11)]
 while g["status"]=="your_move":
  q=g["position"].split();s=q[0];f=lambda c:sum(1<<i for i,x in enumerate(s) if x==c)
  st=(f('b'),f('B'),f('w'),f('W'),q[1]=='w',int(q[2]));legal=g["legal_moves"]
  n=sum(st[:4]).bit_count();BG[0]=int(budget*(2.0 if n<=6 else 1.5 if n<=10 else 1));ND[0]=0
  moves=gm(st);BMV[0]=moves[0]
  if len(moves)>1:
   sc=0;h=0
   for pi,b in enumerate(st[:4]):
    pv=PV[pi];zv=ZB[pi]
    while b:
     l=b&-b;i=bl(l)-1;sc+=pv[i];h^=zv[i];b^=l
   st=st[:6]+(sc,h^(ZT if st[4] else 0))
   for depth in range(1,41):
    try:sr(st,depth,-MT,MT,0)
    except StopIteration:break
  mv="".join(chr(97+(x%4)*2+((x//4)%2))+str(x//4+1) for x in BMV[0][1])
  if mv not in legal:mv=legal[0]
  g=post("/move",{"game":g["game"],"move":mv})
