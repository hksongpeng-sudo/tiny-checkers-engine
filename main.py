import json as J,os,urllib.request as u
S=[-1]*128;U=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:U[q*4+d]=x*4+(y>>1)
C=(15<<28,15)
M=[ord(c)-70 for c in 'ENJNFFFEGKKHJMMILPPMQTTPUVVVFFFE']
K=[ord(c)-70 for c in '@FICFLICFLOILROIIORLIOLFCILFCIF@']
def E(b,w,k,s):
 t=0;p=0
 for m,v in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;z=q if v>0 else 31-q
   if k>>q&1:t+=v*200;p+=v*K[z]
   else:t+=v*100;p+=v*M[z]
 v=t+p+t*(24-b.bit_count()-w.bit_count())//96
 return v if s==0 else -v
def A(a,e,z,x,v,c):
 p=a|(e<<5)|(z<<10)
 if (p,x) not in zip(v,c):v.append(p);c.append(x)
def W(a,q,g,f,n,o,t,z,r,v,c):
 y=0
 for d in range(f,n+1):
  e=U[q*4+d]
  if e<0 or o>>e&1:continue
  h=S[q*4+d]
  if not t>>h&1:continue
  y=1;x=z|(1<<h)
  if not g and r>>e&1:A(a,e,1,x,v,c)
  else:W(a,e,g,f,n,o&~(1<<h),t&~(1<<h),x,r,v,c)
 if not y and z:A(a,q,0,z,v,c)
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;r=C[s];v=[];c=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  g=k>>q&1;f=0 if g else(0 if s==0 else 2);n=3 if g else(1 if s==0 else 3)
  W(q,q,g,f,n,o&~l,t,0,r,v,c)
 if v:return v,c
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  g=k>>q&1;f=0 if g else(0 if s==0 else 2);n=3 if g else(1 if s==0 else 3)
  for d in range(f,n+1):
   e=S[q*4+d]
   if e>=0 and not o>>e&1:
    v.append(q|(e<<5)|((0 if g else r>>e&1)<<10));c.append(0)
 return v,c
def Z(b,w,k,s,f,t,h,c):
 u=b if s==0 else w;v=w if s==0 else b
 a=(u&~(1<<f))|(1<<t);d=v&~h;e=k&~(1<<f)&~h
 if k>>f&1 or c:e|=1<<t
 return (a,d,e) if s==0 else (d,a,e)
T={};D2=[0]*256;Y=[0]*2048;N=[0];L=15000
class X(Exception):pass
def F(b,w,k,s,d,a,e,p,q):
 N[0]+=1
 if N[0]>L:raise X
 if q>=40:return 0
 y=b|(w<<32)|(k<<64)|(s<<96);t=T.get(y)
 if t and t[0]>=d:
  _,g,o,m=t
  if g==1:return o
  if g==2 and o>a:a=o
  elif g==3 and o<e:e=o
  if a>=e:return o
 v,c=G(b,w,k,s)
 if not v:return -100000+p
 if d<=0 and not any(c):return E(b,w,k,s)
 m=t[3] if t else -1;A0=a
 o=sorted(range(len(v)),key=lambda i:-(1000000 if v[i]==m else(10000+c[i].bit_count()*100 if c[i] else Y[s*1024+(v[i]&1023)]+(5000 if v[i]==D2[p*2] or v[i]==D2[p*2+1] else 0))))
 B=-100001;bp=-1;bc=0
 for i in o:
  x=v[i];h=c[i]
  nb,nw,nk=Z(b,w,k,s,x&31,(x>>5)&31,h,(x>>10)&1)
  sc=-F(nb,nw,nk,1-s,d-1 if d>0 else 0,-e,-a,p+1,0 if h else q+1)
  if sc>B:B=sc;bp=x;bc=h
  if sc>a:a=sc
  if a>=e:
   if not h:
    if D2[p*2]!=x:D2[p*2+1]=D2[p*2];D2[p*2]=x
    Y[s*1024+(x&1023)]+=d*d+1
   break
 T[y]=(d,3 if B<=A0 else(2 if B>=e else 1),B,bp)
 return B
def R(b,w,k,s,d,q):
 v,c=G(b,w,k,s)
 if len(v)==1:return v[0],c[0],0
 B=-100001;bp=-1;bc=0;a=-100001
 o=sorted(range(len(v)),key=lambda i:-(c[i].bit_count()*100+(50 if v[i]>>10&1 else 0)))
 for i in o:
  x=v[i];h=c[i]
  nb,nw,nk=Z(b,w,k,s,x&31,(x>>5)&31,h,(x>>10)&1)
  sc=-F(nb,nw,nk,1-s,d-1,-100001,-a,1,0 if h else q+1)
  if sc>B:B=sc;bp=x;bc=h
  if sc>a:a=sc
 return bp,bc,B
def P(o):
 z=o.split();s=z[0];b=w=k=0
 for i,ch in enumerate(s):
  if ch in 'bB':b|=1<<i
  elif ch in 'wW':w|=1<<i
  if ch.isupper():k|=1<<i
 return b,w,k,0 if z[1]=='b' else 1,int(z[2])
def I(n):
 return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def V(m):
 z=0;o=[m[i:i+2] for i in range(0,len(m),2)]
 for i in range(len(o)-1):
  a=o[i];c=o[i+1]
  if abs(int(c[1])-int(a[1]))==2:z|=1<<(((int(a[1])+int(c[1]))//2-1)*4+(((ord(a[0])+ord(c[0]))//2-97)>>1))
 return z
def H(b,w,k,s,q,lg):
 v,c=G(b,w,k,s);N[0]=0;bp=-1;bc=0;d=1
 try:
  while d<=12:
   bp,bc,_=R(b,w,k,s,d,q);d+=1
   if N[0]>L:break
 except X:pass
 f=bp&31;g2=(bp>>5)&31;z=None
 for m in lg:
  if I(m[:2])==f and I(m[-2:])==g2:
   if V(m)==bc:return m
   if z is None:z=m
 return z or lg[0]
U2=os.environ.get("MAKEFUN_ENV_URL")
def O(p,y):
 return J.load(u.urlopen(u.Request(U2+p,J.dumps(y).encode())))
while 1:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=P(g["position"])
  g=O("/move",{"game":g["game"],"move":H(b,w,k,s,q,g["legal_moves"])})
