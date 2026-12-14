import os,glob
from collections import deque
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
p=glob.glob(I+'/*')[0];w=open(p).read().split()
o=[];i=1
for _ in range(int(w[0])):
 r=int(w[i]);c=int(w[i+1]);gs=w[i+2:i+2+r];i+=2+r
 s=[(a,b.find('S'))for a,b in enumerate(gs)if'S'in b][0]
 g=[list(x)for x in gs]
 q=deque([(s,0)]);B=-1
 while q and B<0:
  (x,y),n=q.popleft()
  for X,Y in(x+1,y),(x-1,y),(x,y+1),(x,y-1):
   if 0<=X<r and 0<=Y<c:
    t=g[X][Y]
    if t=='E':B=n+1;break
    if t=='.':g[X][Y]='#';q.append(((X,Y),n+1))
 o+=B,
n=p.split('/')[-1][:-3]
open(O+'/'+n+'.out','w').write('\n'.join(map(str,o))+'\n')
