---
author: 'Lior Isthmus\textsuperscript{1}'
short-author: Lior Isthmus
date: '18 December 2026 (Overview v1.0)'
lang: en
status: Companion overview
overview-version: '1.0'
manuscript-version: '1.2'
bibliography: references.bib
link-citations: true
---

<div id="sec:overview-title"></div>

# From two twistor classes to analytic Einstein germs

Theorem and section numbers refer to [*A projective twistor correspondence for local analytic Einstein germs*](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.pdf), version 1.2.

\footnotetext[1]{Email: \href{mailto:lioristhmus@proton.me}{\nolinkurl{lioristhmus@proton.me}}}
\setcounter{footnote}{1}

```{=latex}
% Do not store temporary source paths in imported figure dictionaries.
\ifdefined\pdfsuppressptexinfo
\pdfsuppressptexinfo=2\relax
\fi
```

\tableofcontents

<div id="sec:googly"></div>

## 1. The gravitational googly problem

Penrose's nonlinear graviton describes half-flat geometry [@Penrose1976]. Can the two Weyl chiralities interact within the same twistor conventions? This is the gravitational googly problem [@Penrose2015].

The local analytic formulation in this paper has three requirements. Two independent classes of weights $2$ and $-6$ on one marked twistor germ must generate the coupled geometry. The prescribed gluing maps and their inverses must converge. Every marked analytic Einstein germ must arise and yield both complete curvature records.

Fix a point, a full spin frame and $\Lambda$ in $\operatorname{Ric}(g)=\Lambda g$. No independently constructed Einstein metric is supplied as input. The two classes generate the contact geometry, optical bundle and Einstein scale. At each order we correct the gluing so that the scale extends across all null directions. Theorem 2.4 covers all Weyl types in complex dimension four for every $\Lambda$, including zero. Theorems 9.10–9.12 give the operator realization. Coupled reality selects the Lorentzian germs.

\newpage

<div id="sec:classes"></div>

## 2. Two classes on one twistor germ

Fix a point $o$ and a full spin frame. Write $S,S'$ for the two symplectic spin spaces, each of complex dimension two. The input space $T_0$ is the germ of $\operatorname{Tot}(\mathcal O(1)\oplus\mathcal O(1))$ along the entire zero line over $\mathbb P(S')$. At fixed $\Lambda\in\mathbb C$ the free data are

$$
\mathcal A_\Lambda=\mathscr H_2(T_0)\oplus\mathscr H_{-6}(T_0),
$$

where $\mathscr H_m$ denotes analytic Čech cohomology in degree one and weight $m$ on the two standard charts. Why these two weights?

Write $w=(w^0,w^1)$ for the fiber coordinates and $\zeta$ for the north coordinate on the line. At fiber degree $n$ a north-chart coboundary removes all powers $\zeta^h$ with $h\geq0$. The south-chart change contributes the factor $\zeta^{m-n}$ and removes all powers with $h\leq m-n$. The surviving powers satisfy

$$
m-n+1\leq h\leq-1.
$$

For $m=2$ the first surviving term has degree four in $w$ and a single Laurent power $\zeta^{-1}$. For $m=-6$ it has degree zero and five powers, $\zeta^{-1}$ through $\zeta^{-5}$. These are the five components of a Weyl spinor in each chirality, encoded in different variables.

More generally, at degrees $r+4$ and $r$ respectively, the normalized coefficients give

