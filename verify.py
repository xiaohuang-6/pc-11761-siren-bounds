"""Independent numerical diagnostics of analytic formulae. Python 3.8+."""
from math import sqrt, exp, expm1, log1p, isclose
from fractions import Fraction as F
from random import Random

def reach(u, v, a, b):
    # Forward reachability by interval addition, no envelope formula.
    l = h = 0
    for i in range(1, len(u)):
        du, dv = u[i]-u[i-1], v[i]-v[i-1]
        lower, upper = (1-b)*max(du, dv), (1+b)*min(du, dv)
        if lower > upper:
            return False
        l = max(l+lower, u[i]-a, v[i]-a)
        h = min(h+upper, u[i]+a, v[i]+a)
        if l > h:
            return False
    return True

def formula(u, v, b):
    L, U = [0], [0]
    for i in range(1, len(u)):
        du, dv = u[i]-u[i-1], v[i]-v[i-1]
        lo, hi = (1-b)*max(du, dv), (1+b)*min(du, dv)
        if lo > hi:
            return None
        L.append(L[-1]+lo)
        U.append(U[-1]+hi)
    req = F(0)
    for i in range(len(u)):
        for j in range(i, len(u)):
            if j == 0:
                continue
            den = 1 if i == 0 else 2
            req = max(req, (max(u[j],v[j])-min(u[i],v[i])-U[j]+U[i])/den,
                      (max(u[i],v[i])-min(u[j],v[j])+L[j]-L[i])/den)
    return req

def exact():
    rng = Random(11761)
    good = bad = 0
    for k in range(1200):
        u, v = [F(0)], [F(0)]
        b = F(rng.randint(1,7),10)
        for j in range(6):
            p, q = rng.randint(1,10), rng.randint(1,10)
            if k % 2:
                q = rng.randint(p, p+2)
            u.append(u[-1]+F(p,50))
            v.append(v[-1]+F(q,50))
        a = formula(u,v,b)
        if a is None:
            assert not reach(u,v,100,b)
            bad += 1
            continue
        assert reach(u,v,a,b) and (a == 0 or not reach(u,v,a*F(99999,100000),b))
        if all(y-x <= w-z for x,y,z,w in zip(u,v,u[1:],v[1:])):
            assert a == max((v[-1]-u[-1])/2,max(y-(1+b)*x for x,y in zip(u,v)))
        good += 1
    print("rational piecewise-linear pairs", good, "finite thresholds,", bad, "incompatible slopes")

def E(z):
    return sqrt(.3*(1+z)**3+.7)

def distance(z,n):
    h = z/n
    chi = h/3*(1+1/E(z)+sum((2+2*(j%2))/E(j*h) for j in range(1,n)))
    return (1+z)*chi

def invert(d,n):
    l,h = 0., 16.
    assert distance(h,n)>d
    for _ in range(52):
        m = (l+h)/2
        if distance(m,n) < d:
            l = m
        else:
            h = m
    return (l+h)/2

def example(n, show):
    b = .05
    r = (1+b)/(1-b)
    if show:
        print("z_low  z_high    dx_high/dx_low  gap/2   gap-b*x_low   slope-only mass shifts (%)")
    out = []
    for z in [0.,.1,.5,1.,2.,4.,8.]:
        d = distance(z,n)
        t = invert(r*d,n) if z else 0.
        x,y = log1p(z),log1p(t)
        R = r*(d+(1+z)**2/E(z))/(r*d+(1+t)**2/E(t))
        assert 1-1e-11 <= R <= r+1e-11
        assert abs((1+b)/R-1) <= b+1e-11
        assert abs(distance(t,n)-r*d) < 1e-11
        common = (1+b)*x
        assert isclose((1+z)*exp(common-x),(1+t)*exp(common-y),rel_tol=1e-13)
        row = [z,t,R,(y-x)/2,y-(1+b)*x,100*expm1(common-x),100*expm1(common-y)]
        if show:
            print(" ".join("%.8f"%v for v in row))
        out += row
    return out

if __name__ == "__main__":
    exact()
    co = example(512,False)
    fi = example(2048,True)
    e = max(abs(p-q) for p,q in zip(co,fi))
    print("maximum absolute change on quadrature refinement %.3g"%e)
    assert e < 1e-6
    print("PASS")
