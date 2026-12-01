import os,json,urllib.request as u
E=os.environ.get('MAKEFUN_ENV_URL','')
D=((1,1),(1,-1),(-1,1),(-1,-1))
N=[];J=[]
for n in range(32):
 r=n//4;c=n%4*2+r%2;ns=[];js=[]
 for dr,dc in D:
  a=r+dr;b=c+dc
  if 0<=a<8 and 0<=b<8:
   m=a*4+(b-a%2)//2;ns.append(m)
   a2=r+2*dr;b2=c+2*dc
   js.append((m,a2*4+(b2-a2%2)//2) if 0<=a2<8 and 0<=b2<8 else None)
  else:ns.append(-1);js.append(None)
 N.append(ns);J.append(js)
def caps(b,s,p):
 o=[]
 def rec(x,c,pa):
  k=x[c];g=k in(2,4);ds=(0,1,2,3) if g else((0,1) if s==0 else(2,3));f=False
  for d in ds:
   j=J[c][d]
   if j:
    m,l=j
    if x[m] and (x[m]<=2)!=(s==0) and not x[l]:
     f=True
     y=x[:];y[l]=y[c];y[c]=0;y[m]=0
     if k in(1,3) and ((s==0 and l//4==7)or(s==1 and l//4==0)):
      y[l]=2 if s==0 else 4;o.append(pa+[l])
     else:rec(y,l,pa+[l])
  if not f and len(pa)>1:o.append(pa)
 rec(b,p,[p]);return o
def gen(b,s):
 cs=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):cs+=caps(b,s,i)
 if cs:return cs
 ms=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==0):
   ds=(0,1,2,3) if p in(2,4) else((0,1) if s==0 else(2,3))
   for d in ds:
    m=N[i][d]
    if m>=0 and not b[m]:ms.append([i,m])
 return ms
def app(b,s,pa):
 y=b[:];y[pa[-1]]=y[pa[0]];y[pa[0]]=0;c=False
 for a,z in zip(pa,pa[1:]):
  if abs(z//4-a//4)==2:
   c=True;r1=a//4;x1=a%4*2+r1%2;r2=z//4;x2=z%4*2+r2%2;rm=(r1+r2)//2;cm=(x1+x2)//2
   y[rm*4+(cm-rm%2)//2]=0
 if y[pa[-1]] in(1,3) and ((s==0 and pa[-1]//4==7)or(s==1 and pa[-1]//4==0)):y[pa[-1]]+=1
 return y,c
def val(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+i//4*6
  elif p==2:s+=300
  elif p==3:s-=100+(7-i//4)*6
  elif p==4:s-=300
 return s
TT={};ND=[0];LIM=[12000]
class X(Exception):pass
def neg(b,s,d,a,be,pc,q=0):
 ND[0]+=1
 if ND[0]>LIM[0]:raise X
 if pc>=40:return 0
 ms=gen(b,s)
 if not ms:return-100000-d
 ms.sort(key=len,reverse=True)
 t=TT.get((bytes(b),s,pc))
 if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
 if d<=0:
  st=val(b) if s==0 else-val(b)
  cs=[m for m in ms if abs(m[1]//4-m[0]//4)==2]
  if not cs or q>40:return st
  st=-999999
  for m in cs:
   y,c=app(b,s,m)
   v=-neg(y,1-s,d-1,-be,-a,0 if c else pc+1,q+1)
   if v>st:st=v
   if st>a:a=st
   if a>=be:break
  return st
 k=(bytes(b),s,pc);t=TT.get(k);a0=a
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1:a=max(a,t[2])
  else:be=min(be,t[2])
  if a>=be:return t[2]
 bv=-999999;bmv=None
 for m in ms:
  y,c=app(b,s,m)
  v=-neg(y,1-s,d-1,-be,-a,0 if c else pc+1)
  if v>bv:bv=v;bmv=m
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,0 if a0<bv<be else(1 if bv>=be else 2),bv,bmv)
 return bv
def best(b,s,pc):
 bm=None;TT.clear();ND[0]=0
 LIM[0]=10000
 for d in range(1,13):
  try:
   ms=gen(b,s);ms.sort(key=len,reverse=True)
   t=TT.get((bytes(b),s,pc))
   if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   a=-999999;bv=-999999;nb=None
   for m in ms:
    y,c=app(b,s,m)
    v=-neg(y,1-s,d-1,-999999,999999,0 if c else pc+1)
    if v>bv:bv=v;nb=m
    if v>a:a=v
   bm=nb
  except X:break
 return bm or gen(b,s)[0]
def sq(n):
 r=n//4;return chr(97+n%4*2+r%2)+str(r+1)
def parse(t):
 p=t.split();m={'b':1,'B':2,'w':3,'W':4};b=[0]*32
 for i,ch in enumerate(p[0]):b[i]=m.get(ch,0)
 return b,1 if p[1]=='w' else 0,int(p[2]) if len(p)>2 else 0
def post(p,d):
 try:
  r=u.Request(E+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
  return json.load(u.urlopen(r,timeout=5))
 except Exception:return None
def main():
 while 1:
  g=None
  for _ in range(3):
   g=post('/game',{})
   if g:break
  if not g or g.get('status')=='done':return
  n=g.get('game',0)
  if 'position' not in g:
   post('/resign',{'game':n});continue
  b,s,pc=parse(g['position'])
  while 1:
   m=best(b,s,pc)
   r=None
   for _ in range(3):
    r=post('/move',{'game':n,'move':''.join(sq(x) for x in m)})
    if r:break
   if not r:
    post('/resign',{'game':n});break
   if r.get('status') in('done','over'):break
   if 'position' in r:
    b,s,pc=parse(r['position']);continue
   post('/resign',{'game':n});break
main()
