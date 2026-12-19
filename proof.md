# How much common mass evolution can hide two expansion histories?

[Physics Commons PC-11761](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11761) asks when evolution compromises spectral sirens. [Ezquiaga and Holz](https://doi.org/10.1103/PhysRevLett.129.061102) discuss the danger of coordinated motion of spectral features. [Accepted contribution #3152](https://github.com/OpenRSI-Foundation/physics-commons/issues/3152) gives the transport equivalence, an example, and a local precision analysis. I use that equivalence. My question is quantitative and global. Given two expansion histories, what **minimum log-amplitude budget** is needed for exact ambiguity at a specified slope budget? What worst-case accuracy does that imply?

## Model and experiment

Let $d$ be true luminosity distance on $[0,D]$. Write $x_k(d)=\log(1+z_k(d))$ for each candidate background, with $x_k(0)=0$, continuously differentiable with strictly positive derivative. The common local joint template has at least one identifiable positive mass scale, e.g. a nonzero finite median. Both masses scale by the same factor. In world $k$ the source scale relative to the template is $\exp m_k(x_k)$, where $m_k$ is absolutely continuous and

$$
m_k(0)=0,\qquad |m_k|\le a,\qquad |dm_k/dx_k|\le b<1
$$

almost everywhere, with $a,b\ge0$. These are bounds on the entire drift and its local elasticity. They could be imposed by an external population model. This analysis does not infer them from stellar evolution. No bounds are imposed on second derivatives. The dimensionless marks can be held fixed in distribution.

With positive distance intensity on the covered interval, equal latent detector laws require the same log scale
$y(d)=x_k(d)+m_k(x_k(d))$ for both worlds, by conditioning and continuity. This is sufficient too. Choose a common distance intensity and pull it back under each distance relation, allowing arbitrary rate evolution including the volume and time factors as in #3152. It can vanish quadratically at zero. The marked Poisson laws including counts coincide. Any common detector operation on these latent variables, including thinning and noisy measurement, preserves equality. Necessity refers only to the latent law. Selection holes, unknown calibration or noninjective measurement can add ambiguities. External redshift information or constraints tying the rate to the masses can remove them.

## Exact threshold for two arbitrary histories

Define
$$
p=\max(x_1,x_2),\quad q=\min(x_1,x_2),\quad
L'=(1-b)\max(x_1',x_2'),\quad U'=(1+b)\min(x_1',x_2')
$$
with $L(0)=U(0)=0$. If $L'>U'$ anywhere the histories cannot coincide for any amplitude. Otherwise, writing $\Delta V=V(t)-V(s)$, the least feasible $a$ is
$$
a_*=\sup_{0\le s\le t\le D,\ t>0}
\frac{\max\{0,\ p(t)-q(s)-\Delta U,\ p(s)-q(t)+\Delta L\}}
{1+\mathbf{1}_{s>0}} .
$$
In particular the local anchor has weight zero in the denominator sum. The diagonal tests simultaneous amplitude feasibility.

**Proof.** Set $\ell=p-a$, $h=q+a$ except $\ell(0)=h(0)=0$. The chain rule requires $L'\le y'\le U'$ and $\ell\le y\le h$. Integrating between every pair gives exactly the displayed tests. Conversely put $V=U-L$ and define
$$
y(d)=L(d)+\sup_{r\in[0,D]}\{\ell(r)-L(r)-[V(r)-V(d)]_+\}.
$$
Each function inside the supremum has increments between zero and the increment of $V$. So does their supremum, hence it is absolutely continuous. Choosing $r=d$ proves the lower bound. For $r\le d$ use $\ell(r)+L(d)-L(r)\le h(d)$ and for $r\ge d$ use $\ell(r)-U(r)+U(d)\le h(d)$. Thus the anchor holds and inversion gives the required $m_k$. This also proves attainment. For piecewise linear paths, checking knot pairs suffices by linear interpolation of feasible knot values, applying the slope test on each segment.

## Fixed shape of the expansion history

Take flat matter plus cosmological constant,
$H(z)=H_0 E(z)$, $E(z)=\sqrt{1-\Omega+\Omega(1+z)^3}$ with fixed $0\le\Omega\le1$. Write
$$
F(x)=e^x I(x),\qquad I(x)=\int_0^x e^v/E(e^v-1)\,dv,\qquad F(x)=H_0d/c .
$$
Let $x$ denote the lower $H_0$ world and $w$ the higher, with ratio $r\ge1$. Then
$$
1\le w'/x'\le r,\qquad (w'/x')(0)=r .
$$

Indeed $F(w)=rF(x)$ and $F''=F+(3-d\log E/dx)e^{2x}/E>0$ as the logarithmic derivative is at most $3/2$. This yields the upper bound. For the lower one $F'/F=1+I'/I$ is decreasing for $x>0$. To see this, $k=(\log I')'=1-d\log E/dx$ is nonincreasing, so $k(x) I(x)\le I'(x)-I'(0)< I'(x)$, hence $(I'/I)'<0$. Logarithmic differentiation gives the result. The endpoint follows from $F'(0)=1$.

Consequently **the slope test is exactly** $r\le(1+b)/(1-b)$. When it passes, $g=w-x$ is nondecreasing and
$$
\boxed{a_*=\max\{g(D)/2,\ \sup_d[g(d)-b x(d)]\}.}
$$
For pairs with $s>0$ the two numerators reduce to $g(t)-b\Delta x$ and $g(t)-b\Delta w$, bounded by $g(D)$ and attained on the final diagonal. The anchor gives the remaining term. Thus a high-redshift lever arm and a local calibration can constrain different parts of the same evolution.

## A sharp systematic floor

With only the slope restriction, or sufficient amplitude as above, take $r=(1+b)/(1-b)$. With no amplitude cap the explicit common curve $y=(1+b)x$ works since $(1+b)x'/w'-1$ lies in $[-b,b]$. For a finite cap use the envelope instead. For any estimate $T$ of $H_0$ based on any number of such detections, at least one world has
$$
\mathbb E|T/H_0-1|\ \ge\ (r-1)/(r+1)=b .
$$
Indeed the expectation of $T$ is common if integrable. The harmonic mean of the two targets minimizes the maximum absolute relative bias, attaining the stated value. Jensen gives the loss bound, which also holds for nonintegrable absolute loss. This carries over to $H(z)$ at each fixed redshift because the shape is fixed. With the ideal exact curve the worst-case guarantee $b$ is attainable by $c\,y(d)/d$ in the limit at zero (take the limsup if necessary), since $x'(0)=H_0/c$. Thus the bound is sharp in that ideal experiment. Finite noisy data can do worse.

For a fit forcing a stationary feature, if an exact fit exists then $H_{\rm fit}/H_{\rm true}$ lies in $[1-b,1+b]$ by the anchor. Every ratio there is attainable with slope bounds alone. Set $m_{\rm true}=x_{\rm fit}-x_{\rm true}$ at matched distance. The derivative ratio above, or its reciprocal, verifies the bound everywhere. With an amplitude cap also require $|x_{\rm fit}(D)-x_{\rm true}(D)|\le a$, sufficient by monotonicity. This concerns exact fits, not the output of a misspecified least-squares estimator.

## Interpretation and checks

For illustration choose $b=0.05$, $\Omega=0.3$, $r=21/19$. At the distance corresponding to lower-world redshift 4, the other redshift is about 4.35279. The diagonal alone requires $a\ge0.03409$ (rounded). The explicit slope-only witness there has source shifts of about +8.38% and +1.24%. These witness shifts need not minimize amplitude. A joint model with a common free drift cannot guarantee 1% accuracy on this class even with an arbitrarily large catalogue. A tighter external amplitude or slope restriction excluding the paired histories breaks **that pair**. It need not preserve statistical precision.

The script independently propagates exact rational intervals across 1,200 piecewise-linear pairs, checks attainability and a smaller budget, and recomputes the example by quadrature and inversion. These are tests of the derivation. The illustration does not establish which metallicity or delay models realize the drift. No [ET mock challenge](https://arxiv.org/abs/2602.17756) data are used. The result is a conditional bound for judging population priors, with no forecast of typical ET errors.
