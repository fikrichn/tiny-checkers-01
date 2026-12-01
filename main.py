import os,json,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
S=[];J=[]
for i in range(32):
 r=i//4;c=i%4*2+r%2;s=[];j=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,c1=r+dr,c+dc
  if 0<=r1<8 and 0<=c1<8:
   m=r1*4+(c1-r1%2)//2;s.append(m)
   r2,c2=r+2*dr,c+2*dc
   j.append((m,r2*4+(c2-r2%2)//2)if 0<=r2<8 and 0<=c2<8 else None)
  else:s.append(-1);j.append(None)
 S.append(s);J.append(j)
def cap(b,i,sd,kg,path,out):
 p=b[i];grew=False
 for d in range(4)if kg else(0,1)if sd==0 else(2,3):
  t=J[i][d]
  if t:
   m,l=t
   if b[l]==0 and b[m]and(b[m]<3)!=(sd==0):
    grew=True;nb=b[:];nb[i]=0;nb[m]=0
    if not kg and l//4==(7 if sd==0 else 0):nb[l]=p+1;out.append(path+[l])
    else:nb[l]=p;cap(nb,l,sd,kg,path+[l],out)
 if not grew and len(path)>1:out.append(path)
def gen(b,sd):
 cs=[];qt=[]
 for i,p in enumerate(b):
  if p and(p<3)==(sd==0):
   cap(b,i,sd,p in(2,4),[i],cs)
   for d in range(4)if p in(2,4)else(0,1)if sd==0 else(2,3):
    t=S[i][d]
    if t>=0 and b[t]==0:qt.append([i,t])
 return cs if cs else qt
def do(b,mv):
 nb=b[:];p=nb[mv[0]];nb[mv[0]]=0
 for a,z in zip(mv,mv[1:]):
  if abs(z//4-a//4)==2:
   rm=(a//4+z//4)//2;cm=(a%4*2+a//4%2+z%4*2+z//4%2)//2
   nb[rm*4+(cm-rm%2)//2]=0
 if p in(1,3)and mv[-1]//4==(7 if p==1 else 0):p+=1
 nb[mv[-1]]=p;return nb
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+6*(i//4)
  elif p==2:s+=300
  elif p==3:s-=100+6*(7-i//4)
  elif p==4:s-=300
 return s
TT={};N=[0]
class X(Exception):pass
def qs(b,sd,a,be,pc,qd):
 if pc>=40:return 0
 ms=gen(b,sd)
 if not ms:return-100000
 cs=[m for m in ms if abs(m[1]//4-m[0]//4)==2]
 if not cs or qd>=40:return ev(b)if sd==0 else-ev(b)
 v=-10**9
 for m in cs:
  v=max(v,-qs(do(b,m),1-sd,-be,-a,0,qd+1));a=max(a,v)
  if a>=be:break
 return v
def neg(b,sd,d,a,be,pc):
 N[0]+=1
 if N[0]>10000:raise X
 if pc>=40:return 0
 if d<=0:return qs(b,sd,a,be,pc,0)
 ms=gen(b,sd)
 if not ms:return-100000-d
 k=(bytes(b),sd,pc);e=TT.get(k);bm=None
 if e and e[0]>=d:
  bm=e[3]
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 ms.sort(key=len,reverse=True)
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 v=-10**9;bt=None;a0=a
 for m in ms:
  w=-neg(do(b,m),1-sd,d-1,-be,-a,0 if abs(m[1]//4-m[0]//4)==2 else pc+1)
  if w>v:v=w;bt=m
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,2 if v<=a0 else 1 if v>=be else 0,v,bt)
 return v
def best(b,sd,pc):
 TT.clear();N[0]=0;ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,13):
  try:
   ms.sort(key=len,reverse=True)
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   cur=None;a=-10**9
   for m in ms:
    w=-neg(do(b,m),1-sd,d-1,-10**9,-a,0 if abs(m[1]//4-m[0]//4)==2 else pc+1)
    if w>a:a=w;cur=m
   if cur:bm=cur
  except X:break
 return bm
def nm(i):return chr(97+i%4*2+i//4%2)+str(i//4+1)
def post(p,o):
 for _ in range(3):
  try:
   q=U.Request(E+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
   return json.loads(U.urlopen(q,timeout=30).read())
  except Exception:pass
def play():
 while True:
  g=post('/game',{})
  if g is None or g.get('status')=='done':return
  n=g.get('game');pos=g.get('position')
  while pos:
   bd=pos.split();mp={'.':0,'b':1,'B':2,'w':3,'W':4}
   b=[mp[x]for x in bd[0]];sd=0 if bd[1]=='b'else 1;pc=int(bd[2])if len(bd)>2 else 0
   r=post('/move',{'game':n,'move':''.join(nm(i)for i in best(b,sd,pc))})
   if r is None:post('/resign',{'game':n});break
   if r.get('status')in('over','done'):break
   pos=r.get('position')
play()
