import os,json,urllib.request as U;F=2**32-1;M1=0xe0e0e0e;M2=M1<<3;TT={};K=[0]*61;H=[0]*2048;N=[0];B=int.bit_count;I=1e9;R=range(32);Y=0x81818181;S=lambda p,d:(p<<4,(p&M1)<<3|(p&M2)<<5,p>>4,(p&M1)>>5|(p&M2)>>3)[d]&F;Z={1<<i:i for i in R};tb=lambda C:[sum((p in s)<<i for i,p in enumerate(C))for s in((1,2),(3,4),(2,4))];X=Exception
def G(b,w,k,t,q=0):
 me,op=(b,w)[t],(w,b)[t];em=F^b^w;kr=15<<28-28*t;mv=[];qv=[]
 def J(s,cur,ik,cap,emp,pt):
  f=0
  for d in(range(4)if ik else(2*t,2*t+1)):
   mm=S(cur,d);lm=S(mm,d^1)&emp if mm&op&~cap else 0
   if lm:
    f=1;nc=cap|mm;li=Z[lm];np=pt+[li];pr=lm&kr*(not ik)
    if pr or not J(s,lm,ik,nc,emp|cur,np):y=me^s|lm;z=op^nc;mv.append((*((y,z),(z,y))[t],k&~nc&~(s&-(ik>0))|lm*(ik>0 or pr>0),Z[s]<<5|li,1,np))
  return f
 m=me
 while m:
  p=m&-m;m^=p;ik=k&p;J(p,p,ik,0,em,[Z[p]])
  if not mv and not q:
   for d in(range(4)if ik else(2*t,2*t+1)):
    u=S(p,d)&em
    if u:
     li=Z[u];x=me^p|u;qv.append((*((x,op),(op,x))[t],k&~(p&-(ik>0))|u*(ik>0 or not ik and u&kr>0),Z[p]<<5|li,0,[Z[p],li]))
 return mv or qv
gen=lambda C,sd:[m[5]for m in G(*tb(C),sd)]
def do(C,mv):
 nb=C[:];p=nb[mv[0]];nb[mv[0]]=0
 for a,z in zip(mv,mv[1:]):
  if abs(z-a)>5:nb[(a+z)//2+(a>>2&1)]=0
 p+=p&1*(mv[-1]//4==7*(p==1));nb[mv[-1]]=p;return nb
def V(b,w,k,t,nc=0,pc=0):
 if not b*w:return-99999 if(b<1)^t else 99999
 bm,wm,bk,wk=b&~k,w&~k,b&k,w&k;tot=B(b|w);em=F^b^w;Q=lambda x,u=bm,v=wm:B(u&x)-B(v&x);mb=(S(bm,0)|S(bm,1)|S(bk,2)|S(bk,3))&em;mw=(S(wm,2)|S(wm,3)|S(wk,0)|S(wk,1))&em
 if nc and not(mb,mw)[t]:return-99900
 s=Q(F)*100+Q(F,bk,wk)*165
 for r,c in((24,12),(20,7),(16,3)):s+=(B(bm&15<<r)-B(wm&15<<28-r))*c
 s+=Q(6710784)*7+Q(417792)*6+Q(6710784,bk,wk)*12-Q(Y,bk,wk)*9+Q(F,mb,mw)*3+(B(mb>>28)-B(mw&15))*6
 for u,n,c,g,h in((bm,w,1,0,10),(wm,b,-1,28,5)):
  if B(n)>3:s+=c*(B(u&6<<g)*3+B(u&15<<g)*5+(u&h<<g==h<<g)*8)
 g=(s>0)*2-1
 if abs(s)>45:s+=(24-tot)*3*g
 if tot<9 and abs(s)>60:
  x,y=(bk,wk)[s<0],(w,b)[s<0];d=sum(min(abs(i//4-j//4)+abs(i%4-j%4)*2 for j in R if y>>j&1)for i in R if x>>i&1);s+=g*(-5*d+14*(B(y&(1<<31|1))-B(y&285212680))+10*B(y&Y))
 if tot==4 and B(bk)==2==B(wk):s+=g*(B(bk&0xf0f0f0f0)-B(wk&0x0f0f0f0f))*15
 if pc>20 and 35<abs(s)<90000:s=s*(44-pc)//24
 return-s if t else s
def neg(b,w,k,t,d,a,be,pc,pl):
 N[0]+=1
 if N[0]>12000:raise X
 if pc>39:return 0
 if pl>60:return V(b,w,k,t,0,pc)
 tk=(b,w,k,t,pc>20 and pc>>2);bm=0
 if d>0 and(e:=TT.get(tk)):
  bm=e[3]
  if e[0]>=d:
   if e[1]==1:a=max(a,e[2])
   if e[1]==2:be=min(be,e[2])
   if e[1]==0 or a>=be:return e[2]
 oa=a;ms=G(b,w,k,t,d<1)
 if not ms:return V(b,w,k,t,1,pc)if d<1 else pl-99900
 if d>0 and ms[1:]:ms.sort(key=lambda m:(m[3]==bm,m[3]==K[pl],m[4],H[m[3]<<1|t]),reverse=1)
 nd=d if not ms[1:]or pl<1 or pl>43 else d-1;v=-I
 for i,m in enumerate(ms):
  npc=(pc+1)*(1-m[4]);r=max(nd-(d>2<i and m[4]<1),0)
  s=-neg(*m[:3],1-t,(nd,r)[i>0],(-be,-a-1)[i>0],-a,npc,pl+1)
  if i and s>a:
   if r<nd:s=-neg(*m[:3],1-t,nd,-a-1,-a,npc,pl+1)
   if a<s<be:s=-neg(*m[:3],1-t,nd,-be,-a,npc,pl+1)
  if s>v:v,bk=s,m[3]
  if s>a:a=s
  if a>=be:
   if m[4]<1:K[pl]=m[3];H[m[3]<<1|t]+=d*d
   break
 if d>0:TT[tk]=(d,(v<=oa)*2+(v>=be),v,bk)
 return v
def best(C,sd,pc):
 b,w,k=tb(C);TT.clear();H[:]=[0]*2048;K[:]=[0]*61;N[0]=0;ms=G(b,w,k,sd)
 if not ms[1:]:return ms[0][5]
 bm=ms[0][3];a,be=-I,I
 for d in range(1,24):
  try:
   s=neg(b,w,k,sd,d,a,be,pc,0)
   if not a<s<be:s=neg(b,w,k,sd,d,-I,I,pc,0)
   bm=TT.get((b,w,k,sd,pc>20 and pc>>2),(0,0,0,bm))[3];a,be=s-35,s+35
   if abs(s)>90000:break
  except:break
 return next(m[5]for m in ms if m[3]==bm)
def post(p,o):
 for _ in[0]*3:
  try:return json.load(U.urlopen(U.Request(os.getenv('MAKEFUN_ENV_URL')+p,json.dumps(o).encode(),{'Content-Type':'application/json'}),timeout=30))
  except:pass
def play():
 while 1:
  g=post('/game',{});n=0
  while g and(P:='position')in g:
   p=g[P].split();n=g.get('game',n);mv=best([*map('.bBwW'.index,p[0])],p[1]=='w',int(p[2:]and p[2]or 0));g=post('/move',{'game':n,'move':''.join(chr(97+(i%4)*2+i//4%2)+str(i//4+1)for i in mv)})
   if not g:post('/resign',{'game':n})
if __name__=='__main__':play()