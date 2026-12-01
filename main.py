import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
def P(p,b):
 q=u.Request(U+p,json.dumps(b).encode())
 try:
  with u.urlopen(q)as r:return json.load(r)
 except:sys.exit()
N=[];J=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);n=[];j=[]
 for a in(1,-1):
  for b in(1,-1):
   r1=r+a;f1=f+b
   if 0<=r1<8 and 0<=f1<8:
    n.append((r1*4+(f1>>1),a>0))
    r2=r1+a;f2=f1+b
    if 0<=r2<8 and 0<=f2<8:j.append((r2*4+(f2>>1),r1*4+(f1>>1),a>0))
 N.append(tuple(n));J.append(tuple(j))
HM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
HK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
def nm(s):return F[(s&3)*2+(s//4&1)]+str(s//4+1)
def ps(p):
 a=p.split();z=[0,0,0,0]
 for i,x in enumerate(a[0]):
  if x!='.':z['bBwW'.index(x)]|=1<<i
 return(*z,1-(a[1]=='b'))
def dfs(s,mm,mk,om,ok,sd,ph,cp,ou,kg,pm):
 f=False
 for d,j,up in J[s]:
  if not kg and up!=(sd==0):continue
  if not((om|ok)>>j&1)or(cp>>j)&1:continue
  if((om|ok)&~cp)>>d&1:continue
  if((mm|mk)&~pm)>>d&1:continue
  f=True;nc=cp|(1<<j);np=ph+(d,);mp=pm|(1<<d)
  if not kg and((sd==0 and d>=28)or(sd==1 and d<4)):ou.append((np,nc))
  else:dfs(d,mm,mk,om,ok,sd,np,nc,ou,kg,mp)
 if not f and len(ph)>1:ou.append((ph,cp))
def cp(bm,bk,wm,wk,sd):
 ou=[]
 if sd==0:mm,mk,om,ok=bm,bk,wm,wk
 else:mm,mk,om,ok=wm,wk,bm,bk
 pc=mm|mk
 while pc:
  x=pc&-pc;s=x.bit_length()-1;pc^=x
  dfs(s,mm,mk,om,ok,sd,(s,),0,ou,(mk>>s)&1,1<<s)
 return ou
def qu(bm,bk,wm,wk,sd):
 ou=[]
 if sd==0:mm,mk,om,ok=bm,bk,wm,wk
 else:mm,mk,om,ok=wm,wk,bm,bk
 oc=bm|bk|wm|wk;pc=mm|mk
 while pc:
  x=pc&-pc;s=x.bit_length()-1;pc^=x;kg=(mk>>s)&1
  for d,up in N[s]:
   if not kg and up!=(sd==0):continue
   if(oc>>d)&1:continue
   ou.append(((s,d),0))
 return ou
def gn(bm,bk,wm,wk,sd):
 c=cp(bm,bk,wm,wk,sd)
 return c if c else qu(bm,bk,wm,wk,sd)
def ap(bm,bk,wm,wk,sd,m):
 ph,cs=m;fr,to=ph[0],ph[-1]
 if sd==0:
  if(bk>>fr)&1:return bm,bk^(1<<fr)|(1<<to),wm&~cs,wk&~cs
  if to>=28:return bm^(1<<fr),bk|1<<to,wm&~cs,wk&~cs
  return bm^(1<<fr)|(1<<to),bk,wm&~cs,wk&~cs
 if(wk>>fr)&1:return bm&~cs,bk&~cs,wm,wk^(1<<fr)|(1<<to)
 if to<4:return bm&~cs,bk&~cs,wm^(1<<fr),wk|1<<to
 return bm&~cs,bk&~cs,wm^(1<<fr)|(1<<to),wk
def ev(bm,bk,wm,wk,sd):
 a=p=n=0
 for m,v,T,g in((bm,100,HM,0),(bk,130,HK,0),(wm,-100,HM,1),(wk,-130,HK,1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;a+=v;p+=T[q^g*31]*(1-2*g);n+=1
 s=a+p+a*(24-n)//96
 return s if sd==0 else -s
ND=[0];BD=3.25e4;TT={}
class S(Exception):pass
def qs(bm,bk,wm,wk,sd,a,be,pl):
 ND[0]+=1
 if ND[0]>=BD:raise S
 c=cp(bm,bk,wm,wk,sd)
 if not c:
  if not qu(bm,bk,wm,wk,sd):return-10000+pl
  return ev(bm,bk,wm,wk,sd)
 bs=-99999
 for mv in c:
  nb=ap(bm,bk,wm,wk,sd,mv)
  sc=-qs(nb[0],nb[1],nb[2],nb[3],1-sd,-be,-a,pl+1)
  if sc>bs:bs=sc
  if sc>a:a=sc
  if a>=be:break
 return bs
def sr(bm,bk,wm,wk,sd,dp,a,be,pl):
 ND[0]+=1
 if ND[0]>=BD:raise S
 if dp<=0:return qs(bm,bk,wm,wk,sd,a,be,pl)
 k=(bm,bk,wm,wk,sd);e=TT.get(k)
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=gn(bm,bk,wm,wk,sd)
 if not mv:return-10000+pl
 if e and e[3]in mv:mv.remove(e[3]);mv.insert(0,e[3])
 bs=-99999;bmv=None;ao=a
 for m in mv:
  nb=ap(bm,bk,wm,wk,sd,m)
  sc=-sr(nb[0],nb[1],nb[2],nb[3],1-sd,dp-1,-be,-a,pl+1)
  if sc>bs:bs=sc;bmv=m
  if sc>a:a=sc
  if a>=be:break
 fl=2 if bs<=ao else 1 if bs>=be else 0
 TT[k]=(dp,bs,fl,bmv)
 return bs
def bv(bm,bk,wm,wk,sd):
 ND[0]=0;best=None
 try:
  for dp in range(1,30):
   mv=gn(bm,bk,wm,wk,sd)
   if not mv:return None
   bs=-99999;a=-99999;be=99999;bb=None
   for m in mv:
    nb=ap(bm,bk,wm,wk,sd,m)
    sc=-sr(nb[0],nb[1],nb[2],nb[3],1-sd,dp-1,-be,-a,1)
    if sc>bs:bs=sc;bb=m
    if sc>a:a=sc
   if bb:best=bb
 except S:pass
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b,c,d,sd=ps(g["position"])
  m=bv(a,b,c,d,sd)
  if m is None:g=P("/resign",{"game":g["game"]});break
  g=P("/move",{"game":g["game"],"move":"".join(nm(x)for x in m[0])})
