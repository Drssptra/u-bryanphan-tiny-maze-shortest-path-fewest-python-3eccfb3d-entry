from glob import*
f=glob('/input/*')[0]
a=open(f).read().split()
w=open('/output/'+f[7:-2]+'out','w').write
i=1
while i<len(a):
 R,C=map(int,a[i:i+2]);i+=2;C+=1
 g='#'*C+'#'.join(a[i:i+R])+'#'*C;i+=R
 s={g.find('S')};v=s;e=g.find('E');d=0
 while s and e not in s:
  d+=1;s={p+o for p in s for o in(1,-1,C,-C)if g[p+o]!='#'}-v;v|=s
 w(f'{d*(e in s)or-1}\n')
