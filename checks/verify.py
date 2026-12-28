"""Independent, offline checks for the article. CPython 3.11+, standard library.
Use python -B verify.py for a short run, add --extended for the larger search.
No archived candidate table is used as input.
"""
from collections import Counter
from itertools import product, combinations
from math import gcd, lcm, comb, prod, isqrt
import sys
if not __debug__:
    raise SystemExit("Please enable assertions.")

def val(s):
    # Evaluate the affine map by composing the two steps from left to right.
    y=0
    for i,c in enumerate(s):
        if c:y=3*y+(1<<i)
    return y

def rotate(s,i):
    return s[i:]+s[:i]

def least(s):
    return min(rotate(s,i) for i in range(len(s)))

def primitive(s):
    return (s+s).find(s,1)==len(s)

def direct(s,literal=False):
    n=len(s)
    K=sum(s)
    D=(1<<n)-3**K
    assert D>0 and K>0
    if literal:
        # Direct definition, via the positions of ones in each rotation.
        F=[]
        for i in range(n):
            pos=[j for j,b in enumerate(rotate(s,i)) if b]
            F.append(sum((1<<j)*3**u for u,j in enumerate(reversed(pos))))
    else:
        F=[val(s)]
        for b in s[:-1]:
            x,y=divmod((3 if b else 1)*F[-1]+D*b,2)
            assert y==0
            F.append(x)
        assert (3 if s[-1] else 1)*F[-1]+D*s[-1]==2*F[0]
    assert all((x&1)==c for x,c in zip(F,s))
    q=D//gcd(D,F[0])
    qr=D//gcd(D,val(s[::-1]))
    q0=D//gcd(D,sum(F))
    assert q0==q*qr//gcd(D,q*qr)
    q1=q0
    if literal or q0!=q:
        # If q0=q then the two divisibilities force q1=q.
        tags=[sum(F[i] for i,b in enumerate(rotate(s,t)) if b)
              for t in range(n)]
        q1=D//gcd(D,sum(F),*tags)
        assert q1%q0==0 and q%q1==0
    return q,qr,q0,q1

def divisors(D,limit):
    for a in range(1,min(isqrt(D),limit)+1):
        if D%a==0:
            yield a
            if a*a!=D and D//a<=limit:yield D//a

