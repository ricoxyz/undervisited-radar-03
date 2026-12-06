import json,math,os
l=math.log;e=os.getenv;d=e("MAKEFUN_INPUT_DIR","/input")
for f in os.listdir(d):
 a=[];g=[]
 for t in[*json.load(open(d+"/"+f)).values()][1]:
  i,*t,v,p,s,m,j=t.values();j=j[-m:];n=len(j);o=j[0]+1;u=h=0
  for r in j:t=o if 2*r>5*o else r+1;o=(o+t)/2;h+=u;u+=l(t)
  h=(n-1)*u-2*h;r=325*h/n**3
  if v<25e3:o=13*p/v+l(s);s=(n-1)/(n+8)*(4+o*(r>1))/5;g+=(3*(u+h/5)/n+l(13e3*m*t*t/v/(1e5-v)**4)+(2+3*(n<2))*o/2+r*s,s,i),
  else:a+=r,
 o=sum(a)/len(a);g=sorted((o*s-t,i)for t,s,i in g);json.dump([i for t,i in g[:(0,2,4+sum(t<4*o for t,i in g[4:8]),10)[(o>-1)+(5*o>-1)+(o>1)]]],open(e("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-2]+"out","w"))