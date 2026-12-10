from bisect import*
from glob import*
p,=glob("/input/*")
d=map(int,open(p).read().split())
w=open(p.replace("in","out"),"w").write
for _ in" "*next(d):
 t=[]
 for _ in" "*next(d):j=bisect_left(t,x:=next(d));t[j:j+1]=x,
 w(f"{len(t)}\n")
