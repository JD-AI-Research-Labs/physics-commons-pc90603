# PC-90603 work log · 23 December 2026

## Question and dependencies

The [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/4479) and [catalogue](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90603) concern part (i) of Conjecture 10. [Baryshnikov and Stolyar](https://arxiv.org/pdf/2603.13610) also ask which floor dominates the stationary spatial distribution. A limiting mean current alone does not distinguish the two Bernoulli densities carrying that flux, or identify the distributions near the two ends.

We checked the [earlier solution #5221](https://github.com/OpenRSI-Foundation/physics-commons/issues/5221) and its [proof](https://github.com/DTitovAI/physics-commons-research/blob/c0b6f962947eae585478292e1652cf640a796e66/pc-90603-two-boundary-current/proof.md), then the [rate result #5465](https://github.com/OpenRSI-Foundation/physics-commons/issues/5465) and its [proof](https://github.com/fykuang02/PC-90603/blob/73ee75b332cf1d042010a94b4e4c479ff601a910/README.md). These are solution submissions. The present result uses their height comparisons and the polynomial estimates stated in §2. We read the one-sided results, zone definitions, and Conjecture 10 in the primary paper. Part (ii) in the strict case gives a distinct target for extending the current arguments.

## Development

A spatial average of binary configurations can be a mixture of product laws. The average flux alone therefore did not establish the proposed local limit. We used two curved height profiles instead. Each has a strictly unfavorable drift for the corresponding extremum except near the left end. The mean drift in stationarity localizes both extrema there.

That argument fixes the integrated density and provides a power error. Comparing backward minimizing paths on binary boxes then gives a local comparison with two stationary product laws. We used the **same** product processes as bounds for chains with a common exit and comparable lengths. This bounds the rate of differential departures and allows a summation over dyadic lengths. The resulting current estimate applies on time scales much shorter than the chain.

A remaining issue was to rule out a different density on sublinear scales close to the right end. The pinned boundary and concavity give one inequality along characteristics. A small traveling test function with a modified endpoint slope forces the reverse inequality by the strict output condition. At the left, a backward comparison from a macroscopic time suffices.

At maximum current the drift comparison at a strict bottleneck no longer works. Instead we observed that the macroscopic height cannot grow faster than $1/4$ at any point, so equality of the stationary mean forces equality everywhere. This determines the slopes. A forbidden local maximum after an integer tilt excludes increasing sequences of floors.

## Review

* **First pass.** We checked upper and lower height tests after reflection, the comparison chain's maximizing floor, and the distinction between binary occupancies and the precise zone definition. We added the argument for the zone endpoints and made the rounding of the extrema templates deterministic up to integer shifts.
* **Full repeat.** We rechecked the source assumptions, all comparison directions, concentration powers, path exchange, the coupling at a common exit, propagation of large occupancies, dyadic time estimates, limiting inequalities and boundary test function. We checked the edge cases $\ell=1,c$ and the single-floor model, and the need for strictness in both directions. The README command reproduced [the recorded output](check_output.txt). No further error found in this pass.

* **Maximum-current extension.** We distinguished the zone endpoint labels from the initial runs of full occupancy at the left. For part (iii) we checked the stationary mean passage, ordering under integer tilts, identification of zone endpoints, conditional product laws and the separate argument when only one floor maximizes. We added the finite tilt and endpoint checks. The source review led to separate citations for single and multiple floors and a clarification of the hole convention.
* **Final repeat.** We rechecked the pinned prior estimates and the original conventions, both strict and maximum-current proofs, the stated exceptions, the reproduction files and the output. The checks passed without a further finding.

The small powers used in the strict case are sufficient for summability. No optimality claim is made for those powers. For several maximizing floors, proving that all limiting lengths equal $1/|\mathcal L|$ remains open here.
