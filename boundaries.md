# Boundary limits and local laws up to diverging distances

Continue the notation and numbering of [the main proof](proof.md). Write $I(b),O(b)$ for the entrance and exit counts over a time interval of length $b$. We use stationary trajectories, allowing negative times, and arbitrary vertical normalization.

## 5. Joining systems at their exits

Compare stationary chains of lengths $N\le M\le 2N$ with the same parameters, aligned at their right ends. We also allow one chain to have capacity $\ell=m+1$ and rates $(\gamma,\beta)$ instead of $(\alpha,\beta)$. This comparison chain satisfies exactly the strict hypotheses with the same $m,\rho,j$. Its floor $\ell$ attains $f(\gamma)=j$ and all earlier floors have their right entry at most $\phi(\beta,m)<j$. The second entry at floor $\ell$ is strictly larger than $j$.

Take a stationary joint coupling using common bond clocks on the overlap and a common exit clock. Such a coupling exists by time averaging the finite joint chain. At a site a distance $\lfloor N/3\rfloor$ from the exit the mismatch probability is $O(N^{-1/400})$. Indeed apply the final comparison in §4 to each chain over the same short time, with the **same** pair of binary processes on the common clocks and $\eta=N^{-1/400}$. The boxes and time can be chosen common. Except on the indicated failures, a mismatch is possible only when the two ordered equilibrium occupancies differ.

Sum the absolute occupancy differences over the suffix strictly after that site. Common internal updates cannot increase this sum. The entrance bond to the suffix can increase it by at most one, and only if the two source occupancies differ. At the exit, a departure in just one chain decreases it by one. Stationarity therefore gives
$$
 \mathbb E\,\#\{\text{exit attempts accepted by just one chain in time }b\}
 \le C b N^{-1/400}.
 \tag{8}
$$
In particular this bounds the mean absolute difference of the two exit counts for **every** $b$.

For a fixed suffix length $s$, differing configurations on that suffix must differ in some suffix total of length $u\le s$. With probability at least $p_s>0$, independent of the past and uniform in $u$, clocks in the next time unit isolate these $u$ sites from new input and drain them completely in both chains. For example prescribe repeated sweeps through the internal bonds and exit, with no ring at the entrance bond. Each sweep lowers the sum of remaining distances to departure whenever particles remain. The differing totals would force a differential exit. Thus the total variation distance on the last $s$ sites is $O_s(N^{-1/400})$. Summing over successive doublings and a final ratio at most two proves the right limit exists. Applying (8) at equal lengths also identifies it with the particle law at the exit of the comparison chain. Complementing occupancies and reflecting gives exactly the shifted hole law in the theorem.

