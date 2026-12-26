// Exact f(N) = max over subsets a of [1,N] of #distinct consecutive (segment) sums.
// Branch and bound over elements in increasing order. Segment sums are positive
// differences of partial sums P (including 0); maintained as a bitset.
// Usage: solve356 N best_init [prefix]  prefix = string of 0/1 decisions for a=1..K
// Prints: N best nodes witness...
// best_init is a proven lower bound (witness supplied by driver); the search
// proves no subset beats it, or finds a better witness.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static int N, best;
static unsigned long long nodes;
static int P[128]; static int plen;
static unsigned long long diffbits[64]; // diffs up to 4095
static int curdistinct;
static int chosen[128]; static int clen;
static int bestchosen[128]; static int bestclen;
static int maxsum;
static void rec(int start){
  nodes++;
  if(curdistinct>best){best=curdistinct;bestclen=clen;memcpy(bestchosen,chosen,clen*sizeof(int));}
  int r=N-start+1;
  if(r<=0) return;
  int ub=curdistinct + (plen+r)*(plen+r-1)/2 - plen*(plen-1)/2;
  int smax=P[plen-1]+(N*(N+1)-start*(start-1))/2;
  if(ub>smax)ub=smax;
  if(ub<=best) return;
  for(int a=start;a<=N;a++){
    int np=P[plen-1]+a;
    unsigned long long saved[64]; memcpy(saved,diffbits,sizeof diffbits);
    int added=0;
    for(int i=0;i<plen;i++){int d=np-P[i]; int w=d>>6; unsigned long long bit=1ULL<<(d&63);
      if(!(diffbits[w]&bit)){diffbits[w]|=bit;added++;}}
    curdistinct+=added; P[plen++]=np; chosen[clen++]=a;
    rec(a+1);
    clen--; plen--; curdistinct-=added; memcpy(diffbits,saved,sizeof diffbits);
  }
}
static void include_elem(int a){
  int np=P[plen-1]+a;
  for(int i=0;i<plen;i++){int d=np-P[i]; int w=d>>6; unsigned long long bit=1ULL<<(d&63);
    if(!(diffbits[w]&bit)){diffbits[w]|=bit;curdistinct++;}}
  P[plen++]=np; chosen[clen++]=a;
}
int main(int argc,char**argv){
  N=atoi(argv[1]); best=atoi(argv[2]);
  const char* prefix = argc>3?argv[3]:"";
  int K=strlen(prefix);
  maxsum=N*(N+1)/2;
  if(maxsum>=4096){fprintf(stderr,"N too large\n");return 2;}
  P[0]=0; plen=1;
  for(int a=1;a<=K;a++) if(prefix[a-1]=='1') include_elem(a);
  if(curdistinct>best){best=curdistinct;bestclen=clen;memcpy(bestchosen,chosen,clen*sizeof(int));}
  rec(K+1);
  printf("%d %d %llu",N,best,nodes);
  for(int i=0;i<bestclen;i++)printf(" %d",bestchosen[i]);
  printf("\n");
  return 0;
}
