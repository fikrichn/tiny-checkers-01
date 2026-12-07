import base64,os,json as j,urllib.request as u
F=2**32-1;M=235802126;K=M<<3;T,H,Q={},{},{};N=[0,0];B=int.bit_count;L=int.bit_length;I=9**9;R=range;O=*R(4),;_=90000;r=base64.b85decode('h=_@bhKh-dhKYEHi+724Y#{?4SWq}9g9Sjwgkfpy2pLOGrPi`bG+AT{qzcKnhgy0|C5RX-N1kL92Ii%mY0|_~(QyM}iGc`VM#+-0o|4!4O9-s5ROzcqJ`RQ$ARGh&SW0EuQPnk&5C|5Luq1LzrF5OroRnrk3=;{0f@X<=gkpp+D*%9BB{g)*B{?1?RzZ=75iUz9JfjU0lSTv>l$dEjJk*#)$ts;XE<u7ADKh#zg|b65%SYTnWvrD~BBd-yRs;ADCI$m=6av=x2nB0NiAEIYZK-9XWn`~MOD3>jj5>iZ96?MV!b=t+)i_YPeN45Ib*)0rDFA@Lz-!<@OB8UL4df#T#K3^bUdnonWVGp(lFK5(g#1iVfI%QeHV1~oU@J$qs9#iYQ817;)U1OhK_WWXK-KmjeC!YyOQRN<0It)-ZcEd|$k1F&1Pn|OgJ+1IXdH{eERn1U2g&quPD<CU39+V(D@rga3_T1gIYUXT2ovRk(BxmD$u6k+sYYXPFqsA^nFu_G2vZSfMZsMbqliu+xQ|9<VH6llh9wxtg9Qfxq+vo~(lsz8GooQn6bopT<)i');W=[0]*128;x=int.from_bytes(r[16:]);v=8;A=sum(r[k]+80<<9*k for k in R(8));S=lambda p:p<<4&F,lambda p:(p&M)<<3|(p&K)<<5&F,lambda p:p>>4,lambda p:(p&M)>>5|(p&K)>>3;D=lambda v,c:(v,v*(40-c)>>4)[-_<v<_>c>24]
for i in R(1024):q=L(x&-x);x>>=q;v+=q-1^-(x&1);v&=15;x>>=1;W[i&127]+=v-8<<i//128*9
def V(b,w,k,t,z=0):
 if t:b,w=w,b
 if b*w<1:return(b>0 or-1)*99999
 g=b&k
 if z>0==any(S[d]((g,b)[d>>1==t])&~b&~w for d in O):return-99900
 n=w&k;a=A;q=-1;s=0
 for p in b^g,g,w^n,n:
  while p:a+=W[q+L(h:=p&-p)^31*t];p^=h
  q+=32
 for o in r[8:16]:x=(a&511)-208;a>>=9;s+=(x>0)*min(x,64)*(o-128)
 return s//4+((B(b)-B(w))*100+(B(g)-B(n))*65)*(88-B(b|w))//64
def G(b,w,k,t,q=0):
 if t:b,w=w,b
 E=F^b^w;g=b&k;v=[];r=15<<28-28*t;m=0;z=2*t,2*t+1;D=(z,O)[g>0]
 for d in D:m|=(g,b)[d>>1==t]&S[d^2](S[d^3](E)&w)
 if m:
  def J(p,o,c,l):
   f=0;h=c^s and p&r>0==K
   for d in(z,O)[K]*(h<1):
    if(a:=S[d](p))&o and(u:=S[d^1](a)&(E|s)):f=1;J(u,o^a,c|a,l+[L(u)-1])
   if c^s>0==f:v.insert(I*(h<1),(b^s|p,o,k&~c|p*(K|h),l[0]<<5|l[-1],1,l))
  while m:s=m&-m;m^=s;K=k&s>0;J(s,w,s,[L(s)-1])
 for d in D*(q<1>len(v)):
  s=S[d]((g,b)[d>>1==t])&E
  while s:j=S[d^2](u:=s&-s);s^=u;K=k&j>0;c=u&r>0==K;x=L(j)-1;y=L(u)-1;v+=[(b^j|u,w,k&~j|u*(K|c),x<<5|y,2*c,[x,y])]
 return v