$$
\begin{aligned}
U_r^+&\in\operatorname{Sym}^{r+4}S^*\otimes\operatorname{Sym}^{r}(S')^*,\\
U_r^-&\in\operatorname{Sym}^{r}S^*\otimes\operatorname{Sym}^{r+4}(S')^*.
\end{aligned}
$$

In the resulting metric these are the $r$th covariant derivatives of the two Weyl spinors at $o$, symmetrized separately in all primed and unprimed indices. They are the free curvature data of the null-data description [@Penrose1980, §§2–3]. Theorem 3.1 identifies the analytic classes with precisely the two sequences satisfying $\|U_r^\pm\|_{\mathrm{ev}}\leq Cr!R_0^{-r}$ for some $C,R_0>0$. The norm is the supremum over the unit spinor balls. The inverse series converge after shrinking the fiber neighborhood.

How do the two classes act together? Start in a contact chart of $\mathbb P(T^*T_0)$ with form $dw^0+\varrho\,dw^1+s\,d\zeta$. The negative record determines a dual representative $G(e,s,\varrho)$, where $e=-w^0-\varrho w^1-\zeta s$. The two first-order contact Hamiltonians are

$$
h_+=\partial_{w^1}F_2-\varrho\,\partial_{w^0}F_2,\qquad
h_-=-\partial_sG+\zeta\,\partial_eG.
$$

Here $F_2$ represents the positive class. Differentiate $G$ before substituting for $e$. For instance, $F_{-6}=24/\zeta$ gives $G=e^4/\varrho$. Take $F_2=(w^0)^4/\zeta$. The operator $(\partial_{w^1}-\varrho\partial_{w^0})\partial_s$ kills every sum of the two kinds of lifts but acts nontrivially on their mixed contact bracket (Proposition 9.1). On either pure axis the contact space is the projectivized cotangent germ of the classical twistor threefold (Theorem 8.2).

\newpage

<div id="sec:sky"></div>

## 3. Contact geometry and the Einstein scale

The contact fivefold $Z$ parametrizes short complex null rays $\gamma$. Those through $x$ form its *sky*, a compact Legendrian quadric $Q_x$. The pairs $(x,\gamma)$ with $x\in\gamma$ form the incidence space $F$ ([Figure 1](#overview:physical-sky-top)).

<div id="overview:physical-sky-top"></div>

![The physical sky and the Einstein scale. The projections forget the ray or the point. Solid and dashed lines on $Q_x\simeq\mathbb P^1\times\mathbb P^1$ show its two rulings. A holomorphic optical section $s$ gives the same density $\sigma(x)$ along every ray through $x$ (Propositions 5.3–5.4).](figures/physical-sky.png){#fig:physical-sky width=91%}

In $T_xM\simeq H^0(Q_x,\mathcal O(1,1))$, products of linear forms from the two rulings give the ray directions. Their Segre quadric fixes the conformal class [@LeBrun1983, §§III.1–III.3].

How does one select an Einstein metric? As $x$ moves along $\gamma$, the planes $T_\gamma Q_x$ move inside the contact plane at $\gamma$. They determine a ray equation. In an affine parameter for an auxiliary metric $g_{\mathrm{aux}}$ it reads

$$
y''+P(k,k)y=0,
$$

where $k$ is the ray tangent and $P$ is the Schouten tensor of $g_{\mathrm{aux}}$. The two-dimensional solution spaces form the optical bundle $\mathcal E_J$ over $Z$, independent of the auxiliary metric.

A holomorphic section near a whole sky evaluates on each nearby $Q_x$ in the fixed density line $\mathcal E[1]_x$. Since $Q_x$ is compact and connected, this value $\sigma(x)$ is constant on $Q_x$. Thus $\sigma$ solves the equation in every null direction. A quadratic form vanishing on the null cone is pure trace, so

$$
(\nabla^2\sigma+P\sigma)_0=0,\qquad
g_{\mathrm E}=\sigma^{-2}g_{\mathrm{aux}}.
$$

The subscript denotes the trace-free part. If $\sigma(o)\ne0$, then $g_{\mathrm E}$ is Einstein near $o$ [@LeBrun1985]. The challenge is to extend the selected section as the contact gluing changes.

\newpage

<div id="sec:coupling"></div>

## 4. How the two chiralities interact

Consider the two waves in Proposition 9.2, in complex coordinates with independent amplitudes $t,s$. Each wave by itself is an exact vacuum solution. Their curvature forms have opposite chiralities. With $\eta=2\,du\,dv-2\,dx\,dy$, the joint trial gives

$$
\begin{aligned}
g&=\eta+t f(u)\,dx^2+s q(x)\,dv^2,\\
\operatorname{Ric}(g)&=\tfrac12tsq(x)f''(u)\,dx^2.
\end{aligned}
$$

The trial metric is nondegenerate. Its conformal geometry gives contact gluing and compact skies. Can we extend the scale chosen on each axis? Set $f=u^3$, $q=x^2$ and work modulo $t^2$ and $s^2$. The coefficient of $ts$ in the trace-free Schouten tensor is $\tfrac32ux^2\,dx^2$. To extend the unit scale, write $\sigma=1-ts\phi$. The optical equation would make this coefficient the flat trace-free Hessian of $\phi$. Since the flat metric has $\eta_{xx}=\eta_{ux}=0$, this requires

$$
\phi_{xx}=\tfrac32ux^2,\qquad \phi_{ux}=0.
$$

Differentiating the first equation in $u$ and the second in $x$ gives incompatible values for $\phi_{uxx}$. The obstruction is already present at mixed order. Changing the metric by $ts(3u^2vx^2/2)\,dx^2$ cancels the mixed Ricci tensor in this quotient. The correction can itself carry free curvature. Subtracting its flat vacuum lift at order $ts$ removes that contribution without changing the Ricci tensor at this order.

Theorem 5.5 separates these two tasks at every order. First lift the lower stage and repair the contact cocycle (Lemma 5.1). At optical weight $m$, the obstruction $a_m$ is the residual trace-free Schouten term of degree $m-2$ modulo trace-free Hessians. The two waves give a nonzero class at $m=5$. Let $Z_{m-2}$ be the prescribed free record minus the current one. The correction to the contact class is

$$
\Delta c_{m+1}=-L_ma_m+\iota_{m+1}Z_{m-2}.
$$

A closed contact correction $c$ changes the obstruction by $o_mc$ and the free record by $\Pi_{m+1}c$. The contracted Bianchi identity gives $d_ma_m=0$, where $d_m$ takes the exterior derivative of the divergence. On this kernel $L_m$ inverts $o_m$ with zero free record. The vacuum inclusion $\iota_{m+1}$ has zero obstruction and projects to the identity on free records. Thus

$$
o_m\Delta c_{m+1}=-a_m,\qquad
\Pi_{m+1}\Delta c_{m+1}=Z_{m-2}.
$$

Apply the fixed cochain representative and recompute incidence and optical matrices. After the scalar correction the remaining freedom is $a+b\cdot x+\gamma\eta(x,x)$ in flat coordinates. The marked value and gradient fix five parameters. The shift $12\gamma$ in the Einstein coefficient allows any $\Lambda$, including zero.

\newpage

<div id="sec:convergence"></div>

## 5. Why the construction converges

Scale both records and $\Lambda$ by $\varepsilon$, starting flat at $\varepsilon=0$. Fix the charts, slices and frames $P$ of §6.2. At order $N$ each finite transverse jet uses finitely many input coefficients (Proposition 5.9). Why do the maps converge at $\varepsilon=1$ near the *whole* sky?

<div id="overview:coefficient-comparison-top"></div>

![The coefficient comparison behind convergence. Solid arrows follow two constructions from the same records. Both use the prescribed normalization $\mathcal N_P$. The dashed arrow compares their outputs by Taylor restriction (Theorem 6.3). The finite construction uses only the left branch.](figures/coefficient-comparison.png){#fig:coefficient-comparison width=94%}

The right branch of [Figure 2](#overview:coefficient-comparison-top) uses the factorial bounds of Theorem 3.1. After factorial normalization, Theorem B.4 bounds each ordered coefficient of the original nonlinear transport operator by $a b^{d-2}r$, with $a,b$ independent of derivative order $r$ and polynomial degree $d\ge2$. A scalar majorant then gives convergence for short changes of point and spin frame (Theorem 3.3). The Cartan equations yield a bounded realization on common spatial domains for $|\varepsilon|\le T_b$, with $T_b>1$.

Modulo $\varepsilon^{N+1}$ both constructions have the same free records and Einstein coefficient. These fix the ordered curvature jets, hence the metric germ in marked normal coordinates by spatial analyticity. The radial spin frame, contact charts and four sky evaluations fix the remaining choices. The recomputed optical and affine maps and their inverses agree.

Let $X_N=\mathcal N_P(\mathcal C_N)$ be the normalized output of the corrected stage $\mathcal C_N$. Suppose the normalized Cartan tuple satisfies $\|Y_C\|\le M_C$ on $|\varepsilon|=T_c$. For $1<T_*<T_c<T_b$, Theorem 6.3 gives

$$
X_N=j_\varepsilon^N Y_C(\varepsilon),\qquad
\|Y_C(1)-X_N(1)\|\leq
\frac{M_CT_*^{-N-1}}{1-T_*^{-1}}.
$$

Each finite coefficient germ thus has a representative on the common domain of $Y_C$. Cauchy's estimate there gives the tail bound, with $X_N(1)$ evaluated as a polynomial. The cocycle and inverse identities hold at every order and pass to the sum. The common restriction applies to bounded holomorphic families and fixed finite diagrams with the margins of Definition 2.1.

\newpage

<div id="sec:inverses"></div>

## 6. Recovering the original data

Start with a marked analytic Einstein metric and take the symmetrized curvature derivatives at the mark. Analyticity gives the factorial bounds needed to encode them as two classes. Applying the generator returns a metric with those same records. The Einstein and Bianchi identities and commutation of covariant derivatives recover the remaining curvature jets. In normal coordinates the Jacobi equation then determines the metric germ (Appendix A).

What if the data come as rays? An object of $\mathfrak S_\Lambda$ carries complete skies and an affine line in a rank-six quadratic bundle. Definition 2.2 tests the reconstructed soldering form and curvature. An equivalent description uses a calibrated affine-line torsor $A$ over the ray space. Its lifted sky must have trivial normal bundle. On each ray the map from projective evaluation to affine position must extend to a projective isomorphism

$$
\overline J:\mathbb P(\mathcal E_J^*)\longrightarrow\overline A.
$$

Write $\tau$ for this position in a ray frame. In an affine parameter $u$ for $g_{\mathrm{aux}}$ the Schwarzian derivative satisfies $\{\tau,u\}=2P(k,k)$. Hence $\sigma=(\partial_u\tau)^{-1/2}$ with the marked sign solves the optical equation. Conversely, a unit optical section $s$ gives the affine slice

$$
A_s=\{\lambda\in\mathcal E_J^*:\lambda(s)=1\}.
$$

The resulting Einstein coefficient must equal $\Lambda$ (Definition 5.6, Proposition 5.7 and Appendix D.8).

For generation $\mathcal G$ and extraction $\mathcal E$, Theorem 2.4 gives

$$
\mathcal E\mathcal G=1_{\mathcal A_\Lambda},\qquad
\mathcal G\mathcal E\simeq1_{\mathfrak S_\Lambda}.
$$

The first recovers the two original Čech classes. The second compares the regenerated and supplied ray objects on a common restriction, with the markings retained.

There is also a threefold presentation. The data $(U^+,0;\Lambda)$ give a half-flat background with twistor space $Z_+$. Its calibrated Einstein-bundle form fixes the scale. With the calibrated root $L^{-4}\simeq K_{Z_+}$, an unrestricted class $\beta\in H^1(Z_+,L^{-6})$ gives a linear massless field. Its symmetrized derivatives supply $U^-$. Constructing the joint metric is still nonlinear. Theorem 7.4 recovers the supplied form, calibrated root and class on every object of Definition 2.3.

Moving the mark can change both the background and $\beta$. Theorem 8.3 identifies the source arrows with isometries carrying a specified full spin lift, including its sign. For real $\Lambda$, conjugate the records and exchange the spin factors and chiralities. The fixed data give exactly the real analytic Lorentzian germs (Proposition 8.4).

\newpage

<div id="sec:operators"></div>

## 7. The operator realization

Why use operators? @Penrose2015 [§§5–6] proposed adjoining twistor derivatives so that the opposite chirality could change the gluing. With momenta acting by differentiation, both classes act on the same half-densities by analytic microdifferential operators. Mixed gluing in charts of $\mathbb P(T^*T_0)$ need not preserve the projection to $T_0$.

The positive representative $F_2$ acts by

$$
(\partial_{w^1}F_2)\partial_{w^0}-
(\partial_{w^0}F_2)\partial_{w^1}.
$$

For $F_{-6}=24/\zeta$ from [Section 2](#sec:classes), let $(p_0,p_1,p_2)$ be dual to $(w^0,w^1,\zeta)$ and set $K=w^0p_0+w^1p_1+\zeta p_2$. Appendix F.1 gives the principal symbol

$$
H_-=-\frac{4\zeta K^3}{p_0p_1}\qquad(p_0p_1\ne0).
$$

Here $1/p_i$ denotes an inverse derivative. For $\varrho=p_1/p_0$, $s=p_2/p_0$ the symbols are $p_0h_\pm$. The skew lifts have order at most one. Gluing uses the full commutator, including lower orders. No independent dual class enters.

The graded symbols of an operator object $O$ recover the contact space [@Kashiwara1996]. A marked simple module (Definition H.1) singles out a point. Its compact Legendrian characteristic $Q\simeq\mathbb P^1\times\mathbb P^1$ has contact line $\mathcal L|_Q\simeq\mathcal O(1,1)$. Proposition H.3 derives the four-dimensional family of nearby supports from $Q$. Admission requires the calibrated torsor, projective extension and module framing, with distinct optical and half-canonical roots.

Theorem H.4 compares $O$ with a quantization of its own classical data. On decoding and regeneration, the lifted comparison preserves module actions and associators on triple overlaps. For the constructor and decoder of Theorem 9.10 on the independent domain $\mathfrak O_\Lambda$, Theorem 9.11 gives

$$
\mathcal D_{\mathrm{op}}\mathcal S_{\mathrm{op}}=1_{\mathcal A_\Lambda},
\qquad
\mathcal S_{\mathrm{op}}\mathcal D_{\mathrm{op}}\simeq1_{\mathfrak O_\Lambda}.
$$

Why do the points agree? Along a ray $\gamma$ the position tractor $X$ in the rank-six bundle with form $H$ and normal connection $D$ satisfies

$$
D_k^2X=-P(k,k)X,\qquad V_\gamma=\operatorname{span}(X,D_kX).
$$

A parallel covector on $V_\gamma$ evaluated at $X$ gives an optical solution. The scale prolongs to a parallel $I$ with $H(I,X)=\sigma$, so $A_s$ is the slice $H(I,v)=1$ in $V_\gamma$, with position $X/\sigma$. On each ray of $Q_x$, evaluation selects a two-plane in the rank-four local twistor bundle (Proposition J.4). The vector $I$ yields an alternating infinity form and its volume dual even at $\Lambda=0$ (Theorem J.2).

Proposition H.5 recovers $o_m$ and $L_m$ of Theorem 5.5. Theorem 9.12 realizes Penrose's active patching in this projective Heisenberg model. One natural family of comparisons preserves the source operations, infinity forms, optical evaluation, Wronskian and point modules. Both constructions read curvature at the same mark. Identification with every unreduced Palatial presentation remains a separate question.

\newpage

<div id="sec:claims"></div>

## 8. Where to check the claims

The table links to the proofs in the [main paper, version 1.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md).

\begingroup
\renewcommand{\arraystretch}{1.25}

| Claim | Main proof locations |
|:---|:---|
| Classes and curvature records | [Theorem 3.1](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L278-L351) and Appendix A. |
| Mixed bracket and two waves | [Propositions 9.1–9.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1743-L1851). |
| Skies and the optical scale | [Proposition 4.3](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L615-L654), [Proposition 5.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L794-L862) and [Propositions 5.3–5.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L866-L1012). |
| Preserving the free records | [Theorem 5.5](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1014-L1100), [Propositions 5.7 and 5.9](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1107-L1189) and Appendices C–D. |
| Common convergence | [Theorem 3.3](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L397-L469), [Theorem B.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L2703-L2744) and [Theorem 6.3](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1293-L1323). |
| Geometric and ordinary inverses | [Theorem 2.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L229-L254), [Theorem 7.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1492-L1514), §8.5 and Appendix E. |
| Chiral limits, spin and reality | [Theorems 8.2–8.3, Prop. 8.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1610-L1716). |
| Operators and point modules | [Theorems 9.10–9.11](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L1988-L2039) and Appendices F–I. |
| Source, infinity and points | [Theorem J.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L5204-L5246), [Proposition J.4](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L5275-L5337), [Theorem 9.12](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L2043-L2057), [Theorem J.6](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L5380-L5425) and Proposition J.7. |
| Schwarzschild horizon | [Section 10](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L2062-L2252), especially [Prop. 10.5](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md?plain=1#L2221-L2252), and Appendix K. |

\endgroup

<span class="paper-leadin">**Scope.**</span> @Sharma2021 gives a twistor action for Euclidean gravity at $\Lambda=0$. @AdamoEtAl2026 construct a Kähler metric conformal to Schwarzschild. Here each marked analytic Einstein germ determines the two classes that generate it. [Paper 2](https://github.com/lioristhmus/global-twistor-sources/blob/v1.0.1/paper/manuscript.pdf) globalizes the analytic correspondence. For smooth Lorentzian Ricci-flat metrics ($\Lambda=0$), [Paper 3](https://github.com/lioristhmus/smooth-twistor-germs/blob/v1.1/paper/smooth-twistor-germs-en-v1.1.pdf) treats germs and [Paper 4](https://github.com/lioristhmus/smooth-global-twistor-sources/blob/v1.1/paper/smooth-global-twistor-sources-en-v1.1.pdf) treats globally hyperbolic spacetimes.

<span class="paper-leadin">**Formalization.**</span> In the specified projective operator model of Paper 1, the Lean 4 package [@Isthmus2026Lean] formalizes geometric generation and recovery (Theorem 2.4), coefficient comparison and convergence (Theorem 6.3), and the operator correspondence and compatibility laws (Theorems 9.10–9.12). The code and [theorem index](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/lean/blueprint/manuscript.md) follow manuscript v1.1. This overview follows v1.2. See the [proof blueprint](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/lean/BLUEPRINT-9.12.md) and [scope of the hypotheses](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/blob/8d92c8a38f2db5cd6141265752e864a0c3c93051/CORRESPONDENCE.md#scope-of-the-hypotheses).

<span class="paper-leadin">**Application.**</span> Section 10 and Appendix K lie outside the formalization. For fixed positive mass, Proposition 10.5 bounds the optical error on the specified compact family of nonradial horizon crossings. The finite local readouts use exact benchmark cuts, initialized coordinate comparisons and prescribed Sachs frames.

\newpage

<div id="sec:disclosure"></div>

## AI and tool use disclosure

The main paper describes the use of AI in the research and formalization. Under the author's direction, OpenAI Codex drafted this overview, drew the two TikZ diagrams and checked the exposition against the cited manuscript. Pandoc and pdfLaTeX produced the typeset document.

```{=latex}
% Keep identifiers intact. Preserve the full targets from citeproc.
\AddToHook{env/CSLReferences/begin}{\raggedright}
\let\OverviewURL\url
\ExplSyntaxOn
\RenewDocumentCommand{\url}{m}{
  \str_if_in:nnTF {#1}{https://doi.org/}
    {\href{#1}{\mbox{DOI\,\str_range:nnn{#1}{17}{-1}}}}
    {\str_if_in:nnTF {#1}{https://arxiv.org/abs/}
       {\href{#1}{\mbox{arXiv:\str_range:nnn{#1}{23}{-1}}}}
       {\href{#1}{\mbox{GitHub~source~(\str_range:nnn{#1}{-40}{-29})}}}}
}
\ExplSyntaxOff
```

<div id="sec:references"></div>

## References

<div id="refs"></div>
