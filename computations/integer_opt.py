"""Global integer maxima for the three finite examples of MO 441947.
Only exact integer/rational operations. See the paper for the proof.
Run with Python 3.10+ from this directory.
"""
from fractions import Fraction as Q
from math import comb
from family_exact import check,finite,show
from functools import lru_cache

@lru_cache(maxsize=None)
def integ(t,k=-1):
    # exp(-t) when k=-1, or integral of x^(2k) (1-x^2) exp(-t x^2)
    # on [0,1]. Terms decrease from i=4. Truncate after terms 39 and 40.
    check(Q(0)<=t<=4)
    term=Q(1)
    s=Q(0)
    for i in range(41):
        if k<0:s+=term
        else:s+=term*2/((2*i+2*k+1)*(2*i+2*k+3))
        if i==39:lo=s
        term*=-Q(t)/(i+1)
    check(0<lo<=s)
    return lo,s

def tail(d,x,b,best):
    # W(d) is a minimum, so using ANY x in (0,1] is an upper bound.
    check(0<x<=1 and 0<b<1 and d>0)
    u=x*x
    p=(1-u)*integ(d*u)[1]
    check(0<p<1)
    r=x/(1-p)/(2*integ(d,0)[0])
    check(r*r<best*best*b,'tail bound '+str(d))
    print('Endpoint d =',d,'has R(d) <',show(r+Q(1,10**14),14))

def small(best):
    # For A=10 and 101<=n<=399, exact polynomial integration and
    # a single upper bound on the minimum suffice. Bisection simply
    # selects a useful trial x. Only the final inequality matters.
    worst=Q(0)
    for n in range(101,400):
        if n==188:continue
        B=100
        check(2*(B-1)**n < B**n and 4*n>B-1)
        J=sum(Q(4*comb(n,i),(-B)**i*(2*i+1)*(2*i+3)) for i in range(n+1))
        check(J>0)
        l,r=Q(0),Q(1)
        for _ in range(22):
            x=(l+r)/2
            u=x*x
            v=(1-u/B)**n
            if (1+u+2*n*u*(1-u)/(B-u))*v>1:l=x
            else:r=x
        val=x/(1-(1-u)*v)/J
        check(val<best,'competitor n='+str(n))
        if val>worst:worst,close=val,n
    print('All 298 other exponents in [101,399] ruled out.')
    print('Largest upper bound occurs at',close,'and is below',show(worst+Q(1,10**15),15))

lam=Q(1,10000)
b=1-lam

def contact(a,c):
    # Give two explicit test points for the positive zero of B(d,u,lambda).
    # For a<=d<=c and 0<=lambda<=1/10000 the zero lies between l and r.
    x,y=Q(1,4),Q(3,4)
    for _ in range(16):
        z=(x+y)/2
        if (1+z+2*a*z*(1-z))*integ(c*z/b)[0]>1:x=z
        else:y=z
    l=x
    x,y=Q(1,4),Q(3,4)
    for _ in range(16):
        z=(x+y)/2
        if (1+z+2*c*z*(1-z)/b)*integ(a*z)[1]<1:y=z
        else:x=z
    r=y
    check(0<l<r<1)
    check((1+l+2*a*l*(1-l))*integ(c*l/b)[0]>1)
    check((1+r+2*c*r*(1-r)/b)*integ(a*r)[1]<1)
    return l,r

def curvature(a,c):
    l,r=contact(a,c)
    # Rho >= p/(1-p) at contact. Bounds for L_du, L_uu and L_dd.
    rho=1/(2*l*(1/(1-l)+a))
    D=Q(1,2)-(1/b-Q(1,2))*rho
    T=rho*(2*c/(b*(1-r))+c*c/(b*b))-1/(4*r*r)
    V=(r/b)**2*rho*(1+rho)
    check(0<rho<1 and D>0 and T>0)
    check(Q(7,4)<=a<c<=2)
    var=integ(c/b,2)[0]/integ(a,0)[1]-(integ(a,1)[1]/b/integ(c/b,0)[0])**2
    return V-D*D/T-var

def main():
    small_best=finite(10,188)[0]
    tail(Q(1),Q('0.87'),Q(99,100),small_best)
    tail(Q(4),Q('0.505'),Q(99,100),small_best)
    small(small_best)
    print('PASS. The unique maximizing exponent for A=10 is 188.')
    best=Q('0.8955294')
    tail(Q(7,4),Q('0.70'),b,best)
    tail(Q(2),Q('0.667'),b,best)
    cells=128
    top=max(curvature(Q(7,4)+Q(i,4*cells),Q(7,4)+Q(i+1,4*cells)) for i in range(cells))
    print('Number of curvature cells',cells,'rounded-up upper bound x 10^6',-((-top*10**6)//1))
    check(top<=Q(-9526,10**6),'curvature')
    for A,n in [(100,18803),(1000,1880215)]:
        low=finite(A,n)[0]
        check(low>best and Q(7,4)<Q(n-1,A*A)<Q(n+1,A*A)<2)
        check(low>finite(A,n-1)[1] and low>finite(A,n+1)[1])
        print('PASS. The unique maximizing exponent for A='+str(A),'is',n)
if __name__=='__main__':
    main()
