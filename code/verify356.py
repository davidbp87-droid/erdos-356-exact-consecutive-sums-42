#!/usr/bin/env python3
"""Independent verification: witness counts for all rows; brute-force exact
f(N) for N<=20 by enumerating all subsets (different method from B&B);
negative control: tampered table must be rejected."""
import itertools, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
def seg_count(a):
    P=[0]
    for v in a: P.append(P[-1]+v)
    return len({P[j]-P[i] for i in range(len(P)) for j in range(i+1,len(P))})
def check(rows):
    for r in rows:
        assert r['witness']==sorted(set(r['witness']))
        assert all(1<=x<=r['N'] for x in r['witness'])
        assert seg_count(r['witness'])==r['f'],r
    for N in range(1,21):
        brute=max(seg_count(list(a)) for k in range(N+1)
                  for a in itertools.combinations(range(1,N+1),k))
        table=[r['f'] for r in rows if r['N']==N][0]
        assert brute==table,(N,brute,table)
    print("witnesses OK; brute-force exact agreement N<=20 OK")
if __name__=='__main__':
    rows=json.load(open(os.path.join(HERE,'..','data','table.json')))
    check(rows)
    bad=json.loads(json.dumps(rows)); bad[10]['f']+=1
    try:
        check(bad); print("NEGATIVE CONTROL FAILED"); sys.exit(1)
    except AssertionError:
        print("negative control OK (tampered f rejected)")
    print("ALL CHECKS PASS")
