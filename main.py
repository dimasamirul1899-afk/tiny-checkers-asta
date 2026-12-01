import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[F[(i&3)*2+(i>>2&1)]+str((i>>2)+1) for i in range(32)]
D=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;u=f+df;c=r+2*dr;v=f+2*df
  t.append(((a*4+(u>>1)) if 0<=a<8 and 0<=u<8 else -1,(c*4+(v>>1)) if 0<=c<8 and 0<=v<8 else -1))
 D.append(tuple(t))
V={".":0,"b":1,"B":2,"w":3,"W":4}
def J(b,s,i,p,pa,mi,o):
 d=D[i] if p%2==0 else D[i][:2] if s==0 else D[i][2:]
 f=0
 for a,l in d:
  if l>=0 and not b[l] and b[a] and b[a]//3!=s:
   f=1;q=b[a];b[a]=0;b[i]=0
   c=p%2==1 and(l>=28 if s==0 else l<4)
   b[l]=p+1 if c else p
   if c:o.append((pa+(l,),mi+(a,)))
   else:J(b,s,l,p,pa+(l,),mi+(a,),o)
   b[l]=0;b[i]=p;b[a]=q
 if not f and len(pa)>1:o.append((pa,mi))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and p//3==s:J(b,s,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and p//3==s:
   for a,l in(D[i] if p%2==0 else D[i][:2] if s==0 else D[i][2:]):
    if a>=0 and not b[a]:o.append(((i,a),()))
 return o
A=[];K=[]
for i in range(32):
 r=i>>2;c=3 if i%4 in(1,2) else 0
 A.append(100+6*r+c+(8 if r==0 else 0))
 K.append(200+(6 if c and 2<=r<=5 else 0))
def EV(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=A[i]
  elif p==2:t+=K[i]
  elif p==3:t-=A[31-i]
  elif p==4:t-=K[i]
 return t if s==0 else -t
T={}
H=[[[0]*32 for _ in range(32)] for _ in range(2)]
C=0
L=20000
class X(Exception):pass
def HM(b,s):
 q=0
 for i,p in enumerate(b):
  if p and p//3==s:
   for a,l in(D[i] if p%2==0 else D[i][:2] if s==0 else D[i][2:]):
    if l>=0 and not b[l] and b[a] and b[a]//3!=s:return 2
    if a>=0 and not b[a]:q=1
 return q
def S(b,s,d,a,be,pl):
 global C
 C+=1
 if C>L:raise X
 if d<=0:
  h=HM(b,s)
  if h==0:return pl-9999
  if h==1:return EV(b,s)
 m=G(b,s)
 if not m:return pl-9999
 k=(bytes(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m.sort(key=lambda x:(x!=e[3] if e else 1,-len(x[1]),-H[s][x[0][0]][x[0][-1]]))
 ao=a;bv=-99999;bm=m[0]
 for mv in m:
  pa,mi=mv;p=b[pa[0]];b[pa[0]]=0;cp=[]
  for x in mi:cp.append(b[x]);b[x]=0
  cr=(p==1 and pa[-1]>=28) or(p==3 and pa[-1]<4)
  b[pa[-1]]=p+1 if cr else p
  sc=-S(b,1-s,d-1,-be,-a,pl+1)
  b[pa[-1]]=0;b[pa[0]]=p
  for x,y in zip(mi,cp):b[x]=y
  if sc>bv:bv=sc;bm=mv
  if sc>a:a=sc
  if a>=be:
   if not mi:H[s][pa[0]][pa[-1]]+=d*d
   T[k]=(d,bv,1,bm);return bv
 T[k]=(d,bv,0 if bv>ao else 2,bm)
 return bv
def R(b,s):
 global C
 m=G(b,s)
 if len(m)==1:return m[0]
 best=m[0];m.sort(key=lambda x:-len(x[1]));C=0
 for d in range(1,13):
  try:
   a=-99999;bv=-99999;nb=best;sc={}
   for mv in m:
    pa,mi=mv;p=b[pa[0]];b[pa[0]]=0;cp=[]
    for x in mi:cp.append(b[x]);b[x]=0
    cr=(p==1 and pa[-1]>=28) or(p==3 and pa[-1]<4)
    b[pa[-1]]=p+1 if cr else p
    v=-S(b,1-s,d-1,-99999,-a,1)
    b[pa[-1]]=0;b[pa[0]]=p
    for x,y in zip(mi,cp):b[x]=y
    sc[mv]=v
    if v>bv:bv=v;nb=mv
    if v>a:a=v
   best=nb;m.sort(key=lambda x:-sc.get(x,0))
  except X:break
 return best
def P(p,y):
 q=U.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[V[c] for c in t[0]];s=0 if t[1]=="b" else 1
  mv=R(b,s);mt="".join(N[i] for i in mv[0])
  if mt not in g["legal_moves"]:mt=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mt})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
