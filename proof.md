# Selection of a single floor by a strict current bottleneck

Sections 1–9 treat a strict bottleneck. [Sections 10–12](critical.md) give the complementary maximum-current results, including the case of several maximizing floors.

## 1. Statement

Consider the open multi-floor TASEP of [PC-90603](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90603) at fixed capacity $c\ge1$ and $0<\alpha,\beta\le1$. Occupancies are $q_i\in\{0,\ldots,c\}$. An entrance clock of rate $\alpha$ adds one if $q_1<c$, a bond clock of rate one transfers one if $q_i>q_{i+1}$, and an exit clock of rate $\beta$ removes one if $q_N>0$. Use independent Poisson clocks and the unique stationary law. Write $\phi(r,k)$ for the limiting current at entrance rate $r$, unit exit and capacity $k$, with $\phi(r,0)=0$.

This addresses the spatial question in [Baryshnikov and Stolyar, Conjecture 10(ii)](https://arxiv.org/pdf/2603.13610#page=21), beyond the current formula in part (i). Suppose the maximizing floor $\ell$ in
$$
 j=\max_{1\le i\le c}\min\{\phi(\alpha,c-i+1),\phi(\beta,i)\}
$$
is unique and its two entries differ. Reflect and complement occupancies if needed, so that
$$
 m=\ell-1,\qquad k=c-m,\qquad
 j=\phi(\alpha,k)<\phi(\beta,m+1).
$$
Then $0<j<1/4$. Set $f(u)=u(1-u)$, choose $0<\gamma<1/2$ with $f(\gamma)=j$, and put $\rho=m+\gamma$. Monotonicity and uniqueness imply
$$
 \phi(\beta,m)<j,\qquad \phi(\alpha,k-1)<j .
 \tag{1}
$$
Indeed use the adjacent floors when present, and capacity zero otherwise.

**Theorem.** Under these hypotheses the following hold.

* Uniformly over prefixes, $\max_{0\le i\le N}|\sum_{h=1}^i q_h-\rho i|=O(N^{1-1/100})$ with probability tending to one.
* With probability tending to one all sites in $[s_N,N+1-s_N]$ have occupancies in $\{m,m+1\}$, for every $s_N\to\infty$. Around **any** sequence of sites whose distances from both ends diverge, the law converges locally to the product of $m+\mathrm{Bernoulli}(\gamma)$ variables.
* At the left, the stationary laws converge locally to $m+L(\alpha,k)$, where $L$ is the minimal stationary half-line law. At the right, with sites numbered from the exit and recording holes $c-q_i$, the limit is $c-\ell$ plus the limit at the entrance of chains of capacity $\ell$, input $\beta$ and exit $\gamma$. This latter limit exists. The left and right laws at infinity have independent binary coordinates above their respective baselines, of densities $\gamma$ and $1-\gamma$, in the sense of convergence of shifted laws.

Throughout we give the right law directly in hole coordinates. To write it as a particle law in the paper's notation $H_r$, apply the switch $\updownarrow$ of [§3](https://arxiv.org/pdf/2603.13610#page=13), that is, replace each recorded hole count $h$ by $c-h$.

In the zone convention of [Baryshnikov and Stolyar, pp. 14–15](https://arxiv.org/pdf/2603.13610#page=14), the selected zone has size $N-O_{\mathbb P}(1)$. The strict case makes no claim about ties.

Sections 2–4 below establish the quantitative profile and interior comparisons. [Sections 5–9](boundaries.md) prove the boundary statements and extend the local limit to every diverging distance.

## 2. Heights and quantitative inputs

At cuts $0,\ldots,N$ take integer heights $H_i$ with $q_i=H_{i-1}-H_i$. Each accepted event raises the corresponding height by one. The tests at the two ends are $H_0-H_1<c$ and $H_{N-1}>H_N$. Inside the test is
$$
 H_{i-1}+H_{i+1}>2H_i.
$$
Hence common clocks preserve height order, by inspecting equal heights at an updated site, and commute with common integer shifts. They also preserve occupancy order for equal capacities and rates. A larger state alone can transfer only from a strictly larger source and a smaller one alone only into a strictly smaller destination. In stationarity
$$
 q_j\le q_i+1\quad (i<j).
 \tag{2}
$$
This holds at empty and is preserved by each event. For a transfer from $a$ to $b<a$, every later site was at most $b+1\le a$ and earlier sites were at least $a-1$. Every state can drain to empty.

We build on [Titov, §§2–6](https://github.com/DTitovAI/physics-commons-research/blob/c0b6f962947eae585478292e1652cf640a796e66/pc-90603-two-boundary-current/proof.md) and use the quantitative estimates in [Kuang, §§1, 4–5](https://github.com/fykuang02/PC-90603/blob/73ee75b332cf1d042010a94b4e4c479ff601a910/README.md). Here are precisely the inputs used. With $J_N$ the common stationary current,
$$
 |J_N-j|\le C N^{-1/10}.
 \tag{3}
$$
On a half-line of capacity $a$ with entrance rate $r$, let $G_i$ be the increase in height in time $b$.

* From empty, $\mathbb E\max_{0\le i\le16 b}G_i\le b\phi(r,a)+C b^{9/10}$, also valid for $a=0$.
* From either alternating binary start, $a\ge1$, $\mathbb E\min_{0\le i\le16 b}G_i\ge b\phi(r,a)-C b^{9/10}$.

These use the slightly weaker power $1/10$ in place of Kuang's $(\log(2+b)/b)^{1/8}$ and take the length parameter in §5 to be $32b$ for integer $b$. They are analytic estimates from earlier solution submissions. We also use the one-floor formula $\phi(r,1)=f(\min(r,1/2))$ and the identification of $\phi$ as the current of $L$, from [Baryshnikov and Stolyar, §2](https://arxiv.org/pdf/2603.13610#page=5).

### Local comparisons

Influence from distance $D\ge 12 b$ within time $b$ requires a sequence of ordered rings along consecutive cuts. A prescribed direction costs at most $b^D/D!$ for the first $D$ necessary rings. Thus one may localize comparisons to distance $12b$ on either side, with exponentially small error probability, including comparisons throughout the time interval. Rounding distances by a bounded amount is harmless.

For deterministic initial data the preceding one-sided bounds hold as inequalities for the realized extrema, with a larger $C$ and failure probability smaller than any power of $b^{-1}$. Here and below this also works for a single deterministic target cut in a box of size $O(b)$. Truncate the half-line beyond $32b$ by localization. Split time into independent slabs of length at most one. Cap each cut's count per slab at $\log^2(2+b)$ rounded up, retaining the first rings. By Poisson tails the exception is smaller than every inverse power, including its contribution to means by Cauchy–Schwarz. Changing one capped slab changes subsequent heights in sup norm by $O(\log^2(2+b))$ by contraction. The bounded differences inequality gives the assertion.

On the whole line a deterministic rounded plane of slope $-(m+r)$, $0\le r\le1$, has increment at a prescribed cut
$$
 b f(r)+O(b^{9/10})
 \tag{4}
$$
with the same failure estimate, uniformly in $r$. Subtract the baseline $m$. The binary evolution is ordinary TASEP. The iid Bernoulli law of density $r$ is invariant, as seen by telescoping the interchanged word probabilities in the generator on cylinder functions. Its mean increment is $bf(r)$. Couple to that law on a box of radius $16b$, aligning initial heights at the cut. The expected initial height discrepancy in sup norm is $O(\sqrt b+1)$ by the maximal inequality for centered independent sums. Contraction and localization bound the difference of the expected increments accordingly. Apply the slab estimate. The same high probability estimate holds from iid data by Hoeffding's inequality on initial prefixes. All estimates are uniform over polynomially many specified comparisons by a union bound.

A constant occupancy $m$ near the left end gives the empty upper comparison of capacity $k$ after subtracting the baseline. At the right reflect and count holes. Constant $m$ then gives capacity $m$ from empty. An alternation $m,m+1$ gives the alternating lower comparison of capacities $k,m+1$ at the respective ends. These subtractions are on half-lines, where the subtracted baseline cannot be lost. In particular at the right the upper speed is strictly below $j$ and the lower speed strictly above $j$ by (1) and the hypothesis.

## 3. Pinning the macroscopic profile

Put $b=\lfloor\sqrt N\rfloor$, $w=N^{3/4}$, $\delta=N^{-1/100}$. Choose two functions $P_\pm$ on $[0,N]$ vanishing at zero. Their derivatives are
$$
 P_-'=m+\gamma-\delta,\qquad P_+'=m+\gamma+\delta
$$
except within $2w$ of the ends. Within $w$ of each end use $P_-'=m$ and $P_+'=m+1/2$, interpolating the derivatives linearly in between. Take $N$ sufficiently large. Define
$$
 A=\max_i (H_i+P_-(i)),\qquad B=\min_i (H_i+P_+(i)).
$$
Over a block of length $b$, compare with initial heights $\lceil A\rceil-\lfloor P_-\rfloor$ and $\lfloor B\rfloor-\lceil P_+\rceil$. These dominate and minorize the true initial heights respectively. Up to integer shifts the templates are deterministic.

For a cut farther than $12b$ from both ends, either comparison profile differs from its rounded tangent on the local box by $O(1+b^2/w)$. Thus (4) gives an upper speed at most $j-c_0\delta$ for the first and a lower speed at least $j+c_0\delta$ for the second before the errors, since $f'(\gamma)>0$. Within $12b$ of the right end use the strict bounds of §2. Within $12b$ of the left end the speeds are bounded in the required directions by $j$ without strictness. Simultaneously, except with failure probability smaller than every inverse power of $N$,
$$
 A(b)-A(0)\le jb+C b^{9/10}-c_0\delta b\,{\bf1}_{E_-},
 \qquad
 B(b)-B(0)\ge jb-C b^{9/10}+c_0\delta b\,{\bf1}_{E_+},
$$
where $E_-$ or $E_+$ means the corresponding final extremum has a maximizing or minimizing cut, respectively, beyond the first $12b$ cuts. The curvature error fits the displayed bound.

Each extremum minus $H_0$ is stationary, so both increments have expectation $J_N b$. On the failure event the increments are bounded by total attempts, with polynomial second moment. By (3),
$$
 \mathbb P(E_-\cup E_+)=O(N^{-1/25}).
$$
On the complementary event both extrema at time $b$ are within $O(b)$ of $H_0(b)$, by the bounded slopes. Since $|P_\pm(i)-\rho i|\le C(w+\delta N)$, stationarity proves
$$
 \mathbb P\big\{\max_i|H_i-H_0+\rho i|>C N^{1-1/100}\big\}
 \le C N^{-1/25}.
 \tag{5}
$$
The strict inequalities at the right end are important here.

## 4. A binary comparison in the interior

On any compact subinterval of $(0,1)$ the occupancies are binary above $m$ with high probability. Indeed a site below $m$ forces the whole suffix beyond it to be at most $m$ by (2), and a site above $m+1$ forces the preceding prefix to be at least $m+1$. Either contradicts (5) there. This persists on a smaller compact interval through a sufficiently short fixed multiple of $N$ units of time, by localization to the binary dynamics.

We give a local comparison also used later at other scales. In a binary box above baseline $m$ use heights $H_i+mi$ to reduce to baseline zero. On a ring of the cut clock the update is exactly
$$
 H_i\longleftarrow\min\{H_{i-1},H_{i+1}+1\}
$$
in the reduced variables. For a target at time $b$ one can follow a minimizing path backwards, choosing the attaining neighbor at each update. Its cost is the number of steps to the right in backward time. The final height equals the starting height plus that cost, and is at most the corresponding value for any allowed path. Paths at neighboring targets whose positions reverse order must meet, since clocks are asynchronous. Exchanging their pasts at a meeting gives the following rule. For solutions $U,V$, if a minimizing path for $U_i$ ends at time zero farther right than one for $V_{i+1}$, then
$$
 U_i+V_{i+1}\ge V_i+U_{i+1}
 \quad\text{at the final time}.
 \tag{6}
$$
This says $q^U_{i+1}\ge q^V_{i+1}$.

Suppose the reduced initial profile on a box of radius $16b$ is within $D$ of a plane of slope $-r$, up to an additive constant. With overwhelming probability all target paths at its center stay inside by localization. The final height is the plane value plus $bf(r)+O(D+b^{9/10})$ by contraction and (4). A minimizer with initial position $z$ for target $i$ has the same cost if used as a competitor for the planes of parameters $r\pm h$. Comparing the two final values gives
$$
 |i-z-bf'(r)|\le bh+C(D+b^{9/10})/h
 \tag{7}
$$
for $0<h<\min(r,1-r)$. Indeed $(r'-r)(i-z)\ge b(f(r')-f(r))-O(D+b^{9/10})$ for each competitor $r'$. The argument uses only the deterministic plane estimates on the common clocks.

Take $b$ a sufficiently small fixed multiple of $N$ and the target a fixed interior fraction from both boundaries. Compare the process with stationary whole-line binary systems at densities $\gamma\pm\eta$, $\eta=N^{-1/400}$, using common clocks. For the actual process $D=O(N^{1-1/100})$ by (5), and for the iid systems this holds by independent-sum concentration. In (7) take $h=\eta/4$. The error is less than $b\eta/2$ for large $N$. The characteristic speeds differ by $2\eta$, so (6) sandwiches the occupancy between the two shifted equilibrium values. For example, the higher density has the rightmost origin and is used at the left target in (6). The exception costs $O(N^{-1/25})$ in probability. For any fixed block the same holds simultaneously. The two comparison systems may be initially ordered by common uniforms, in which case their mismatch probability at a given site is $2\eta$ at the final time.

This proves local convergence in the macroscopic interior. The same argument applies at any diverging scale with a binary initial box and plane error $o(b)$ in probability. In that case take fixed small $\eta$, let $b\to\infty$, then $\eta\downarrow0$.
