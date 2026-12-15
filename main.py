import os,sys
def f(d):
 a=d.split();p=1;o=[]
 while p<len(a):
  r,c=map(int,a[p:p+2]);p+=2;g='\n'.join(a[p:p+r]);p+=r;w=c+1;s=g.index('S');q=[s];d={s:0};z=-1
  for x in q:
   if g[x]=='E':z=d[x];break
   for y in x+1,x-1,x+w,x-w:
    if 0<=y<len(g)and g[y]not in'#\n'and y not in d:d[y]=d[x]+1;q.append(y)
  o.append(str(z))
 return'\n'.join(o)
try:a=os.listdir('/input')
except:a=[]
if a:
 os.makedirs('/output',exist_ok=1)
 for n in a:open('/output/'+n[:-3]+'.out','w').write(f(open('/input/'+n).read())+'\n')
else:print(f(sys.stdin.read()))