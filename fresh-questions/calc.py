import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(1); N=2_000_000
def pert(a,m,b,n):
    al=1+4*(m-a)/(b-a); be=1+4*(b-m)/(b-a); return a+(b-a)*rng.beta(al,be,n)
def tri(a,m,b,n): return rng.triangular(a,m,b,n)
print("== Q1 solar")
t=np.arange(1,26)
def solar(g):
    g=np.atleast_1d(np.asarray(g,float))[:,None]
    return (800*(0.995*(1+g))**(t-1)*1.05**(25-t)).sum(-1)
fund=13000*1.05**25
print("fund",fund,"solar plan",solar(0.03)[0],"ahead",solar(0.03)[0]-fund)
print("break-even g",brentq(lambda g: solar(g)[0]-fund,-0.2,0.2))
for nm,d in (("tri",tri(0,0.03,0.06,400000)),("pert",pert(0,0.03,0.06,400000))):
    a=solar(d)-fund; print(nm,"mean ahead",a.mean(),"P>0",(a>0).mean())
print("== Q2 ice cream")
m=5.5*0.98-1.4
print("margin",m,"BE plan",(9000+180*78)/(78*m))
for nm,dl,f in (("pert",pert(5,12,30,N),pert(0.6,1.0,1.2,N)),("tri",tri(5,12,30,N),tri(0.6,1.0,1.2,N))):
    days=90-dl; need=(9000+180*days)/(days*f*m)
    print(nm,"cones for 90%",np.quantile(need,0.9))
print("== Q3 test market")
ps,se,sp=0.5,0.8,0.9; W,L,C=3e6,-2e6,2e5
now=ps*W+(1-ps)*L; pp=ps*se+(1-ps)*(1-sp)
spos=ps*se/pp; sneg=ps*(1-se)/(1-pp)
lp=spos*W+(1-spos)*L; ln=sneg*W+(1-sneg)*L
withtest=pp*max(lp,0)+(1-pp)*max(ln,0)
print("now",now,"P(pos)",pp,"P(S|pos)",spos,"P(S|neg)",sneg,"EV|pos",lp,"EV|neg",ln,"test net",withtest-C,"worth",withtest-max(now,0))
print("== Q4 gyms")
for nm,s in (("pert",pert(60,120,180,N)),("tri",tri(60,120,180,N))):
    print(nm,"P(s>75)",(s>75).mean())
print("none",500*40,"me alone",620*40-3000,"other",380*40,"both",540*40-3000)
print("== Q5 lease vs buy")
r=0.0649/12; pay=38000*r/(1-(1+r)**-60); d=0.04/12
pvf=lambda x:(1-(1+d)**-60)/d*x
pvbuy=pvf(pay); resale=lambda f:38000*f/(1+d)**60
lease=2500+pvf(449)
print("payment",pay,"PV pay",pvbuy,"PV resale",resale(0.45),"buy net",pvbuy-resale(0.45),"lease",lease,"buy-lease",pvbuy-resale(0.45)-lease)
print("resale where equal",brentq(lambda f: pvbuy-resale(f)-lease,0,1))
for nm,f in (("pert",pert(.35,.45,.55,N)),("tri",tri(.35,.45,.55,N))):
    print(nm,"P(buy cheaper)",((pvbuy-resale(f))<lease).mean())
