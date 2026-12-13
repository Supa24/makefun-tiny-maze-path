import os
p=os.listdir('/input')[0]
q=open('/output/'+p[:-3]+'.out','w')
a=iter(open('/input/'+p).read().split()[1:])
for l in a:
 r=int(l);w=int(next(a))+1;g='#'.join(next(a)for _ in[0]*r)+'#'*w;i=g.index;f=v={i('S')};e=i('E');d=0
 while f and e not in f:f={j for i in f for j in(i-1,i+1,i-w,i+w)if g[j]!='#'}-v;v|=f;d+=1
 print(d*(e in f)or-1,file=q)
