import os,json,urllib.request as u
E=os.environ.get('MAKEFUN_ENV_URL','')
ST=[];JP=[]
for n in range(32):
 r=n//4;c=n%4*2+r%2;sn=[];jn=[]
 for dr,dc in ((1,1),(1,-1),(-1,1),(-1,-1)):
  r1=r+dr;c1=c+dc
  if 0<=r1<8 and 0<=c1<8:
   m=r1*4+(c1-r1%2)//2;sn.append(m)
   r2=r+2*dr;c2=c+2*dc
   jn.append((m,r2*4+(c2-r2%2)//2) if 0<=r2<8 and 0<=c2<8 else None)
  else:sn.append(-1);jn.append(None)
 ST.append(sn);JP.append(jn)
def jumps(b,s,p):
 out=[]
 def rec(x,cur,path):
  pc=x[cur];king=pc in(2,4);done=False
  for d in range(4) if king else ((0,1) if s==0 else (2,3)):
   j=JP[cur][d]
   if j:
    mid,land=j
    if x[mid] and (x[mid]<=2)!=(s==0) and not x[land]:
     done=True
     y=x[:];y[land]=pc;y[cur]=0;y[mid]=0
     if pc in(1,3) and ((s==0 and land//4==7) or (s==1 and land//4==0)):
      y[land]=2 if s==0 else 4;out.append(path+[land])
     else:rec(y,land,path+[land])
  if not done and len(path)>1:out.append(path)
 rec(b,p,[p]);return out
def moves(b,s):
 caps=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):caps+=jumps(b,s,i)
 if caps:return caps
 out=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):
   for d in range(4) if p in(2,4) else ((0,1) if s==0 else (2,3)):
    m=ST[i][d]
    if m>=0 and not b[m]:out.append([i,m])
 return out
def apply(b,s,path):
 y=b[:];last=path[-1];y[last]=y[path[0]];y[path[0]]=0;cap=False
 for a,z in zip(path,path[1:]):
  if abs(z//4-a//4)==2:
   cap=True
   r1=a//4;c1=a%4*2+r1%2;r2=z//4;c2=z%4*2+r2%2
   rm=(r1+r2)//2;cm=(c1+c2)//2
   y[rm*4+(cm-rm%2)//2]=0
 if y[last] in(1,3) and ((s==0 and last//4==7) or (s==1 and last//4==0)):y[last]+=1
 return y,cap
def score(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+i//4*6
  elif p==2:t+=300
  elif p==3:t-=100+(7-i//4)*6
  elif p==4:t-=300
 return t
TT={};ND=[0];BUD=10000
class Stop(Exception):pass
def neg(b,s,d,a,be,pc,q=0):
 ND[0]+=1
 if ND[0]>BUD:raise Stop
 if pc>=40:return 0
 ms=moves(b,s)
 if not ms:return-100000-d
 ms.sort(key=len,reverse=True)
 key=(bytes(b),s,pc);hit=TT.get(key)
 if hit and hit[3] in ms:ms.remove(hit[3]);ms.insert(0,hit[3])
 if d<=0:
  caps=[m for m in ms if abs(m[1]//4-m[0]//4)==2]
  if not caps or q>40:return score(b) if s==0 else-score(b)
  best=-999999
  for m in caps:
   y,c=apply(b,s,m)
   v=-neg(y,1-s,d-1,-be,-a,0,q+1)
   if v>best:best=v
   if best>a:a=best
   if a>=be:break
  return best
 a0=a
 if hit and hit[0]>=d:
  if hit[1]==0:return hit[2]
  if hit[1]==1:a=max(a,hit[2])
  else:be=min(be,hit[2])
  if a>=be:return hit[2]
 best=-999999;bm=None
 for m in ms:
  y,c=apply(b,s,m)
  v=-neg(y,1-s,d-1,-be,-a,0 if c else pc+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[key]=(d,0 if a0<best<be else(1 if best>=be else 2),best,bm)
 return best
def choose(b,s,pc):
 pick=None;TT.clear();ND[0]=0
 for d in range(1,13):
  try:
   ms=moves(b,s);ms.sort(key=len,reverse=True)
   if pick in ms:ms.remove(pick);ms.insert(0,pick)
   bv=-999999;nb=None
   for m in ms:
    y,c=apply(b,s,m)
    v=-neg(y,1-s,d-1,-999999,999999,0 if c else pc+1)
    if v>bv:bv=v;nb=m
   pick=nb
  except Stop:break
 return pick or moves(b,s)[0]
def sq(n):
 return chr(97+n%4*2+(n//4)%2)+str(n//4+1)
def parse(t):
 w=t.split();mp={'b':1,'B':2,'w':3,'W':4};b=[0]*32
 for i,ch in enumerate(w[0]):b[i]=mp.get(ch,0)
 return b,1 if w[1]=='w' else 0,int(w[2]) if len(w)>2 else 0
def post(path,obj):
 try:
  req=u.Request(E+path,data=json.dumps(obj).encode(),headers={'Content-Type':'application/json'})
  return json.load(u.urlopen(req,timeout=5))
 except Exception:return None
def ask(p,o):
 for _ in range(3):
  r=post(p,o)
  if r:return r
def play():
 while True:
  g=ask('/game',{})
  if not g or g.get('status')=='done':return
  n=g.get('game',0)
  if 'position' not in g:
   post('/resign',{'game':n});continue
  b,s,pc=parse(g['position'])
  while True:
   m=choose(b,s,pc)
   r=ask('/move',{'game':n,'move':''.join(sq(x) for x in m)})
   if not r:
    post('/resign',{'game':n});break
   if r.get('status') in('done','over'):break
   if 'position' in r:b,s,pc=parse(r['position']);continue
   post('/resign',{'game':n});break
play()