def scan(n,K,T):
    # Try the unaccelerated numerator recurrence. No block table or old sieve.
    D=2**n-3**K
    total=0
    cap=0
    found=set()
    for q in divisors(D,isqrt(D*T)):
        U=q*K*(2**n+3**K)//(6*D)
        cap+=2*((U+1)//2)
        for a in range(1,U+1,2):
            if gcd(a,q)!=1:continue
            w=a
            bits=[]
            numer=0
            for j in range(n):
                numer+=w
                b=w&1
                bits.append(b)
                w=(3*w+q)//2 if b else w//2
                if w<=a:break
            if w!=a or len(bits)!=n or sum(bits)!=K:continue
            if q//gcd(numer,q)>T:continue
            total+=1
            s=bytes(bits)
            assert primitive(s)
            u,v,z,L=direct(s,True)
            assert q==u and z<=T
            found.update((least(s),least(s[::-1])))
    assert len(found)<=cap
    return found,total,cap//2

def general(end,limit):
    small={}
    tested=classes=0
    for n in range(2,end+1):
        for K in range(1,n):
            D=2**n-3**K
            if D<=0:continue
            layer={}
            for I in combinations(range(n),K):
                s=bytearray(n)
                for j in I:s[j]=1
                s=bytes(s)
                u,v,z,L=direct(s,n<=10)
                tested+=1
                if not primitive(s):continue
                if least(s)!=s:continue
                classes+=1
                layer[s]=z
            for T in sorted(set([1,min(D,2),min(D,7),isqrt(D)]+([D] if n<=10 else []))):
                if T==1 and n>10:continue
                received,_,_=scan(n,K,T)
                assert {s for s,b in layer.items() if b<=T}==received
            small[n,K]={s for s,b in layer.items() if b==1}
    print('All admissible labelled words through',end,':',tested,
          'primitive rotation classes',classes,flush=True)
    hits=Counter()
    calls=positive=0
    for n in range(2,limit+1):
        for K in range(1,n):
            if 3**K>=1<<n:break
            found,t,c=scan(n,K,1)
            calls+=c
            positive+=t
            if n<=end:assert found==small[n,K]
            for s in sorted(found):
                q,qr,z,L=direct(s,True)
                assert z==1
                if q==1:continue
                assert L==q>1
                hits[n]+=1
                print('integral total',n,K,''.join(map(str,s)),q,qr,L,flush=True)
    expect={11:2,24:2,31:2}
    assert hits=={i:z for i,z in expect.items() if i<=limit}
    print('Scan through',limit,': odd starts',calls,'closed before reversal',positive,
          'nonintegral rotation classes with integral total',sum(hits.values()),flush=True)

def reduce23(x):
    x=abs(x)
    assert x
    x//=x&(-x)
    while x%3==0:x//=3
    return x

def weights(s):
    # Cleared versions of the two sums in the article.
    n=len(s)
    k=sum(s)
    p=0
    a=b=0
    for j,c in enumerate(s):
        a+=3**p<<(n-1-j)
        b+=3**(k-p)<<j
        p+=c
    return a,b

def signs(h,J):
    x=-1
    v=[]
    for j in range(h):
        if j in J:x=-x
        v.append(x)
    assert v[-1]==1
    return v

def pack(e):
    return b''.join((b'\0\1' if b==1 else b'\1\0') for b in e+[-x for x in e])

def jump_values(J):
    a=b=0
    for i,j in enumerate(J):
        a+=(-1)**i*3**j*4**(J[-1]-j)
        b+=(-1)**i*4**j*3**(J[-1]-j)
    return a,b

def windows():
    groups=pairs=products=0
    for paired in [False,True]:
        for N in range(3,12):
            for w in range(2,min(N,6)+1):
                for j in range(1,w):
                    for z in range(N-w+1):
                        K=j+z
                        if paired and K%2==0:continue
                        H=4**N+3**N if paired else 2**N-3**K
                        if H<=0:continue
                        for rest in combinations(range(w,N),z):
                            entries=[]
                            for pre in combinations(range(w),j):
                                J=pre+rest
                                if paired:
                                    s=pack(signs(N,J))
                                    # Common clearing powers for every member of a group.
                                    x,y=jump_values(J)
                                    x*=4**(N-1-J[-1])
                                    y*=3**(N-1-J[-1])
                                else:
                                    s=bytes(int(i in J) for i in range(N))
                                    x,y=weights(s)
                                L=H//gcd(H,x*y)
                                assert direct(s)[2]==L
                                entries.append((x,y,L))
                            lim=2*4**w if paired else 3**w
                            groups+=1
                            dif={}
                            for a,b in combinations(entries,2):
                                u=reduce23(a[0]-b[0])
                                v=reduce23(a[1]-b[1])
                                assert max(u,v)<lim
                                dif[a,b]=u*v
                                pairs+=1
                            for t in sorted({3,4,len(entries)}):
                                if t<3:continue
                                for part in combinations(entries,t):
                                    prodL=prod(a[2] for a in part)
                                    rhs=prod(dif[a,b] for a,b in combinations(part,2))
                                    assert (prodL*rhs)%(H**(t-2))==0
                                    assert prodL*2**(6*w*comb(t,2))>H**(t-2)
                                    products+=1
    print('windows / pair differences / joint product checks',groups,pairs,products,flush=True)

def paired(end):
    tested=primes=0
    codes={}
    for h in range(1,end+1):
        A=4**h+3**h
        for tail in product((-1,1),repeat=h-1):
            e=[1,*tail]
            J=tuple(i for i,b in enumerate(e) if b!=(-e[-1] if not i else e[i-1]))
            assert len(J)%2
            s=pack(e)
            p=primitive(bytes(int(i in J) for i in range(h)))
            assert p==primitive(s)
            q,v,z,L=direct(s,h<=8)
            a,b=jump_values(J)
            assert q>1 and z==L==A//gcd(A,a*b)==q*v//gcd(A,q*v)
            # Prefix reconstruction checked on actual cycles, including both signs.
            if p:primes+=1
            for word,den in [(e,q),(e[::-1],v)]:
                m=0
                while 4**m<den:m+=1
                k=(h,den,tuple(word[:min(m,h)]))
                assert codes.setdefault(k,tuple(word))==tuple(word)
            tested+=1
    print('Half-turn sign inputs through h',end,':',tested,'primitive',primes,flush=True)

def small_move_controls():
    # Check all single-site moves with k fixed, allowing a shorter resulting period.
    count=0
    for h in range(2,11):
        A=4**h+3**h
        for tail in product((-1,1),repeat=h-1):
            e=[1,*tail]
            q,r,_,_=direct(pack(e))
            for j in range(h):
                u= -e[-1] if not j else e[j-1]
                v= -e[0] if j==h-1 else e[j+1]
                if u==e[j] or e[j]!=v:continue
                t=e.copy()
                t[j]*=-1
                assert direct(pack(t))[-1]%(A//lcm(q,r))==0
                count+=1
    print('All eligible one-step moves through h=10',count)

def total_only(e):
    # A single streaming pass on the *binary* word. No sign-polynomial evaluation.
    s=pack(e)
    D=2**len(s)-3**sum(s)
    f=val(s)
    q=D//gcd(D,f)
    qr=D//gcd(D,val(s[::-1]))
    curr=f
    total=0
    for b in s:
        total+=curr
        curr=(curr+2*b*curr+D*b)//2
    assert curr==f
    z=D//gcd(D,total)
    assert z==q*qr//gcd(q*qr,D)
    return q,qr,z

def runs(e):
    return [j for j,b in enumerate(e) if b!=(-e[-1] if not j else e[j-1])]

def column_test(moduli,sg,g,detail=False):
    t=len(moduli)
    assert len(sg)==t and t>=2 and all(x>=3 and x%2 for x in moduli)
    assert all(gcd(a,b)==1 for a,b in combinations(moduli,2))
    P=prod(moduli)
    h=t*g*P
    # Build the columns separately, splice them, then expand in place.
    col=[]
    for s,a in zip(sg,moduli):
        v=[s if j%2==0 else -s for j in range(a)]
        v[0]=-v[0]
        col.append((v+[-x for x in v])*(P//a))
    e=[x for row in zip(*col) for x in row for _ in range(g)][:h]
    J=runs(e)
    k=len(J)
    assert k<h and primitive(pack(e))
    b=0
    predicted=0
    for i,a in enumerate(moduli):
        a1=moduli[(i+1)%t]
        c=(a+a1-2)*(P//a//a1)
        if sg[i]!=(sg[i+1] if i+1<t else -sg[0]):
            b+=1
            predicted+=P-c
        else:predicted+=c
    assert k==predicted and abs(k-b*P)<=2*sum(P//a for a in moduli)
    q,r,L=total_only(e)
    if h<100:assert direct(pack(e),True)==(q,r,L,L)
    D=lambda a:4**(t*g*a)+3**(t*g*a)
    A=D(P)
    H=D(1)
    f=[D(a)//H for a in moduli]
    T=lcm(*(D(a) for a in moduli))
    assert T==H*prod(f) and A%T==T%q==T%r==0
    assert 1<L<=T<4**(t*g*sum(moduli))
    assert P**(2*t-2)<prod(f)<=L*P**(2*t-2)
    for x,a in zip(f,moduli):
        assert L%(x//gcd(x,(P//a)**2))==0
    j=next(i for i in J if (i+1)%h not in J)
    other=e.copy()
    other[j]*=-1
    assert len(runs(other))==k and set(runs(other))==set(J)-{j}|{(j+1)%h}
    _,_,L1=total_only(other)
    assert L1%(A//T)==0
    if A//T>4**(h//3)+3**(h//3):assert primitive(pack(other))
    if detail:
        print('periods',moduli,'signs',sg,'stretch',g,'h,k,j',h,k,j,
              'bits of L,Lnew',L.bit_length(),L1.bit_length(),'primitive after',primitive(pack(other)))
    return h,k,L.bit_length(),L1.bit_length(),any(gcd(x,H)>1 for x in f),any(
        gcd(x,(P//a)**2)>1 for x,a in zip(f,moduli))

def families():
    n=shared=loss=0
    for a,b in combinations(range(3,18,2),2):
        if gcd(a,b)!=1:continue
        for s in (1,-1):
            for g in (1,2,3):
                h,k,l,u,c,d=column_test((a,b),(1,s),g)
                assert k==a*b
                n+=1;shared+=c;loss+=d
    for i,j,g in [(7,29,1),(5,41,2),(3,193,1)]:
        h,k,l,u,c,d=column_test((i,j),(1,1),g)
        assert d
        n+=1;shared+=c;loss+=d
    for v in [(3,5,7),(3,5,11),(5,7,9)]:
        for sg in product([-1,1],repeat=2):
            for g in [1,2]:
                h,k,l,u,c,d=column_test(v,(1,*sg),g)
                n+=1;shared+=c;loss+=d
    print('Additional column tests, noncoprime H and a quotient, nontrivial loss factors',n,shared,loss)
    assert shared>0 and loss>0
    for args,target in [(((3,5),(1,1),1),(30,15,28,58)),
                        (((3,5,7,11),(1,1,1,1),1),(4620,1767,183,9241)),
                        (((5,7,9,11),(1,1,1,1),1),(13860,4973,231,27714))]:
        assert column_test(*args,detail=True)[:4]==target

def main():
    if sys.argv[1:] not in ([],['--extended']):raise SystemExit('Use --extended or no argument')
    extended=len(sys.argv)>1
    windows()
    paired(15 if extended else 11)
    small_move_controls()
    families()
    general(18 if extended else 13,36 if extended else 26)
    print('All checks passed.', 'extended' if extended else 'standard')

if __name__=='__main__':main()
