import os,glob;os.makedirs('/output',511,1)
for f in glob.glob('/input/*.in'):
 t=open(f).read().split();o,i='',1
 for _ in[0]*int(t[0]):
  r,w=map(int,t[i:(i:=i+2)]);w+=2;g='#'+'##'.join(t[i:i+r])+'#';i+=r;s,e=map(g.find,'SE');v={j for j,x in enumerate(g)if x!='#'}-{s};q,d={s},0
  while q and e not in q:q={p+a for p in q for a in(-1,1,-w,w)}&v;v-=q;d+=1
  o+=f'{[d,-1][not q]}\n'
 open(f'/output/{f[7:-3]}.out','w').write(o)