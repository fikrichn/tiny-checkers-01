import os,json,zlib,base64 as B,urllib.request as U
E=os.getenv('MAKEFUN_ENV_URL');F=2**32-1;M1=0xE0E0E0E;BC=int.bit_count;BL=int.bit_length;TT={};H=[0]*2048;K=[0]*160;N=[0];I=9**9;R=range
W_B85=b"c-jFF0`L90rdMja!#Fy+qc=OdvpG4bmseSsrbtSexk);?msnf6sYqJ9rb>FNg;`0dr&w94mRV}Qm04TQrfOQOmw0NsrCD0twOMM-lvi81r+Qkelsh`T!&*w*#cNx<v}s(rqFPGq!Ydlw!W$gzqB;$iiFkLZcXoA&iHf**h<TZNnJH+Dc1l^>=~^y(h*lMcsA)@icsUuIsfsGBWhdE~oLM{D$4U#_rD+?xl}akJb4d!*!de{HvU)7n*I_-9lo~A8l1UoLu}M0&u_!8Iff+cakvJ;0ph+sX20&X>q97-TkU1!Zkx3btkSH*OfFK!}0x2n(lsh0>1yFm3d8&qZhk1&aiKvN&XNZYIT+!4fDzdXhJHo?sYsIB!Y{s>8T*KC6Yt+S4S*4a|XO*T@UB<O!UZ%%oYNn=me7Lq%Ubd%IZpOD~S*E9VX||?TOO~ZqYqqv|Yo@knTBoE~Nu{M&Nv5@ES(T?lOt!N#Oti!^OvS}@d#R>`d6oqvH<qL_HkE@TNd$6LNQ9GONtS{{IhB)CLN-))V048uJEpWFNu{GU6mn%$Bc{bOJlDfGO4Y=R27`2YS)|2A9>?Q2KegppGlY|Md#8~~PUhq|PUYkZ+m)c^{k61@N^_ULNtJ<aI7UN?I)<fJ{lV3`Ev1r5*>G@(h>41ZiiwPdiFk;McZqk>HvVM"
r=zlib.decompress(B.b85decode(W_B85))if W_B85 else bytes(528);WP=[sum((r[4*i+j//2]>>(j&1)*4&15)+8<<10*j for j in R(8))for i in R(128)]
S=lambda p,d,m=M1<<3:[p<<4,(p&M1)<<3|(p&m)<<5,p>>4,(p&M1)>>5|(p&m)>>3][d]&F;C=lambda e,o,d:S(S(e,d)&o,d^1)|S(S(e,d^1)&o,d)
def V(b,w,k,t,nc=0):
 if not b*w:return((b>0)^t or-1)*99999
 me,op=(w,b)if t else(b,w)
 if nc and not G(b,w,k,t):return-99900
 if t:me,op,k=[int(f'{x:032b}'[::-1],2)for x in(me,op,k)]
 A=me&~k|(me&k)<<32|(op&~k)<<64|(op&k)<<96;a=sum((r[512+j]+384)<<10*j for j in R(8))-BC(b|w)*(2**84//1023)
 while A:a+=WP[BL(A&-A)-1];A&=A-1
 return(sum(min(v-512,64)*(r[520+j]-128)for j in R(8)for v in(a>>10*j&1023,)if v>512)>>2)+(BC(me)-BC(op))*100+(BC(me&k)-BC(op&k))*65
def G(b,w,k,t,q=0):
 me,op=(w,b)if t else(b,w);em=F^b^w;kr=15<<28*(1-t);mv=[]
 def J(w,p,ik,o,c,pt,f=0):
  for d in((2*t,2*t+1),R(4))[ik>0]:
   if(m:=S(p,d))&o and(u:=S(m,d^1))&(em|w):
    f=1;q=BL(u)-1;n=pt+[q]
    if not ik and u&kr:mv.insert(0,(me^w|u,o^m,k&~w&~(c|m)|u,pt[0]<<5|q,1,n))
    else:J(w,u,ik,o^m,c|m,n)
  if not f and c:mv.append((me^w|p,o,(k&~w&~c)|p*(ik>0),pt[0]<<5|BL(p)-1,1,pt))
 m=me&(C(em,op,2-2*t)|C(em,op,2*t)*(me&k>0))
 while m:p=m&-m;m^=p;J(p,p,k&p,op,0,[BL(p)-1])
 if mv or q:return mv
 for d in R(4):
  s=S(me if(d<2)^t else me&k,d)&em
  while s:u=s&-s;s^=u;o=S(u,d^2);y=BL(o)-1;z=BL(u)-1;qq=u&kr>0;mv.append((me^o|u,op,k&~o|u*((k&o>0)|qq),y<<5|z,2*qq,[y,z]))
 return mv
def neg(b,w,k,t,d,a,be,pc,pl):
 N[0]+=1
 if N[0]>12000:1/0
 if pc>39:return 0
 if pl>60:return V(b,w,k,t)
 l=(b,w,k,t,pc>32);e=d>0 and TT.get(l);y=e and e[3];o=a
 if e and e[0]>=d:
  c,v=e[1:3]
  if c==1:a=max(a,v)
  elif c:be=min(be,v)
  if c<1 or a>=be:return v
 x=G(b,w,k,t,d<1)
 if not x:return V(b,w,k,t,1)if d<1 else pl-99900
 nd=d and d-(len(x)>1);k1,k2=K[pl*2:pl*2+2];v=-I
 if d>0:x.sort(key=lambda m:(m[3]!=y,k1!=m[3]!=k2,-m[4],-H[m[3]<<1|t]))
 for i,m in enumerate(x):
  f=m[4];h=(pc+1)*(f!=1);j=nd+(nd>0<f-1);q=j-(f!=1)*(d>2<i)*(1+(d>4<i>2));g=m[t],m[1-t],m[2],1-t;z=i and d>0
  s=-neg(*g,*((q,-a-1,-a)if z else(j,-be,-a)),h,pl+1)
  if z and s>a and(q<j or s<be):s=-neg(*g,j,-be,-a,h,pl+1)
  if s>v:v,u=s,m[3];a=max(a,v)
  if a>=be:
   if f!=1 and u!=k1:K[pl*2:pl*2+2]=u,k1;H[u<<1|t]+=d*d
   break
 if d>0:len(TT)>150000 and TT.clear();TT[l]=(d,(v<=o)*2+(v>=be),v,u)
 return v
def best(C,sd,pc):
 b,w,k=[sum(1<<i for i in R(32)if C[i]in s)for s in('bB','wW','BW')];t=sd>'b';K[:]=[0]*160;N[0]=0
 for x in H:H[x]>>=1
 z=G(b,w,k,t)
 if not z[1:]:return z[0][5]
 y=z[0][3];a,be=-I,I
 for d in R(1,28):
  try:
   if not a<(s:=neg(b,w,k,t,d,a,be,pc,0))<be:s=neg(b,w,k,t,d,-I,I,pc,0)
   y=TT[b,w,k,t,pc>32][3];a,be=s-35,s+35
   if abs(s)>9e4:break
  except:break
 return[m[5]for m in z if m[3]==y][0]
post=lambda p,j:json.load(U.urlopen(E+p,json.dumps(j).encode()));g=post('/game',{})
while p:=g.get('position'):
 z=p.split()
 try:h=best(*z[:2],int(z[2]))
 except:post('/resign',{'game':g['game']});break
 g=post('/move',{'game':g['game'],'move':''.join(chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in h)})
