# Erdős problem #356 — exact f(N) for N ≤ 42 (max distinct consecutive sums)

Finite partial result only. This does not solve Erdős problem #356 and is
not prize-eligible: the main question was already answered in the
literature (declared below).

## Problem

Erdős problem #356 (Erdős–Graham): is there c>0 such that for all large n
some integers 1≤a1<...<ak≤n have at least c·n² distinct consecutive sums
Σ_{u≤i≤v} a_i? Answer: yes (Beker 2023, arXiv:2311.10087), with upper bound
(c4+o(1))n², c4=(e²−1)/(2(e²+1))≈0.381 for any such sequence. The
permutation variant was settled by Konieczny (2015, arXiv:1504.07156).
Erdős–Graham also asked how many consecutive integers >n can be represented
as such a sum (is ≥c·n possible?); we did not confirm its current status
and claim nothing about it beyond the witness data below.

## Claim (exact finite computation)

Let f(N) = max over subsets a ⊆ [1,N] of the number of distinct nonempty
consecutive sums of a (in increasing order). Exact values for N=1..42:

1, 3, 5, 9, 12, 16, 21, 27, 33, 40, 47, 55, 63, 70, 77, 89, 101, 110, 123,
134, 146, 159, 171, 188, 202, 219, 237, 253, 269, 285, 303, 326, 346, 364,
384, 408, 432, 454, 473, 495, 518, 542

In particular f(42)=542 (f(42)/42²≈0.307), attained e.g. by
[1..10,12..42] (full set minus 11); witnesses for every N are in
data/table.json. For N≤23 the full set [1..N] is optimal; from N=24 on
our witnesses delete exactly one element: 11 at N=24, **7 at N=25**
(not 11, as an earlier summary implied; corrected 2026-12-27 after
review), 11 for 26≤N≤33, 13 for 34≤N≤41, and 11 at N=42.
The table also records, for each witness, the longest run of consecutive
integers >N representable as a consecutive sum (e.g. 20 for 34≤N≤41, 15
for N=42); these runs are witness data, not maxima over all a.

## Method

Branch and bound in C (code/solve356.c): elements chosen in increasing
order; consecutive sums are positive differences of partial sums, maintained
as a bitset. Upper bound at a node: current distinct count plus the maximum
possible new pairs from remaining elements, capped by the maximum attainable
total sum. Initial lower bounds from explicit constructions (full set,
full-minus-one, seeded local search; code/driver356.py). For N≥37 the search
is split by the 2^12 prefixes of decisions on elements 1..12 across 4
workers. Node counts per N are in data/table.json (256M nodes at N=42).
All computation under nice -n 10.

## Verification

code/verify356.py (logs/verify.log): recounts distinct consecutive sums for
every witness; brute-force exact agreement for N≤20 by enumerating all
subsets (independent method); negative control: tampered f value rejected.
Clean-copy test: see logs/clean_copy.log.

## Novelty checks (2026-12-26)

OEIS: value sequence 1,3,5,9,12,16,21,27,33,40,47,55,... searched; no
matching sequence located (b-files/Links therefore not applicable).
Zenodo/DataCite: no record for #356 located. Erdős Problem a Day December
2026 submissions: none for #356 located (a December 2026 EPAD submission
concerns the neighbouring problem #357 / OEIS A364132, declared to avoid
confusion). Negative searches are not a priority proof; exact values may
exist in literature we did not locate. Prior work declared above.

## Reproduce

    gcc -O2 -o code/solve356 code/solve356.c
    nice -n 10 python3 code/driver356.py 42   # writes data/table.{json,csv}
    nice -n 10 python3 code/verify356.py

Full driver run took ~23 min wall on a shared 4-CPU machine (nice -n 10).

## Disclosure

AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and checks.
David Balsa authorised this work and did not personally check the
mathematics. Not peer reviewed. Publication consent: yes.
Signed: David Balsa <davidbp87@gmail.com> (GitHub davidbp87-droid).

## Reviewer note (2026-12-27)

The Erdős Problem a Day reviewer reproduced all 42 values with a search
run in the opposite order, noted the N=25 omission correction above,
and reported that the sequence 1, 3, 5, 9, 12, 16, ... does not appear
to be in OEIS and would be worth submitting there. That OEIS remark is
the reviewer's, cited here; no OEIS submission is claimed.
