import os,json,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
D=((1,1),(1,-1),(-1,1),(-1,-1))
S=[];J=[]
for s in range(32):
 r=s//4;f=s%4*2+(r&1);a=[];b=[]
 for x,y in D:
  q=r+x;g=f+y;a.append(q*4+(g-(q&1))//2 if 0<=q<8 and 0<=g<8 else -1)
  q=r+2*x;g=f+2*y;b.append(q*4+(g-(q&1))//2 if 0<=q<8 and 0<=g<8 else -1)
 S.append(a);J.append(b)
P=[];Q=[]
for i in range(32):
 r=i//4;f=i%4*2+(r&1);P.append(r*7+min(f,7-f)*2);Q.append((min(f,7-f)+min(r,7-r))*2)
def ev(a,b,c,d,t):
 s=0
 for x,v,T in((a,100,P),(b,200,Q),(c,-100,P),(d,-200,Q)):
  while x:
   y=x&-x;x^=y;i=y.bit_length()-1;s+=v+(T[i] if v>0 else -T[31-i])
 n=a.bit_count()+b.bit_count()+c.bit_count()+d.bit_count()
 m=(a.bit_count()+b.bit_count()*2-c.bit_count()-d.bit_count()*2)*100
 s+=m*(24-n)//40
 return s if t==0 else -s
def jp(B,t,s,k,p,o):
 oc=B[0]|B[1]|B[2]|B[3];fo=B[2]|B[3] if t==0 else B[0]|B[1];e=0
 for q in((0,1) if t==0 else(2,3)) if not k else range(4):
  m=S[s][q];l=J[s][q]
  if m<0 or l<0 or not(fo>>m)&1 or(oc>>l)&1:continue
  e=1;C=B[:];fm=2 if t==0 else 0;fk=3 if t==0 else 1
  if(C[fm]>>m)&1:C[fm]^=1<<m
  else:C[fk]^=1<<m
  mi=0 if t==0 else 2;ki=1 if t==0 else 3;C[mi if not k else ki]^=(1<<s)|(1<<l)
  if not k and((t==0 and l//4==7)or(t==1 and l//4==0)):
   C[mi]^=1<<l;C[ki]^=1<<l;o.append((p+(l,),C))
  else:jp(C,t,l,k,p+(l,),o)
 if not e and len(p)>1:o.append((p,B))
def gn(B,t):
 o=[];mi=0 if t==0 else 2;ki=1 if t==0 else 3;p=B[mi]|B[ki]
 while p:
  y=p&-p;p^=y;s=y.bit_length()-1;jp(B,t,s,(B[ki]>>s)&1,(s,),o)
 if o:return o
 oc=B[0]|B[1]|B[2]|B[3];p=B[mi]|B[ki]
 while p:
  y=p&-p;p^=y;s=y.bit_length()-1;k=(B[ki]>>s)&1
  for q in((0,1) if t==0 else(2,3)) if not k else range(4):
   l=S[s][q]
   if l<0 or(oc>>l)&1:continue
   C=B[:];C[mi if not k else ki]^=(1<<s)|(1<<l)
   if not k and((t==0 and l//4==7)or(t==1 and l//4==0)):
    C[mi]^=1<<l;C[ki]^=1<<l
   o.append(((s,l),C))
 return o
M=100000;TT={};H=[0]*1024;K=[0]*128;ND=0;LIM=20000
class A(Exception):pass
def sr(B,t,dp,al,be,pl,nc):
 global ND
 ND+=1
 if ND>LIM:raise A
 if nc>=40:return 0
 k=(B[0],B[1],B[2],B[3],t);e=TT.get(k)
 if e and e[0]>=dp:
  v,f=e[1],e[2]
  if f==0:return v
  if f==1 and v>al:al=v
  if f==2 and v<be:be=v
  if al>=be:return v
 ms=gn(B,t)
 if not ms:return -M+pl
 if dp<=0:
  cp=[m for m in ms if abs(m[0][0]//4-m[0][1]//4)==2]
  if not cp:return ev(B[0],B[1],B[2],B[3],t)
  ms=cp
 bm=e[3] if e else 0
 ms.sort(key=lambda m:(m==bm,abs(m[0][0]//4-m[0][1]//4)==2,len(m[0]),m[0][0]*32+m[0][-1] in(K[pl*2],K[pl*2+1]),H[m[0][0]*32+m[0][-1]]),reverse=True)
 bs=-M;bb=None;f=2;ao=al
 for m in ms:
  p,C=m;cp=abs(p[0]//4-p[1]//4)==2
  v=-sr(C,1-t,dp-1,-be,-al,pl+1,0 if cp else nc+1)
  if v>bs:bs=v;bb=m
  if v>al:al=v
  if al>=be:
   if not cp:H[p[0]*32+p[-1]]+=dp*dp;K[pl*2+1]=K[pl*2];K[pl*2]=p[0]*32+p[-1]
   break
 if bs<=ao:f=2
 elif bs>=be:f=1
 else:f=0
 TT[k]=(dp,bs,f,bb)
 return bs
def rt(B,t,nc):
 global ND
 ms=gn(B,t)
 if not ms:return None
 if len(ms)==1:return ms[0]
 ND=0;best=ms[0]
 for dp in range(1,13):
  try:
   bs=-M;al=-M;bb=best
   ms.sort(key=lambda m:(m==best,abs(m[0][0]//4-m[0][1]//4)==2,len(m[0]),m[0][0]*32+m[0][-1] in(K[0],K[1]),H[m[0][0]*32+m[0][-1]]),reverse=True)
   for m in ms:
    p,C=m;cp=abs(p[0]//4-p[1]//4)==2
    v=-sr(C,1-t,dp-1,-M,-al,0,0 if cp else nc+1)
    if v>bs:bs=v;bb=m
    if v>al:al=v
   best=bb
  except A:
   break
 return best
def ps(s):
 p=s.split();B=[0,0,0,0]
 for i,ch in enumerate(p[0]):
  if ch!='.':B['bBwW'.index(ch)]|=1<<i
 return B,0 if p[1]=='b' else 1,int(p[2])
def sn(i):
 r=i//4;return chr(97+i%4*2+(r&1))+str(r+1)
def po(o,d):
 q=R.Request(U+o,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(R.urlopen(q))
while True:
 g=po('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  B,t,nc=ps(g['position'])
  m=rt(B,t,nc)
  if not m:
   po('/resign',{'game':g['game']});break
  mv=''.join(sn(x) for x in m[0]);lm=g.get('legal_moves') or []
  if lm and mv not in lm:mv=lm[0]
  g=po('/move',{'game':g['game'],'move':mv})
