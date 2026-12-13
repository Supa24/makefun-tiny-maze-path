import os;p=os.listdir('/input')[0];q=open('/output/'+p[:-3]+'.out','w');a=iter(open('/input/'+p).read().split()[1:])
for l in a:
 r=int(l);w=int(next(a))+1;g='#'.join(next(a)for _ in range(r))+'#'*w;f=v={g.index('S')};e=g.index('E');d=0
 while e not in f and f:f={j for i in f for j in(i-w,i+w,i-1,i+1)if g[j]>'#'}-v;v|=f;d+=1
 print(d if e in f else-1,file=q)