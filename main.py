from bisect import*
import os
os.umask(0)
n=os.listdir('/input')[0]
d=map(int,open('/input/'+n).read().split())
o=[]
for _ in range(next(d)):
 c=next(d)
 a=[]
 for _ in range(c):
  x=next(d)
  j=bisect_left(a,x)
  a[j:j+1]=[x]
 o+=len(a),
open('/output/'+n[:-3]+'.out','w').write('\n'.join(map(str,o)))
