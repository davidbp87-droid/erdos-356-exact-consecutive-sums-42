#!/usr/bin/env python3
"""Exact f(N) for N=1..42: heuristic lower bound + C branch-and-bound proof.
Parallel prefix split for large N. Run under nice -n 10."""
import itertools, json, os, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE=os.path.dirname(os.path.abspath(__file__))
BIN=os.path.join(HERE,'solve356')

def seg_count(a):
    P=[0]
    for v in a: P.append(P[-1]+v)
    return len({P[j]-P[i] for i in range(len(P)) for j in range(i+1,len(P))})

def heuristic(N):
    full=list(range(1,N+1))
    cands=[full]+[[x for x in full if x!=r] for r in full]
    best=max(cands,key=seg_count); bv=seg_count(best)
    rng=random.Random(12345+N)
    cur=list(best)
    for _ in range(3000):
        a=list(cur)
        op=rng.random()
        if op<0.5 and len(a)>1:
            a.remove(rng.choice(a))
        else:
            missing=[x for x in full if x not in a]
            if missing: a=sorted(a+[rng.choice(missing)])
        v=seg_count(a)
        if v>=bv: cur,bv,best=a,v,a
    return bv,best

def run_bb(N,init,prefix=''):
    out=subprocess.run(['nice','-n','10',BIN,str(N),str(init),prefix],
                       capture_output=True,text=True,check=True).stdout.split()
    return int(out[1]),int(out[2]),[int(x) for x in out[3:]]

def exact(N):
    init,wit=heuristic(N)
    t=time.time()
    if N<=36:
        val,nodes,w2=run_bb(N,init)
        if w2: wit=w2
        total_nodes=nodes
    else:
        K=12
        prefixes=[''.join(b) for b in itertools.product('01',repeat=K)]
        total_nodes=0; val=init
        with ThreadPoolExecutor(max_workers=4) as ex:
            for v,nodes,w2 in ex.map(lambda p: run_bb(N,init,p),prefixes):
                total_nodes+=nodes
                if v>val: val,wit=v,w2
    assert seg_count(wit)==val,(N,val,wit,seg_count(wit))
    # longest run of consecutive representable integers > N for this witness
    P=[0]
    for v in wit: P.append(P[-1]+v)
    S={P[j]-P[i] for i in range(len(P)) for j in range(i+1,len(P))}
    run=0; x=N+1
    # longest run anywhere above N
    best_run=0; cur=0
    for x in range(N+1,max(S)+2):
        cur=cur+1 if x in S else 0
        best_run=max(best_run,cur)
    print(f"N={N} f={val} nodes={total_nodes} time={time.time()-t:.1f}s run_gt_N={best_run} witness={wit}",flush=True)
    return dict(N=N,f=val,witness=wit,nodes=total_nodes,run_gt_N_witness=best_run,
                ratio=val/(N*N))

if __name__=='__main__':
    maxN=int(sys.argv[1]) if len(sys.argv)>1 else 42
    rows=[exact(N) for N in range(1,maxN+1)]
    out=os.path.join(HERE,'..','data','table.json')
    json.dump(rows,open(out,'w'),indent=1)
    with open(os.path.join(HERE,'..','data','table.csv'),'w') as fh:
        fh.write("N,f,witness,run_gt_N_witness\n")
        for r in rows:
            fh.write(f"{r['N']},{r['f']},\"{' '.join(map(str,r['witness']))}\",{r['run_gt_N_witness']}\n")
    print("wrote",out)