def Z(P,d,a,E,c,p,q=0,x=0):
 t=P[3];N[0]+=1;1/(N[0]<=9<<15)
 if c>39 or p>60:return c<40 and V(*P)
 y=P,(c>24)*c>>2;e=d>0==x;b,k,w,M=e and T.get(y)or(0,)*4
 if b>=d>0:
  v=w-p*(w>_)+p*(w<-_)
  if k<2:a=max(a,v)
  elif v<E:E=v
  if k<1 or a>=E:return v
 if not(J:=G(*P,d<1)):return d and p-99900 or D(V(*P,1),c)
 O=a;C=J[0][4]&1;W=I;A=0;j=len(J)>1
 if E-a+C+x<2>0<d<4 and-_<E<_ and((W:=D(V(*P),c))-140*d>=E or W+200<=a and d+any(m[4]for m in J)<2):return W
 if p*j*(k<2)*(4<d<b+4)*(-_<w<_)and(A:=Z(P,d-1>>1,(r:=max(-_,w-2*d))-1,r,c,p,q,M)<r)<1 and r>=E:return r
 d-=d>3>0==M|C|x;n=d and d-j;U=H.get;X,Y=U(~p,(0,0));q=q<<1|t;J.sort(key=lambda m:((u:=m[3])!=M,C and(B(m[1]),-B(m[2]&m[0]))or(-m[4],u!=X,u!=Y,u!=Q.get(q),-U(u<<1|t,0))));v=-I;z=[];l=-~c*(C<1);i=-1
 for m in J:
  i+=1;u,f=m[3:5]
  if u==x or i>0==f<3-d and W+130*d<=a<_ and-_<a:continue
  h=n+(n>0<f-1)+(u==M)*A;g=m[t],m[1-t],m[2],1-t;r=h-(f<1)*((d>2<i)+(d>4<i-2));z+=[u]
  if i*d<1 or(s:=-Z(g,r,~a,-a,l,p+1,u))>a and(r<h or s<E):s=-Z(g,h,-E,-a,l,p+1,u)
  if s>v:
   v,o=s,u
   if p<1<=s-a:N[1]=u
   if(a:=max(a,v))>=E:
    if f-1:
     if u-X:H[~p]=u,X
     Q[q]=u;j=min(400,d*d)
     for h in z:r=U(k:=h<<1|t,0);H[k]=r+j-2*j*(h!=u)-r*j//8192
    break
 if e and(d>=b or O<v<E):T[y]=d,(v<=O)*2+(v>=E),v+p*(v>_)-p*(v<-_),v<=O and M or o
 return v
def best(C,t,c):
 for x in[*H]:
  if x<0:del H[x]
  else:H[x]=H[x]+(H[x]<0)>>1
 len(T)>>17 and T.clear();N[0]=0;P=*[sum((m>>C[i]&1)<<i for i in R(32))for m in(6,24,20)],t;J=G(*P);M=J[0][3]
 try:
  for d in R(1,28*(len(J)>1)):
   N[1]=0;l=30;a,E=d<4 and(-I,I)or(s-l,s+l)
   while not a<(s:=Z(P,d,a,E,c,0))<E:a-=l*(s<=a);E+=l*(s>a);l*=2
   M=T[P,(c>24)*c>>2][3]
   if s*s>_*_:break
 except:M=N[1]or M
 return[m[5]for m in J if m[3]==M][0]
U=os.getenv('MAKEFUN_ENV_URL');P=lambda p,**d:j.load(u.urlopen(u.Request(U+p,j.dumps(d).encode(),{'Content-Type':'application/json'})))
while U and(s:=(g:=P('/game'))['status'])!='done':
 if s=='your_move':p,s,c=g['position'].split();P('/move',game=g['game'],move=''.join('acegbdfh'[i&7]+str(i//4+1)for i in best([*map('.bBwW'.find,p)],s>'b',int(c))))
