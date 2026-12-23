# Maximum current and the order of the zones

This is a second spatial result for the [same model](proof.md). It uses the height comparisons in §§2 and 4 and the compactness argument of [§8](boundaries.md). The argument below requires only the qualitative current limit from [Titov #5221](https://github.com/OpenRSI-Foundation/physics-commons/issues/5221) and the qualitative versions of the comparison bounds.

## 10. Result and boundary laws

Suppose now that $j=1/4$. For $r=\alpha,\beta$ write $c_r=\min\{a:\phi(r,a)=1/4\}$. By the current formula both are finite and the set of maximizing floors is
$$
 \mathcal L=\{c_\beta,\ldots,c-c_\alpha+1\}.
$$
For $1\le a<c$ write $A_a$ for the length of the initial segment with all occupancies at least $a$. Use endpoint labels $A_0=N$ and $A_c=0$. Thus floor $a$ occupies sites $A_a+1,\ldots,A_{a-1}$.

**Result.** Both endpoint laws in [Conjecture 10(iii)](https://arxiv.org/pdf/2603.13610#page=21) hold. The zones outside $\mathcal L$ have tight total length. Every subsequential macroscopic limit is a partition into the allowed floors in decreasing order, with density $a-1/2$ on the zone of floor $a$. Bulk local laws are fair product laws within these zones in the sense of §12. When $\mathcal L$ is a singleton this proves the spatial assertion of part (iii), with the local limit holding at all sites receding from both boundaries. For several maximizing floors, the limiting lengths in this result can be random or zero. We leave positivity and convergence of all these lengths to the common fraction $1/|\mathcal L|$ open.

At the left, every subsequential local limit is stationary on the half-line, dominates $L(\alpha,c)$ and has current $1/4=\phi(\alpha,c)$. Hence it equals $L(\alpha,c)$ by the equal-current argument of §5. Reflect for the other end. Thus the limits, recording particles at the left and holes at the right, are respectively
$$
 c-c_\alpha+L(\alpha,c_\alpha),\qquad
 c-c_\beta+L(\beta,c_\beta)
$$
by [Baryshnikov and Stolyar, Theorem 1(ii)](https://arxiv.org/pdf/2603.13610#page=6) for $c\ge2$. By its effective-floor conclusion, each law eventually takes just the two values at its effective floor and both occur infinitely often almost surely. For $c=1$ the shifts vanish and the support is binary from the outset. Both values occur infinitely often by [Proposition 7](https://arxiv.org/pdf/2603.13610#page=13), or by the fair tail limit in §12.

Write $a_+=\max\mathcal L$ and $a_-=\min\mathcal L$. The left law gives tightness of $A_{a_+}$ since the value $a_+-1$ occurs at finite distance almost surely. For the other side, a site below $a_--1$ would force all subsequent sites to be at most $a_--1$ by (2). The right limit has particle value $a_-$ at finite distance almost surely. Thus $N-A_{a_--1}$ is tight as well. This proves the claimed tightness outside the maximizing interval.

## 11. Heights at maximum current

Let $n\to\infty$ be a length scale. We can use the whole chain with $n=N$, or start at a fixed end and take $n=o(N)$. For the right end use reflected holes so that the coordinate always increases in the direction of motion. Consider
$$
 h_n(x,s)=\frac{H_{\lfloor nx\rfloor}(ns)-H_0(0)}{n},\qquad s\ge0,
$$
on the unit interval or on growing intervals tending to the positive half-line. Use linear interpolation in space. One may also interpolate between integer microscopic times, with negligible sup error on compact sets by Poisson tails. The bounded spatial slopes and time-mesh estimates in §8 give tightness locally in the uniform topology. Every subsequential law is supported on Lipschitz limits $h$.

For any $p\in[0,c]$ write $p=m+r$ with integer $0\le m\le c-1$, $0\le r\le1$, and put $F(p)=r(1-r)$. The value at an integer is unambiguous. The local upper and lower bounds (12), with this $m$ and the present spatial orientation, state that
$$
 \min_{|y-x|\le12d} B(y)\le h(x,s)-d F(p)
 \le \max_{|y-x|\le12d} B(y),\qquad
 B(y)=h(y,s-d)+p(y-x).
 \tag{16}
$$
Here $0<d<s$ and the box lies in the interior. No binary restriction on the actual process is needed when comparing to a plane. Its template stays binary above $m$ on the whole line. These inequalities pass to the limit almost surely by closedness for rational choices and continuity. In particular at differentiability points
$$
 h_s=F(-h_x)\le 1/4
$$
by taking $p=-h_x$. By Fubini, absolute continuity and then continuity in $x$, the increment of $h$ between times $s_1<s_2$ is at most $(s_2-s_1)/4$ everywhere.

In stationarity the expected increment before scaling is $J_N n(s_2-s_1)$, up to bounded interpolation errors. Poisson domination gives uniform integrability at fixed points. Thus the expected limiting increment is exactly $(s_2-s_1)/4$. Equality follows almost surely simultaneously at rational points and then everywhere. Hence
$$
 h(x,s)=h(x,0)+s/4,\qquad P(x)=-h_x(x,0)\in\{1/2,3/2,\ldots,c-1/2\}
 \quad\text{a.e. in }x.
 \tag{17}
$$

For every integer $p\in[0,c]$, $h(x,0)+p x$ cannot have a local maximum in the interior, even a non-strict one. Otherwise (16) with a small box about the maximum contradicts (17) since $F(p)=0$. This forces $P$ to be nonincreasing up to null sets. Indeed if at two differentiability points in increasing order the half-integer values increased, choose an integer strictly between them. The tilted function would have positive derivative at the first point and negative derivative at the second, so it would attain an interior maximum between them.

On the macroscopic scale the tightness in §10 excludes all positive-length intervals outside the allowed floors. Precisely, along any jointly converging subsequence of profiles and normalized zone endpoints,
$$
 \frac{A_a}{N}\ \longrightarrow\ |\{x:P(x)>a\}|
 \tag{18}
$$
in the joint limiting law. To see the identification deterministically under uniform profile convergence, choose a point inside a constant-slope interval. If $P>a$, a shorter interval just to its right has average occupancy above $a$. Some site there exceeds $a$, forcing all earlier sites to be at least $a$ by (2). If $P<a$, an interval just to the left contains a site below $a$. There are finitely many constant-slope intervals and $P$ never equals $a$ on them. This proves the identification, also at $a=0,c$. Equivalently one can apply it in an almost surely converging realization of the joint laws. In particular the interval of slope $-(a-1/2)$ and the limiting zone of floor $a$ agree up to endpoints.

## 12. Local limits and the singleton case

Here is the precise bulk interpretation when the partition may be random. Along a converging subsequence take deterministic sites $i_N$ with $i_N/N\to x\in(0,1)$, assuming the limiting partition has no interface at $x$ almost surely. Jointly with the limiting integrated profile, the law on a fixed block around $i_N$ converges to the following law. Conditional on the profile, take independent variables $a-1+\mathrm{Bernoulli}(1/2)$ on this block, where $P(x)=a-1/2$. This applies for almost every deterministic $x$ and also with an independent uniform macroscopic observation point.

For detail, use a small time $b=dN$ and the box of radius $16b$ in §4. Outside an event of arbitrarily small limiting probability for small $d$, the limiting profile is linear throughout a larger box, say of radius $32d$ in scaled coordinates. By uniform convergence the initial plane error on the smaller box is $o(N)$ there. The occupancies on that box must actually be binary above $a-1$, by applying (2) to averages on both flanking intervals. The same conclusions may be used in a coupling of the initial profiles with their limit, with future clocks and initial comparison processes sampled independently of this coupling.

For fixed small $\eta$, apply (6)–(7) with $r=1/2$ and the two comparison processes of densities $1/2\pm\eta$. The common clocks give the local sandwich with error probability tending to zero on the stated initial event. The binary comparison laws are product measures independent of the initial profile, and the discrepancy probability on the fixed block is at most its length times $2\eta$. By (17) the integrated occupancy profile at time $b$ differs from its initial value by $o_{\mathbb P}(1)$ after division by $N$. Stationarity can therefore transfer the joint conclusion to the observation time zero. Send $\eta$ and then $d$ to zero.

This argument also shows directly that both boundary laws in §10 converge to their fair binary product laws at infinity. Indeed a stationary half-line with either law admits the same scaling argument (16)–(17), with mean flux exactly $1/4$. Its eventual binary support forces the only slope away from zero to be $-(a-1/2)$ for effective floor $a$. Apply the local comparison at scaled distance one.

When $\mathcal L=\{\ell\}$, the profile on $[0,1]$ is deterministic with $P=\ell-1/2$. At scales $n=o(N)$ measured from the left, (10) is not needed. Tightness of $A_\ell$ and $N-A_{\ell-1}$ from §10 directly puts every compact subinterval of the positive scaled half-line on this binary floor with probability tending to one. Hence (17) forces the same deterministic slope there. The reflected argument works from the right. Applying §4 at each such scale and taking subsequences covers every sequence receding from the boundaries, and proves the singleton assertion.
