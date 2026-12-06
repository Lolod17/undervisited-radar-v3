from json import*
from math import*
from os import getenv,listdir
h=lambda a:sorted(a)[len(a)//2]
x=getenv("MAKEFUN_INPUT_DIR","/input")
o=getenv("MAKEFUN_OUTPUT_DIR","/output")
for f in listdir(x):
 c,e=[],[]
 for g in load(open(x+"/"+f))["games"]:
  y=[log(u)for u in g["daily_visits"]if u]or[0]
  n=len(y);s=n*(n*n-1)/12;a=0;l=h(y[-3:])
  if s:
   m=(n-1)/2;a=sum((i-m)*y[i]for i in range(n))/s;j=max(y[i]-y[i-1]for i in range(1,n))
   if j>1:a=min(a,0);l-=j-1
   elif n>4:l=(l+sum(y)/n+a*m)/2
  v=g["visits"]
  if v<25e3:e+=[(g["id"],a,s,1.5*(1+l-log(1e5-v))+min(15*g["favorites"]/(v+1),1.3)+min(g["avg_session_min"]/15,1.3))]
  else:c+=[a]
 d=h(c or[0])
 r=sorted((-1/(1+exp(-b-(t:=(s*a+40*d)/(s+40))*(23+56*t)-10*d)),i)for i,a,s,b in e)
 k=-sum(p for p,_ in r)
 dump([i for _,i in r[:min(10,round(k)or 1)if r and d>-.018 and r[0][0]<-.22 else 0]],open(o+"/"+f[:-2]+"out","w"))