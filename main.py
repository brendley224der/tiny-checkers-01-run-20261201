import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
NB=[];MD=[[0]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;w=[]
 for df,dr in D:
  a=l=-1
  x=f+df;y=r+dr
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   a=y*4+(x-y%2)//2
   x+=df;y+=dr
   if 0<=x<8 and 0<=y<8 and (x+y)%2==0:l=y*4+(x-y%2)//2
  w.append((a,l))
  if a>=0 and l>=0:MD[i][l]=a
 NB.append(w)
PM=[0]*32;PK=[0]*32;MI=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 PM[i]=r*6+(4 if 2<=f<=5 else 0)
 PK[i]=int((3-max(abs(f-3.5),abs(r-3.5)))*4)
 MI[i]=(7-r)*4+(f-(7-r)%2)//2
def js(b,i,s,p,pa,re):
 g=False
 for d in (0,1,2,3) if p*p==4 else ((1,3) if s>0 else (0,2)):
  a,l=NB[i][d]
  if a>=0 and l>=0 and b[a]*s<0 and b[l]==0:
   g=True;c=b[a];b[a]=0;b[i]=0
   k=p*p==1 and (l>27 if s>0 else l<4)
   b[l]=p*2 if k else p
   if k:re.append(pa+[l])
   else:js(b,l,s,p,pa+[l],re)
   b[l]=0;b[i]=p;b[a]=c
 if not g and len(pa)>1:re.append(pa)
def gen(b,s):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  r=[];js(b,i,s,p,[i],r)
  if r:cp+=r
  else:
   for d in (0,1,2,3) if p*p==4 else ((1,3) if s>0 else (0,2)):
    a,l=NB[i][d]
    if a>=0 and b[a]==0:qu.append([i,a])
 if cp:cp.sort(key=len,reverse=True);return cp
 qu.sort(key=lambda m:-HI[m[0]][m[1]])
 return qu
def do(b,m):
 p=b[m[0]];b[m[0]]=0;c=[]
 for x,y in zip(m,m[1:]):
  if abs(y//4-x//4)==2:
   q=MD[x][y];c.append((q,b[q]));b[q]=0
 b[m[-1]]=p*2 if p*p==1 and (m[-1]>27 if p>0 else m[-1]<4) else p
 return p,c
def un(b,m,p,c):
 b[m[-1]]=0;b[m[0]]=p
 for q,v in c:b[q]=v
def ev(b):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i];m+=100;n+=1
  elif p==2:t+=300+PK[i];m+=300;n+=1
  elif p==-1:t-=100+PM[MI[i]];m-=100;n+=1
  elif p==-2:t-=300+PK[MI[i]];m-=300;n+=1
  if p==1 and i<4:t+=8
  elif p==-1 and MI[i]<4:t-=8
 return t+m*(24-n)//64
TT={};ND=[0];LM=20000;HI=[[0]*32 for _ in range(32)]
class O(Exception):pass
def sr(b,s,d,a,be,pl,q):
 ND[0]+=1
 if ND[0]>LM:raise O
 if q>=40:return 0
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ms=gen(b,s)
 if not ms:return -99999+pl
 if d<=0:
  v=s*ev(b)+4
  if abs(ms[0][1]//4-ms[0][0]//4)!=2:return v
  if d<=-24:return v
  a=max(a,v)
  for m in ms:
   p,c=do(b,m);t=-sr(b,-s,d-1,-be,-a,pl+1,0);un(b,m,p,c)
   if t>a:a=t
   if a>=be:break
  return a
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 ao=a;bs=None
 for m in ms:
  p,c=do(b,m);t=-sr(b,-s,d-1,-be,-a,pl+1,0 if abs(m[1]//4-m[0]//4)==2 else q+1);un(b,m,p,c)
  if t>a:a=t;bs=m
  if a>=be:break
 if a>=be and bs and abs(bs[1]//4-bs[0]//4)!=2:HI[bs[0]][bs[1]]+=d*d
 TT[k]=(d,a,1 if a>=be else (2 if a==ao else 0),bs)
 return a
def sq(i):
 return chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)
def rt(b,s,lg,q):
 if len(TT)>200000:TT.clear()
 ms=[]
 for x in lg:
  ms.append([(int(x[j+1])-1)*4+(ord(x[j])-97-((int(x[j+1])-1)%2))//2 for j in range(0,len(x),2)])
 if len(ms)==1:return lg[0]
 ms.sort(key=lambda m:(abs(m[1]//4-m[0]//4)!=2,-len(m)))
 ND[0]=0;bm=ms[0]
 for d in (2,4,6,8,10,12):
  try:
   a=-10**9;cu=None
   for m in ms:
    p,c=do(b,m);t=-sr(b,-s,d-1,-10**9,10**9,1,0 if abs(m[1]//4-m[0]//4)==2 else q+1);un(b,m,p,c)
    if t>a:a=t;cu=m
   bm=cu;ms.remove(bm);ms.insert(0,bm)
  except O:break
 return "".join(sq(i) for i in bm)
def post(p,bo):
 r=u.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as ex:sys.exit(f"{p}: {ex}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  f=g["position"].split()
  b=[{"b":1,"B":2,"w":-1,"W":-2}.get(ch,0) for ch in f[0]]
  s=1 if f[1]=="b" else -1
  mv=rt(b,s,g["legal_moves"],int(f[2]))
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
