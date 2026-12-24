"""Exact arithmetic for equations (6), (7) and the proof of Theorem 2."""
from fractions import Fraction as F

a = [F(i, 750) for i in (595, 116, 24, 6, 4, 5)]
b = a[::-1]
assert sum(a) == sum(b) == 1
x = [F(0)] + [v/(u+v) for u, v in zip(a, b)] + [F(1)]
f = [1 - sum(max(u*t, v*(1-t)) for u, v in zip(a, b)) for t in x]
c = [u*v/(u+v) for u, v in zip(a, b)]
assert x == sorted(set(x)) and f == f[::-1] and c == c[::-1]
assert x[1:4] == [F(1,120), F(1,30), F(1,5)]
assert f[:4] == [0, F(1,120), F(1,75), F(1,50)]
assert c[:3] == [F(119,18000), F(29,5625), F(4,625)]
# The distinct interior factors and their maximum multiplicities give
# common denominators d (degree 3) and e (degree 4), up to constants.
# Clearing them leaves degrees at most 3 and 4, and at most 7 for the gap.
# Eight distinct rational evaluation points suffice for all three identities.
for i in range(8):
    s = F(i,7)
    tau = sum(s*h/(1-s*k) for h,k in zip(c,f[1:]))
    rho = 12*sum((r-l)/((2-s*u)*(2-s*v))
                 for l,r,u,v in zip(x,x[1:],f,f[1:])) - 3
    d = 5*(120-s)*(75-s)*(50-s)
    e = (240-s)*(150-s)*(100-s)**2
    assert d*tau == s*(81750-2273*s+15*s**2)
    assert e*rho == 3*s*(6540000-109800*s+586*s**2-s**3)
    p = 5355000000-1519800000*s+47799500*s**2-561620*s**3+2813*s**4-5*s**5
    assert d*e*(2*rho-3*tau) == 3*s**2*p
assert 1519800000+561620+5 < 1521000000 < 5355000000
assert tau == F(334,9065) and rho == F(2143595,38780379)
assert rho-3*tau/2 == F(2718796,351544135635)
assert rho > 3*tau/(2+tau**3)-(1-tau)**2*tau**4/3
print("Three polynomial identities hold. At s = 1, tau =",tau,"and rho =",rho)