For the left limit use (5) and (2). Every subsequential local limit has $q_i\ge m$ for all $i$ and, after subtracting $m$, is stationary for the half-line with capacity $k$ and rate $\alpha$, by localization. Its current is $j$ by (3). It dominates the minimal law $L(\alpha,k)$, which has that same current. They agree by [Baryshnikov and Stolyar, Lemma 4](https://arxiv.org/pdf/2603.13610#page=9). Equivalently, couple in occupancy order. The upper chain can only accept a subset of the lower chain's inputs, and equal mean currents imply identical accepted counts. A difference on a finite prefix would yield different totals there by order, and with positive probability that prefix is isolated from output and filled completely in both chains, a contradiction.

## 6. Current bounds at every scale

For $1\le b\le N/128$,
$$
 \mathbb E|I(b)-jb|+\mathbb E|O(b)-jb|\le C b^{1-1/400}.
 \tag{9}
$$
Indeed, except on the failure event of (5), all sites in the first half have occupancy at least $m$ by (2), for large $N$. The initial heights there are bounded above by the constant-occupancy-$m$ template aligned at cut zero. The upper comparison at the left of §2 gives
$$
 \mathbb E(I(b)-jb)_+\le C(b^{9/10}+b N^{-1/50}),
$$
using Poisson second moments on the failure event. The mean is $J_N b$, so (3) also bounds the negative part. If $128b\le N\le 256b$, the exit estimate follows because $I(b)-O(b)$ equals the change in total occupancy. At either time (5) bounds its mean absolute deviation from $\rho N$ by $O(N^{1-1/100})$. For larger lengths, apply (8) between successively halved lengths, rounding up and stopping with length in $[128b,256b]$. The sum of the mean errors is $O(b^{1-1/400})$. Rounding times by at most one costs a bounded mean error.

### Binary regions

With $1\le n\le N/2$, the probability that any site $i\ge n$ has $q_i\ge m+2$ is $O(n^{-1/400})$. To see this take $b=\lfloor n/256\rfloor$ and inspect the event at time zero. Outside an exponentially unlikely clock event, at time $-b$ some site at or beyond $\lfloor n/2\rfloor$ already had occupancy at least $m+2$. Indeed to create a site at this level from below requires a transfer from a source already at this level, or an external entrance. Otherwise the high level would have to cross all intervening bonds in order. Thus by (2) at time $-b$ the initial segment before $\lfloor n/2\rfloor$ was at least $m+1$. The upper height comparison at the entrance from constant $m+1$ now bounds the subsequent input by
$$
 b\phi(\alpha,k-1)+O(b^{9/10})
$$
outside the small failure event of §2. By (1) this contradicts (9) except with the stated probability, by Markov's inequality. If $k=1$ the original event is impossible. The reflected hole argument at the other end uses the smaller capacity $m$ and $\phi(\beta,m)<j$. Consequently
$$
 \mathbb P\{\exists i\ge n:q_i>m+1\}
 +\mathbb P\{\exists i\le N+1-n:q_i<m\}\le C n^{-1/400}.
 \tag{10}
$$

The same estimates with a changed constant hold for occurrence at any time in an interval of length $n/512$. Trace the high level back to the initial time of that interval, reducing $n$ to $\lfloor n/2\rfloor$, and apply (10) at that time. The ordered-ring exception is uniform over all observation times. This proves the binary part of the theorem.

## 7. Approaching the left end

Let $n\to\infty$ with $n=o(N)$. We show
$$
 H_i(0)-H_0(0)=-\rho i+o_{\mathbb P}(n)
 \quad\text{uniformly for }0\le i\le K n
 \tag{11}
$$
for each fixed $K$. Normalize $H_0(0)=0$. Use the past up to $T=N/1024$ time units back. For any fixed $\epsilon>0$, with probability tending to one the region
$$
 \epsilon(n+t)\le i\le N/3,\qquad 0\le t\le T
$$
is binary above $m$ at times $-t$. For the upper restriction use (10) in time intervals grouped by dyadic ranges $2^h n\le n+t\le 2^{h+1}n$. Each range takes $O_\epsilon(1)$ applications of the interval estimate at scale $\epsilon 2^h n$ (take $\epsilon$ small), and the failure probabilities are summable with sum $O_\epsilon(n^{-1/400})$. The lower restriction uses (10) at scale $N/2$.

Also, uniformly in $0\le t\le T$,
$$
 H_0(-t)=-jt+o_{\mathbb P}(n+t).
$$
This notation means the supremum of the normalized errors tends to zero in probability. Use the same dyadic ranges, a fixed fine time mesh in each, (9) and monotonicity between mesh points. For a stationary whole-line binary process above $m$ with density parameter $r$, align its height $R_0(0)=0$. Then for fixed $C$,
$$
 R_i(-t)=-(m+r)i-f(r)t+o_{\mathbb P}(n+t)
 \qquad(0\le i\le C(n+t)).
$$
The temporal assertion follows by the same mesh argument using (4) for iid data. At each mesh time the spatial errors have independent-sum concentration. Monotonicity in time interpolates at all sites. Use common clocks with the finite chain on the shared bonds.

Take $\gamma<r<1/2$. Suppose $H_i(0)-R_i(0)<-\lambda n$ for some $i\le K n$ with fixed $\lambda>0$. Trace this inequality backwards. At every update within the binary region, the difference of the two minima in §4 is at least the minimum of the two differences. Thus some predecessor retains the inequality until we reach the beginning of the comparison or the boundary of the binary region. Except with probability tending to zero no such path can reach $N/3$ by time $T$, and its site index is always at most $(K+32)(n+t)$. This follows from the same ordered-ring estimate on dyadic time ranges and a union bound over starting cuts.

At a left crossing $i\le\epsilon(n+t)+O(1)$ the difference is bounded below by
$$
 (f(r)-j)t-C_1\epsilon(n+t)-o_{\mathbb P}(n+t)-O(1),
$$
using the bounded spatial slopes. Choosing $\epsilon$ small rules out the inequality there. At time $-T$ the difference is $(r-\gamma)i+(f(r)-j)T+o_{\mathbb P}(N)$ by (5) and the uniform comparisons, also ruling it out. With $0<r<\gamma$ reverse the inequalities using the maximum of the two differences as upper bound. Letting $r$ approach $\gamma$ on both sides proves (11).

## 8. Approaching the right end

Again take $n\to\infty$, $n=o(N)$. Write $x$ for distance **to the left** from the exit in units of $n$. Consider scaled heights
$$
 h_n(x,s)=\frac{H_{N-\lfloor nx\rfloor}(ns)-H_N(0)}{n},
 \qquad x,s\ge0 .
$$
We show local uniform convergence in probability to $js+\rho x$.

### Inequalities for a limit

These functions are relatively compact locally in the uniform topology after negligible interpolation, in the following elementary sense. Spatial slopes are bounded. On a fixed compact space-time rectangle the change at each cut between consecutive points of a time mesh is bounded by the corresponding Poisson count. For fixed mesh width $d>0$ the scaled counts are at most $2d$ with probability tending to one simultaneously over the $O(n)$ cuts and all mesh intervals. Thus subsequential limits are Lipschitz, and by (9) they have $h(0,s)=js$. By (10) and its interval version the spatial slopes lie in $[m,m+1]$ in the interior.

More explicitly, one can argue by contradiction to convergence in probability. If deviations on a compact rectangle have probability bounded away from zero, select a subsequence and realizations with those deviations and with the above bounds for progressively larger finite collections of rectangles and finer fixed meshes. Include the following comparisons for progressively more rational parameters, each of which holds with vanishing errors in probability. Diagonal extraction then gives a locally uniform limit $h$ satisfying all of them.

For $s>d>0$, $x>12d$ and $0\le r\le1$ the comparisons are
$$
 \begin{aligned}
 h(x,s)&\le df(r)+\max_{|y-x|\le12d}
  \{h(y,s-d)+(m+r)(x-y)\},\\
 h(x,s)&\ge df(r)+\min_{|y-x|\le12d}
  \{h(y,s-d)+(m+r)(x-y)\}.
 \end{aligned}
 \tag{12}
$$
These follow by majorizing or minorizing the initial data on the box by a translate of the corresponding plane, applying localization and (4), then continuity to remove rational restrictions. Integer rounding costs $O(1/n)$. At $x=0$ the lower comparison of §2 at the right gives
$$
 h(0,s)\ge d\phi(\beta,m+1)+
 \min_{0\le y\le12d}\{h(y,s-d)-(m+1/2)y\}.
 \tag{13}
$$

### The pinned boundary forces a single profile

Let $v=1-2\gamma>0$, $U=h-js-\rho x$. At every interior differentiability point (12) with $r=h_x-m$ gives $h_s=f(r)$. Therefore almost everywhere
$$
 U_s=v U_x-U_x^2\le v U_x .
$$
It follows that $U(x,s)\ge U(0,s+x/v)=0$. Indeed the Lipschitz function is nonincreasing along almost every straight characteristic of velocity $-v$ by Fubini, and continuity extends this to all of them.

If a smooth function $W$ touches $U$ from below at an interior point with $s>0$, then
$$
 W_s\ge v W_x-W_x^2.
 \tag{14}
$$
In fact the spatial slopes force $r=\gamma+W_x\in[0,1]$. Insert the touching function plus the affine part into the minimum in (12), then let $d\downarrow0$. At the boundary, if $W_x(0,s)=1/2-\gamma$, (13) gives
$$
 W_s(0,s)\ge\phi(\beta,m+1)-j>0.
 \tag{15}
$$

Suppose $U(x_*,s_*)>0$. Translate time so this occurs at time zero. Take a smooth nonnegative bump $\psi$ supported in an interval of strict positivity at time zero and positive at $x_*$. Put $a=1/2-\gamma$. For small $\epsilon>0$ choose a smooth cutoff $0\le\chi\le1$ on $[0,\infty)$ equal to one at zero and supported in $[0,\epsilon^2]$. Use
$$
 W(x,s)=\epsilon\psi(x+vs)-K\epsilon^2s
      -\int_x^\infty \chi(y)\,[a-\epsilon\psi'(y+vs)]\,dy .
$$
For fixed sufficiently large $K$, $W$ is a strict subsolution in the interior. Indeed $W_x$ lies between $\epsilon\psi'(x+vs)$ and $a=v/2$, where $p\mapsto vp-p^2$ increases. Also $W_s=\epsilon v\psi'(x+vs)-K\epsilon^2+O(\epsilon^3)$, so take $K>\|\psi'\|_\infty^2+1$. At zero $W_x=a$ and $W_s$ is smaller than the positive right side in (15) for small $\epsilon$. Initially $W\le U$, and for large $x$ it is nonpositive. But $W(0,x_*/v)>0=U(0,x_*/v)$. To make the contradiction precise subtract $\lambda/(S-s)$ from $W$ with $S>x_*/v$ and sufficiently small $\lambda>0$. The difference of $U$ and this new function has a negative minimum at a finite $x$ and $0<s<S$. Shifting the test function by a constant gives a touch from below contradicting (14) or (15). Hence $U=0$, proving the right-end profile.

## 9. From profiles to local laws

For a target site a diverging distance $n=o(N)$ from either end, take a comparison time $b$ a sufficiently small fixed multiple of $n$. At its start the box of radius $16b$ around the target is binary above $m$ with probability tending to one by (10), and the height error from a plane of slope $-\rho$ there is $o_{\mathbb P}(n)$ up to a common shift, by (11) or §8 and stationarity. Section 4 now gives the iid local limit. Together with the macroscopic interior this handles all diverging distances by subsequences.

Finally, to test either limiting boundary law at distances $s\to\infty$, choose for each $s$ a finite length $N\ge s^2$ so that the law of the first $s$ plus the desired fixed number of sites from that end is within $1/s$ in total variation of the corresponding limit. The preceding local result gives the stated tails. Both binary values occur infinitely often there almost surely. The event of eventual absence of one value has probability bounded by the limiting probability that a fixed block misses it, which tends to zero with block length. The two boundary laws are eventually binary above their respective baselines almost surely by (10), passed to finite blocks and then their union.

To check the precise zone convention, let $A_a$ for $1\le a<c$ be the length of the initial segment with all occupancies at least $a$. Use endpoint labels $A_c=0$ and $A_0=N$. Floor $\ell$ occupies sites $A_\ell+1,\ldots,A_{\ell-1}$. By (10), $N-A_{\ell-1}$ is tight. Also $A_\ell$ is tight by the left limit and the almost sure occurrence there of $m=\ell-1$. Thus this is the unique large stable zone. In the reflected case the binary assertion and the occurrence of both binary values at both ends give the same conclusion after undoing the reflection. This completes the strict case.
