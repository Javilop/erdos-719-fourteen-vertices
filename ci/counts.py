"""Independent finite arithmetic for Sections 5 to 8. Uses only Python's standard library."""
from itertools import combinations as sets, combinations_with_replacement as multisets
from math import comb


def require(x, label):
    if not x:
        raise ValueError(label)


def bound(q, p):
    # Lemma 4, with rows interpreted simultaneously. k=p-9.
    result = q + 3
    if q == 12:
        if p == 10:
            return 24
        return 21 if p <= 12 else result
    if q >= 6:
        result = q + 5
    if p <= 11:
        result = max(result, 2*q)
    if p <= 12 and q >= 6:
        result = max(result, 2*q-1)
    if p <= 13:
        result = max(result, 2*q-2)
    if p <= 14 and q >= 9:
        result = max(result, 2*q-4)
    return result


def graphical_test(ds):
    # The i largest degrees count at most i(i-1) internal incidences.
    # Each other vertex contributes at most min(i, degree) cross edges.
    for i in range(1, len(ds)+1):
        if sum(ds[-i:]) > i*(i-1)+sum(min(i,x) for x in ds[:-i]):
            return False
    return True


def links():
    for s in (11, 12, 13):
        best = {}
        for ds in multisets(range(5, s), s):
            e, odd = divmod(sum(ds),2)
            if odd or (s <= 12 and e < 51) or not graphical_test(ds):
                continue
            c = comb(s//2, 2) + comb(s-s//2, 2)
            price = e*c//comb(s, 2)
            if s == 13:
                price = min(price, (e-6)//2)
            for p in range(10, (price-1)//2+1):
                size = (sum(bound(q,p) for q in ds)+2)//3
                target = 68 if s <= 12 else (64 if p <= 12 else 53)
                require(size >= target, (s,p,e,ds,size))
                best[p] = min(size, best.get(p, 1000))
        require(best, s)
        print("shadow order",s,"link floors by p",best)


def blocks():
    base = [(0,1,2,6), (0,2,4,10), (0,1,3,4), (0,1,5,10),
            (0,3,7,10), (0,1,7,8), (0,1,9,13), (0,1,11,12),
            (0,5,6,11), (0,2,5,7), (0,2,9,11), (0,3,6,9), (1,3,5,9)]
    design = [set((x+shift)%14 for x in b) for b in base for shift in range(0,14,2)]
    def six(t, i):
        if not i:
            return {5,t}
        return {(t-i)%5,(t+i)%5}
    small = [six(t,i) | {6+x for x in six(t,j)}
             for t in range(5) for i in range(3) for j in range(3)]
    for j in range(3):
        for a in (0,6):
            small.append({a+x for x in set(range(6))-six(0,j)})
    for n,B,design_n,lower in [(12,51,small,68*12), (13,65,[b for b in design if 13 not in b],68*13),
                               (14,91,design,13*64+53)]:
        require(len(design_n)==B, n)
        require(all(len(b)==4 and b<=set(range(n)) for b in design_n), n)
        require(all(len(x & y)<3 for x,y in sets(design_n,2)), n)
        require(lower > 4*(comb(n,4)*20//B), n)
        print("blocks",n,B,"lower incidence",lower,"upper",4*(comb(n,4)*20//B))


def turan():
    for n,B,x in [(12,51,136), (13,65,174), (14,91,220)]:
        def present(T):
            a = [sum(v%3==j for v in T) for j in range(3)]
            return max(a)==1 or any(a[j]==2 and a[(j+1)%3]==1 for j in range(3))
        require(sum(present(T) for T in sets(range(n),3)) == x, n)
        require(not any(all(present(T) for T in sets(S,3)) for S in sets(range(n),4)), n)
        left = []
        for m in range(21, comb(n,3)//4 + 1):
            for d in range(comb(n,3)-x-3*m):
                a,rem = divmod(3*d,comb(n,2))
                pairs = comb(n,2)*comb(a,2)+a*rem
                lo = comb(n,4)-(n-3)*d+(pairs+1)//2
                hi = m*comb(n,4)//B
                if lo <= hi:
                    left.append((m,d,lo,hi))
        require(left == ([(21,80,225,231)] if n == 14 else []), left)
        print("rank three",n,"construction",x,"exceptions",left)


def six_points():
    # Fix pair 01 and require the four triples through it to be missing.
    triples = list(sets(range(6),3))
    def mask(s):
        return sum(1<<j for j,t in enumerate(triples) if set(t)<=set(s) or set(s)<=set(t))
    root = mask((0,1))
    require(root==15,"order")
    quads = [mask(Q) for Q in sets(range(6),4)]
    for extra in range(1<<16):
        d = root|(extra<<4)
        bad = sum((d&x).bit_count() in (2,3) for x in quads)
        if bad<=1:
            require(d==(1<<20)-1,d)
    print("six-point test",1<<16)


def exception():
    require(14*21-1+4*6==317 and (317-14*21)//4==5,"high endpoints")
    for p in range(10,18):
        for q in range(5,13):
            for a in range(13-q):
                charge = (a-2)*(a-3)//2 if a<=1 else 0
                require(2*q-bound(q,p) <= 5*(p>=12)+4*charge,(p,q,a))
    bounds = []
    for X in range(14):
        for W in range(14-X):
            if X>0 and X+W>11:
                continue
            require(4*X+(39+X)//2<78,"all points active")
            bounds.append(6*(284-4*X)-50-4*W)
    require(min(bounds)==1390 and min(bounds)>6*231,"final inequality")
    print("six times the tetrahedron count",min(bounds),">",6*231)


if __name__=="__main__":
    links()
    blocks()
    turan()
    six_points()
    exception()
