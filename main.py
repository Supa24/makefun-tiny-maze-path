import re,glob;e,=glob.glob('/input/*');q=open(f'/output/{e[7:-2]}out','w')
for g in re.split('\d+ \d+',open(e).read())[1:]:
 w=g.index('\n',1);g+='#'*w;s,e=map(g.index,'SE');f=v={s};d=0
 while e not in f and f:f={i+o for i in f for o in(1,-1,w,-w)if g[i+o]>'#'}-v;v|=f;d+=1
 print(d*(e in f)or-1,file=q)