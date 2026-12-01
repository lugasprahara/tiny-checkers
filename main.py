# Tiny checkers engine (English draughts) for the make.fun env.
# Board: 32 codes, one per dark square rank by rank from Black's
# side: 0 empty, 1/2 black man/king, 3/4 white. Iterative-deepening
# alpha-beta under a fixed node budget (never a clock, so replays
# match), transposition table, capture-first order, capture-only
# quiescence past the horizon. A lone legal move plays at once.
import json,os,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
NM=[];ST=[];JP=[]
for i in range(32):
 r,k=i//4,i%4;f=2*k+r%2;NM.append("abcdefgh"[f]+str(r+1));s=[]
 for d in range(4):
  df,dr=d%2*2-1,d//2*2-1;f1,r1=f+df,r+dr
  s.append(r1*4+f1//2 if 0<=f1<8 and 0<=r1<8 else -1)
 ST.append(s)
for i in range(32):
 JP.append([ST[ST[i][d]][d] if ST[i][d]>=0 else -1 for d in range(4)])
MP=(6,8,8,6,3,5,5,3,4,7,7,4,6,10,10,6,9,14,14,9,13,19,19,13,20,28,28,20,0,0,0,0)
KP=(-6,-3,-3,-6,-3,3,3,-3,-3,6,6,-3,-3,8,8,-3,-3,8,8,-3,-3,6,6,-3,-3,3,3,-3,-6,-3,-3,-6)
INF=10**9
def D(pc,sd):
 return range(4) if pc%2==0 else((2,3)if sd==1 else(0,1))
def C(pc,z):
 return pc==1 and z>27 or pc==3 and z<4
def J(b,i,pc,sd,p,res):
 g=0
 for d in D(pc,sd):
  m,l=ST[i][d],JP[i][d]
  if l>=0 and not b[l] and b[m] and(b[m]<3)!=(sd==1):
   c=b[m];b[m]=0;b[i]=0;b[l]=pc;p.append(l);g=1
   if C(pc,l):res.append(tuple(p))
   else:J(b,l,pc,sd,p,res)
   p.pop();b[i]=pc;b[m]=c;b[l]=0
 if not g and len(p)>1:res.append(tuple(p))
def G(b,sd):
 res=[]
 for i in range(32):
  pc=b[i]
  if pc and(pc<3)==(sd==1):J(b,i,pc,sd,[i],res)
 if res:return res,1
 for i in range(32):
  pc=b[i]
  if pc and(pc<3)==(sd==1):
   for d in D(pc,sd):
    l=ST[i][d]
    if l>=0 and not b[l]:res.append((i,l))
 return res,0
def MD(a,c):
 return[ST[a][d] for d in range(4) if JP[a][d]==c][0]
def A(b,mv):
 b=b[:];pc=b[mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(a-c)>5:b[MD(a,c)]=0
 z=mv[-1]
 if C(pc,z):pc+=1
 b[z]=pc;return b
def E(b):
 s=mat=n=mob=0
 for i in range(32):
  pc=b[i]
  if not pc:continue
  n+=1;sd=1 if pc<3 else-1;j=i if sd==1 else 31-i
  if pc%2:
   s+=sd*(100+MP[j]);mat+=sd*100
   for d in D(pc,sd):
    l=ST[i][d]
    if l>=0 and not b[l]:mob+=sd
  else:s+=sd*(300+KP[j]);mat+=sd*300
 if n<13:s+=mat*(12-n)//8
 return s+3*mob
def M(b,m,cap):
 v=len(m)
 if cap:
  for a,c in zip(m,m[1:]):
   if abs(a-c)>5:v+=300 if b[MD(a,c)]%2==0 else 100
 if C(b[m[0]],m[-1]):v+=400
 return v
TT={};ND=[0,0];CAPN=15000;HARD=36000
def S(b,sd,dep,al,be,ncp,ply):
 ND[0]+=1
 if ncp>=40:return 0
 if ND[0]>HARD:ND[1]=1;return E(b)if sd==1 else-E(b)
 mv,cap=G(b,sd)
 if not mv:return-100000+ply
 if dep<=0 and not cap:return E(b) if sd==1 else-E(b)
 key=ttm=None
 if dep>0:
  key=(bytes(b),sd);e=TT.get(key)
  if e:
   ttm=e[3]
   if e[0]>=dep:
    if e[2]==0:return e[1]
    if e[2]==1:al=max(al,e[1])
    else:be=min(be,e[1])
    if al>=be:return e[1]
 mv.sort(key=lambda m:(m==ttm,M(b,m,cap)),reverse=True)
 best=-INF;bm=mv[0];a0=al
 for m in mv:
  v=-S(A(b,m),-sd,max(dep-1,0),-be,-al,0 if cap else ncp+1,ply+1)
  if v>best:best,bm=v,m
  al=max(al,best)
  if al>=be:break
 if key:TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bm)
 return best
def B(b,sd,ncp):
 mv,cap=G(b,sd)
 if len(mv)==1:return mv[0]
 ND[0]=0;res=mv[0]
 for dep in range(1,16):
  a=-INF;cur=res;ND[1]=0
  mv.sort(key=lambda m:(m==res,M(b,m,cap)),reverse=True)
  for m in mv:
   v=-S(A(b,m),-sd,dep-1,-INF,INF,0 if cap else ncp+1,1)
   if v>a:a,cur=v,m
  if ND[1]:break
  res=cur
  if ND[0]>CAPN or a>90000:break
 return res
P=lambda p,body:json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})))
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split()
  mv=B([".bBwW".index(c) for c in f[0]],1 if f[1]=="b" else-1,int(f[2]))
  try:g=P("/move",{"game":g["game"],"move":"".join(NM[i] for i in mv)})
  except urllib.error.HTTPError:g=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})
