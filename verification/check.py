from fractions import Fraction as F
from itertools import product


def score(port):
    states = list(product(range(2), repeat=3))
    def entry(a, b):
        val = 2 * int(a[0] == a[port] and b[0] == b[port] and a[3-port] == b[3-port])
        return val-int(a==b)
    return [[entry(a,b) for b in states] for a in states]


def main():
    a,b = score(1),score(2)
    h = [[x+y for x,y in zip(i,j)] for i,j in zip(a,b)]
    square = [[sum(x*y for x,y in zip(i,j)) for j in h] for i in h]
    assert F(sum(x*x for row in square for x in row),8)==72
    for p in (F(1,8),F(1,3),F(1,2)):
        total = F(0)
        for s,t in product((0,1),repeat=2):
            total += max((1-p)*s+p*t,(1-p)*t+p*s)/8
        assert total == F(3,8)-p/4
    print("Fourth moment 72 and two-port fidelity verified")


if __name__ == "__main__":
    main()
