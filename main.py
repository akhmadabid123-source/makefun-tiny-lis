from bisect import*
from glob import glob
f=glob('/input/*')[0];a=map(int,open(f).read().split());next(a);o=''
for n in a:
 d=[]
 for _ in range(n):x=next(a);i=bisect_left(d,x);d[i:i+1]=x,
 o+=f'{len(d)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
