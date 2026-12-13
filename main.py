O=open;from os import*
e=getenv;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(i)[0];a=O(i+'/'+f).read().split();p=1;r=''
for _ in range(int(a[0])):
 h,w=map(int,a[p:p+2]);w+=1;g='\n'.join(a[p+2:p+2+h]);p+=h+2
 s=g.find('S');d=[-1]*len(g);d[s]=0;q=[s]
 for x in q:
  for y in x-w,x+w,x-1,x+1:
   if 0<=y<len(g)and g[y]>'#'and d[y]<0:d[y]=d[x]+1;q+=y,
 r+=str(d[g.find('E')])+'\n'
O(o+'/'+f[:-2]+'out','w').write(r)
