import json,os,urllib.request as u
def post(p,b):return json.load(u.urlopen(u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
M=0xFFFFFFFF;bl=int.bit_length
EV=0x0F0F0F0F;OD=M^EV;F0=M^0x01010101;F7=M^0x80808080
def SH(d,b):
 m,a,c=[(F7,4,5),(F0,3,4),(F7,-4,-3),(F0,-5,-4)][d];return(((b&EV&m)<<a)|((b&OD&m)<<c))&M if a>0 else((b&EV&m)>>-a)|((b&OD&m)>>-c)
ZB=[[hash((p,i)) for i in range(32)] for p in range(4)];ZT=ZB[0][0]
_v=[int.from_bytes(_W[j:j+2],'little',signed=True) for j in range(0,256,2)];PV=[_v[p*32:p*32+32] for p in range(4)]
def parse(p):
 q=p.split();s=q[0];f=lambda c:sum(1<<i for i,x in enumerate(s) if x==c)
 return f('b'),f('B'),f('w'),f('W'),q[1]=='w',int(q[2])

def dm(sq,cur,occ,foe,cap,fwd,cm,mv,path):
 cb=1<<cur
 for d in fwd:
  mb=SH(d,cb)&foe;lb=SH(d,mb)&~occ&M if mb else 0
  if lb:
   land=bl(lb)-1;nc=cap|mb;b=len(mv)
   if not lb&cm:dm(sq,land,(occ^cb^mb)|lb,foe^mb,nc,fwd,cm,mv,path+(land,))
   if len(mv)==b:mv.append((sq|land<<5|nc<<10|((1<<42) if lb&cm else 0),path+(land,)))
def gm(st):
 men,kings,fwd,cm=(st[0],st[1],(0,1),0xF0000000) if st[4]==0 else (st[2],st[3],(2,3),15)
 occ=sum(st[:4]);foe=occ^(men|kings);mv=[];PRS=((men,fwd,cm),(kings,(0,1,2,3),0))
 for pcs,fw,cmm in PRS:
  p=pcs
  while p:
   l=p&-p;sq=bl(l)-1;p^=l;dm(sq,sq,occ,foe,0,fw,cmm,mv,(sq,))
 if mv:return mv
 empty=~occ&M
 for pcs,fw,cmm in PRS:
  for d in fw:
   tgts=SH(d,pcs)&empty
   while tgts:
    l=tgts&-tgts;tsq=bl(l)-1;tgts^=l
    src=bl(SH(3-d,l))-1;mv.append((src|tsq<<5|((1<<42) if l&cmm else 0),(src,tsq)))
 return mv
def ap(st,m):
 bm,bk,wm,wk,t,nc,sc,h=st
 s0=m&31;s1=m>>5&31;cap=m>>10&M;src=1<<s0;dst=1<<s1;B=list(st[:4])
 p=t*2+(B[t*2]&src==0);q=p+(m>>42)
 B[p]^=src;B[q]|=dst;sc+=PV[q][s1]-PV[p][s0];h^=ZB[p][s0]^ZB[q][s1]
 for fp in (2-t*2,3-t*2):
  c=cap&B[fp]
  while c:
   l=c&-c;i=bl(l)-1;sc-=PV[fp][i];h^=ZB[fp][i];c^=l
  B[fp]&=~cap
 return (*B,1-t,0 if cap else nc+1,sc,h^ZT)
MT=100000;TT={};ND=[0];BG=[0];BMV=[None]
def sr(st,depth,al,be,ply):
 ND[0]+=1
 if ND[0]>BG[0]:raise StopIteration
 if st[5]>=40:return 0
 if depth<=0:
  moves=gm(st)
  if not moves:return ply-MT
  if not moves[0][0]>>10&M:return st[6] if st[4]==0 else -st[6]
 else:
  ed,esc,tmv=TT.get(st[7],(0,0,-1))
  if ed>=depth:return esc
  moves=gm(st)
  if not moves:return ply-MT
  moves.sort(key=lambda x:(x[0]!=tmv,-(x[0]>>10&M).bit_count()))
 best=-MT;bmv=moves[0][0];a0=al
 for m,pth in moves:
  sc=-sr(ap(st,m),depth-1,-be,-al,ply+1)
  if sc>best:
   best=sc;bmv=m
   if ply==0:BMV[0]=(m,pth)
  if sc>al:al=sc
  if al>=be:break
 TT[st[7]]=(depth if a0<best<be else 0,best,bmv)
 return best
def best(st):
 ND[0]=0;moves=gm(st)
 if len(moves)==1:return moves[0]
 sc=0;h=0
 for pi,b in enumerate(st[:4]):
  pv=PV[pi];zv=ZB[pi]
  while b:
   l=b&-b;i=bl(l)-1;sc+=pv[i];h^=zv[i];b^=l
 st=st[:6]+(sc,h^(ZT if st[4] else 0));BMV[0]=moves[0]
 for depth in range(1,41):
  try:sr(st,depth,-MT,MT,0)
  except StopIteration:break
 return BMV[0]
BUD=[x*1000 for x in b'\x04\x04\x05\x08\x0e\x16\x1e&-4<8:']
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 budget=BUD[min(g.get("level",6),11)]
 while g["status"]=="your_move":
  st=parse(g["position"]);legal=g["legal_moves"]
  n=sum(st[:4]).bit_count();BG[0]=int(budget*(2.2 if n<=6 else 1.6 if n<=10 else 1))
  mv="".join(chr(97+(x%4)*2+((x//4)%2))+str(x//4+1) for x in best(st)[1])
  if mv not in legal:mv=legal[0]
  g=post("/move",{"game":g["game"],"move":mv})
