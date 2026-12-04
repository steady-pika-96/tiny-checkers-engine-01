import json,os,sys
from urllib.request import*
from urllib.error import*
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
V=((1,-1),(1,1),(-1,-1),(-1,1))
def X(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and r%2==f%2 else -1
N=[];M={};Q=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;a=[]
 Q+=["abcdefgh"[f]+str(r+1)]
 for x,y in V:
  j=X(r+x,f+y);k=X(r+2*x,f+2*y);a+=[j]
  if j>=0 and k>=0:M[i,k]=j
 N+=[a]
def G(B,s):
 A=[];C=[]
 def J(i,p,t):
  for d in range(4)if p.isupper()else range(2*s,2+2*s):
   j=N[i][d]
   if j>=0:
    q=B[j]
    if q!="."and q.lower()!=p.lower():
     k=N[j][d]
     if k>=0 and B[k]==".":
      B[i]=".";B[j]=".";B[k]=p
      if p in"bw"and k//4==(7 if p=="b"else 0):B[k]=p.upper();C.append(t+(k,))
      else:
       z=len(C);J(k,p,t+(k,))
       if len(C)==z:C.append(t+(k,))
      B[i]=p;B[j]=q;B[k]="."
 for i,p in enumerate(B):
  if p!="."and p.lower()=="bw"[s]:
   for d in range(4)if p.isupper()else range(2*s,2+2*s):
    j=N[i][d]
    if j>=0 and B[j]==".":A.append((i,j))
   J(i,p,(i,))
 return C or A
def P(B,m):
 C=B.copy();p=C[m[0]]
 for a,b in zip(m,m[1:]):
  C[a]="."
  if (a,b)in M:C[M[a,b]]="."
 if p=="b"and m[-1]>27 or p=="w"and m[-1]<4:p=p.upper()
 C[m[-1]]=p
 return C
def E(B,s):
 t=32-B.count(".");v=0
 for i,p in enumerate(B):
  if p==".":continue
  r=i//4 if p=="b"else 7-i//4
  v+=(100+5*r+2*r*r if p in"bw"else 300+(10-t)*6*(t<11)+3*(11<i<20))*(1 if p in"bB"else-1)
 return -v if s else v
def O(B,A):
 A.sort(key=lambda m:(-len(m),-sum(300 if B[M[x,y]].isupper()else 100 for x,y in zip(m,m[1:])if (x,y)in M),not((B[m[0]]=="b"and m[-1]>27)or(B[m[0]]=="w"and m[-1]<4))))
n=0;T=0;C=11000
def S(B,s,d,a,b,h):
 global n,T
 if n>=C:raise StopIteration
 n+=1;T+=T<2600000
 if h>=40:return E(B,s)//16
 A=G(B,s)
 if not A:return-10000-d
 if d<1 and (A[0][0],A[0][1])not in M:return E(B,s)
 O(B,A);v=-11000
 for m in A:
  z=-S(P(B,m),1-s,d-1,-b,-a,0 if (m[0],m[1])in M else h+1)
  if z>v:v=z
  if z>a:a=z
  if a>=b:return v
 return v
def Z(pos,legal):
 global n,T,C
 if len(legal)==1:return legal[0]
 B=list(pos[:32]);s=pos[33]=="w";h=int(pos[35:]);A=G(B,s)
 L=["".join(Q[i]for i in m)for m in A]
 if sorted(L)!=sorted(legal):
  A=[tuple(Q.index(x[i:i+2])for i in range(0,len(x),2))for x in legal]
  return legal[max(range(len(A)),key=lambda i:E(P(B,A[i]),s))]
 O(B,A);best="".join(Q[i]for i in A[0]);C=max(1500,min(11000,2600000-T));n=1;T+=T<2600000
 for d in range(1,11):
  try:
   z=-11000
   for j,m in enumerate(A):
    v=-S(P(B,m),1-s,d-1,-11000,-z,0 if (m[0],m[1])in M else h+1)
    if v>z:z=v;k=j
   best="".join(Q[i]for i in A[k])
  except StopIteration:break
 return best
def post(path,body):
 try:
  with urlopen(Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"}))as r:return json.load(r)
 except HTTPError as e:sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":Z(g["position"],g["legal_moves"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
