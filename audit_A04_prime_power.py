from fractions import Fraction
from sympy import Matrix
from verify_p8_times import TIMES, gap_rows, isolate_root, enclose_cos, invert
import numpy as np

def audit(q,p):
    d=q//p; m=(q-1)//2; deg=q-d; B=(d-1)//2
    def rep(u): return min(u%q, (-u)%q)
    groups=[[rep(c+j*d) for j in range(p)] for c in range(1,B+1)]
    flat=[u for C in groups for u in C]
    free=sorted(set(range(1,m+1))-set(flat))
    assert len(flat)==len(set(flat))==p*B and len(free)==(p-1)//2
    def power(e):
        v=[0]*deg
        if e<deg: v[e]=1
        else:
            for j in range(p-1): v[e% d+j*d]=-1
        return v
    cols=[[-a-b for a,b in zip(power(u),power(q-u))] for u in range(1,m+1)]
    assert all(all(sum(cols[u-1][i] for u in C)==0 for i in range(deg)) for C in groups)
    # Remove one mode per relation; check remaining vectors independent over Q.
    deleted={C[-1] for C in groups}
    rank=Matrix([cols[u-1] for u in range(1,m+1) if u not in deleted]).rank()
    assert rank==m-B==deg//2
    if q==9:
        labels=dict(zip(groups[0],[(1,0),(0,1),(1,1)]));labels[free[0]]=(0,0);P,K=2,2
    else:
        k=B+1 if (B+1)%2 else B+2
        P,K=p,k
        s=[1,1,-2]+[x for _ in range((p-3)//2) for x in (1,-1)]
        labels={u:(j,s[j]*i%k) for i,C in enumerate(groups) for j,u in enumerate(C)}
        unused=sorted(set((j,b) for j in range(p) for b in range(k))-set(labels.values()))
        labels.update(zip(free,unused))
    L=P*K
    assert len(labels)==m==len(set(labels.values())) and L<q
    assert all(sum(labels[u][0] for u in C)%P==0 and sum(labels[u][1] for u in C)%K==0 for C in groups)
    print(q,p,B,rank,L,Fraction(L-1,q-1), 'PASS')

for q,p in [(9,3),(25,5),(27,3),(49,7),(81,3),(125,5)]: audit(q,p)
# Independent floating-point direct propagator check for rounded display weights.
w=np.array([.0206315633,.0501522326,.0607397586,.1043355378,.1400836105,.0794218409,.0738315353,.0248543514,.0731172192,.0292081132,.0792530964,.0164229103,.0978336725,.0459852048,.0338934461,.0278564031,.0423795041])
A=np.diag(np.ones(7),1)+np.diag(np.ones(7),-1)
l,V=np.linalg.eigh(A)
M=sum(wi*np.abs((V*np.exp(1j*l*float(t)))@V.T)**2 for wi,t in zip(w,TIMES))
print('P8 rounded max abs error:',np.max(np.abs(M-1/8)), 'weight sum:',w.sum())
assert np.max(np.abs(M-1/8))<1e-9
