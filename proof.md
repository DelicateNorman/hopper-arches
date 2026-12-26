# How wide can a frictionless clog be?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and supporting results for review.

## 1. A static question about a hopper

In a flowing hopper one can measure discharged mass before a clog, or the probability that a pause persists. A different question precedes these statistics: **is there any strictly stable configuration at all** spanning a wide opening? We isolate that question for equal hard disks under gravity, with smooth straight walls at a right angle.

A single row can balance gravity across arbitrarily large widths. Each disk can even be strictly stable if all the others are frozen. Such a row nevertheless admits collective displacements with no increase in gravitational potential. We therefore impose a strict minimum with respect to all disks moving together.

We give a seven-disk example, prove a curvature constraint on the lower contact chain and bound the number of disks needed above it. In particular a fixed finite set of contact directions cannot span arbitrarily large openings. The particle-count estimate still permits widths growing linearly with the number of disks. We do not know if unbounded growth of any kind is possible.

**Guide.** Sections 2–4 define the problem and the exact stability test. Sections 5–6 give opposite examples. Sections 7–10 analyze the lower envelope. Sections 11–14 count its supports. Sections 15–16 give checks and context.

\newpage

## 2. Model and question

Use disk diameter and weight one. Coordinates are for **centers**, so the radius offset of the walls has already been made. Take $N\ge1$ finite, centers $p_i=(x_i,y_i)$, and potential
$$
                  U=\sum_i y_i .
$$
The only constraints are
$$
       y_i\ge |x_i|,\qquad |p_i-p_j|\ge1\quad(i\ne j).
$$
The wedge has no horizontal supporting floor. Disk spins have no role. A strict clog is a strict local minimum of $U$ over the indicated center coordinates with positive clearance
$$
                     W=2\min_i y_i .
$$
This is the horizontal width available to centers at the lowest occupied center height.

**Prove or disprove:** for every $D>0$ there is a finite $N$ and a strict clog with $W>D$.

The level $y=D/2$ may be used to cut off the wedge below the assembly. It is **not** an added constraint. All centers then lie strictly above the cut; the original wall constraints apply locally. In physical wall coordinates the actual wall lines are shifted outward by half a diameter along the normal. A cut well below the assembly avoids any interaction with the tips. The distinction between wall spacing and center width contributes only a constant here.

We will prove that these minima automatically contain a touching chain from one side to the other. In particular the question does not count a pile simply supported on a ledge. The definition makes no assumption about the likelihood of reaching this configuration by pouring, nor about its survival under a finite impact.

\newpage

## 3. Bounds and examples

Let $N$ be the total number of disks and $m$ the number of **edges** in the lower chain identified below. Write $\operatorname{arsinh}$ for inverse hyperbolic sine.

**Results for review.**

1. There is a strict clog of seven disks with
$$
                       W=(1+\sqrt3)/\sqrt2 .
$$
   The contact certificate is square and nonsingular, with all reactions positive. This is a lower bound, not a claim about optimality at seven disks.
2. If one requires force balance and strict stability of each disk with all others fixed, arbitrarily large widths are possible with just one row. The example has $W/N\to\operatorname{arsinh}(1)$. It fails collective strict stability.
3. In every strict clog the lower chain runs from wall to wall with slopes strictly decreasing from below one to above minus one. Successive slopes differ by at least $2/N$. Hence a finite menu of $k$ nonvertical contact directions permits only $W\le k$, regardless of $N$.
4. The number $d=N-m-1$ of disks off the chain obeys
$$
  d\ge 3m/4-O(1),\qquad
  W\le N\operatorname{arsinh}(4/7)+O(1).
$$
   All implied constants are absolute.

The proof uses elementary unilaterality of the contacts, horizontal force transport, a planar envelope and a rank count on two sets of moving centers. It does not require the whole contact graph to be isostatic or the arrangement to be symmetric.

\newpage

## 4. An exact test for strict stability

Use one row of a matrix $A$ per active constraint. For touching disks the row applied to velocities $v$ is
$$
                 (p_i-p_j)\cdot (v_i-v_j).
$$
For a wall use its inward unit normal dotted into the velocity of the disk touching it. Positive row rescaling makes no difference. Set $g=\nabla U$.

**Lemma.** A configuration is a strict local minimum if and only if
$$
              Av\ge0,\quad g\cdot v\le0\quad\Longrightarrow\quad v=0.
$$
Equivalently, $A$ has full column rank and $A^T f=g$ for some $f$ strictly positive on **all** contacts.

Indeed every vector with $Av\ge0$ gives a feasible straight displacement for sufficiently small positive time. The squared distance between two points has nonnegative quadratic coefficient, the walls are linear, and inactive constraints have slack. This proves necessity even for zero work. Conversely if strictness fails, normalize displacements of a sequence of distinct feasible points tending to the configuration with no increase of potential. A subsequential limit is a unit velocity satisfying the two inequalities.

For the second test, the nonnegative cone generated by the rows is closed and polyhedral. Strict positivity of $g$ on every nonzero vector of its dual cone is equivalent to $g$ belonging to its full-dimensional interior, by separation. In this case the rows span the space, and one may subtract a sufficiently small positive multiple of their sum and still belong to the cone. Restoring this multiple gives strictly positive coefficients. Conversely positive coefficients and full rank imply the velocity test immediately.

In particular, for any subset of $r$ disks the number of contact rows involving at least one of them must be at least $2r$, by restricting to those columns.

\newpage

## 5. A seven-disk certificate

Rotate and reflect coordinates by $u=(y+x)/\sqrt2$, $v=(y-x)/\sqrt2$, so the wedge is the first quadrant. For the certificate use the potential multiplied by $\sqrt2$, with gradient $(1,1)$ per disk in these coordinates. Put $s=\sqrt3/2$, $h=1/2$. In order $0,\ldots,6$, place
$$
\begin{gathered}
 (0,s+h),\quad (0,s+h+1),\quad(s,s+1),\quad(s,s),\\
 (s+1,s),\quad(s+h,0),\quad(s+h+1,0).
\end{gathered}
$$
Direct substitution gives contacts at $u=0$ for disks 0,1 and at $v=0$ for disks 5,6. The only unit distances are
$$
       01,\ 02,\ 03,\ 12,\ 23,\ 34,\ 35,\ 45,\ 46,\ 56.
$$
Every other distance exceeds one. Take wall rows first in the stated order, then these pair rows, using the coordinate order $(u_0,v_0,\ldots,u_6,v_6)$. The determinant is $-9/16$. For $r=\sqrt3$ the wall coefficients are
$$
      (15/2-r,\ r-1/2,\ 15/2-r,\ r-1/2).
$$
The ten pair coefficients are a five-entry vector followed by its reversal:
$$
       (r/2,\ -2+5r/3,\ 8r/3,\ 2-r,\ 3-4r/3).
$$
All are positive and their row combination with the wall reactions gives the all-ones vector. The supplied exact check recomputes the contacts and solves this system in the quadratic field. The minimum of $u+v$ is $s+h$ and $W=\sqrt2(s+h)$, giving §3.

\newpage

## 6. An arbitrarily wide false positive

For $N\ge2$ prescribe slopes $s_i=1-2i/N$, $0\le i\le N$. Join the disks in order with successive unit steps
$$
         a_i=(1,s_i)/\sqrt{1+s_i^2},\qquad 1\le i<N.
$$
Write $w$ for the sum of their horizontal components. Start at $(-w/2,w/2)$. Symmetry makes the final center $(w/2,w/2)$. The polygon is concave with interior points above its end chord. All steps have horizontal component greater than $1/\sqrt2$, so no nonconsecutive pair touches or overlaps. Only the end disks touch walls. The clearance is $w$, with
$$
                   w/N\to\tfrac12\int_{-1}^1(1+t^2)^{-1/2}dt
                         =\operatorname{arsinh}(1).
$$

Give each contact, including the walls, a horizontal force component of magnitude $N/2$. For disk $i$, now numbered 1 through $N$, the two compressive forces sum to
$$
        \tfrac N2 (1,s_{i-1})-\tfrac N2(1,s_i)=(0,1).
$$
This balances weight. The two incident directions are nonparallel, with positive reactions. The local two-coordinate version of §4 therefore gives strict stability of any disk with the others fixed.

Yet the full assembly has $N+1<2N$ rows, so it is not a strict minimum. In fact any nonzero vector in the contact null space gives straight feasible displacements with constant potential because the load is a row combination. Neither compression nor the absence of a one-disk escape settles the collective problem.

\newpage

## 7. A diagram of the two tests

![Seven-disk assembly (left) and a force-balanced single chain (right). The solid walls are offset to account for disk radius. The dashed lines constrain centers.](arches.pdf){width=100%}

We next analyze any strict clog. Include every unit contact segment between centers. At each left wall contact $(x_i,y_i)$ extend a fictitious ray to the left with slope $+1$, ending at that center. At each right wall contact extend a ray to the right with slope $-1$. These represent the lines of the wall reactions, not additional constraints. We orient every nonvertical segment or ray from left to right.

Every center must have both an incoming and an outgoing nonvertical incidence, counting the rays. Otherwise moving that disk alone horizontally toward the missing side is feasible to first order, with zero work. This contradicts §4. Following incoming and outgoing edges therefore leads to both walls since the finite edges are strictly monotone in the horizontal coordinate. In particular every connected component touches both walls.

The segments cannot cross away from shared endpoints: at a crossing the closer endpoints on the two segments would have distance less than one by the triangle inequality, with strictness for a transverse crossing. Collinear overlap is also impossible by center separation. The rays stay outside the wedge except at their endpoints. Those belonging to the same wall are parallel at distinct intercepts, and the opposite families lie on opposite sides of the vertical axis.

\newpage

## 8. The lower envelope

Ignore vertical segments and take the pointwise lowest height over the other segments and rays at each horizontal coordinate. This function is continuous and piecewise linear. Indeed every segment extends through its endpoints to a complete left-to-right path by §7; we take the minimum of finitely many continuous path graphs. Every center is on some such path, hence lies on or above the envelope.

Changes of the lowest edge can occur only at vertices by noncrossing. Far to the left we have a left ray, and far to the right a right ray. The finite part in between is a chain from one wall to the other. An interior vertex cannot be a wall contact: at a left wall point every incoming finite edge would have to approach from above the wall, with slope at most $-1$, while the incoming ray of slope $+1$ is strictly lower immediately to the left. The corresponding statement holds on the right. A single vertex on both walls is excluded by $W>0$.

Label the finite part $P_0,\ldots,P_m$ in increasing horizontal coordinate. At each such vertex let $s_L,s_R$ be the incident envelope slopes, using the rays at the ends. The incoming envelope slope is the maximum over all incoming slopes, and the outgoing slope is the minimum over outgoing slopes, by comparing heights immediately to either side. No vertically lower neighbor is possible there, since every center lies on or above the graph.

The chain blocks a descending path through the wedge. In center coordinates the two endpoints are on the walls; the connected graph of contact segments between them separates the upper part from the region near the apex. A new disk center could not cross a unit segment of the chain without violating the unit clearance from its endpoints.

\newpage

## 9. Gravity imposes a slope drop

Choose a positive equilibrium as in §4, now in the $(x,y)$ coordinates with unit weights. Attach to each nonvertical edge the magnitude of the horizontal force component as its flow. At a vertex the incoming forces point to the right, the outgoing forces to the left, and horizontal balance is flow conservation. The wall rays are included in this convention. The sum of incoming wall flows equals the sum of outgoing ones. Their sum together equals the total weight $N$, since each wall reaction has equal vertical and horizontal magnitudes.

Consequently the incoming flow at each vertex is at most $N/2$. For example, order vertices from left to right with ties broken arbitrarily. The incoming edges of the current vertex cross the cut just before it. The total flow across that cut, including rays passing the cut, is $N/2$ by conservation. Vertical contacts carry no horizontal force.

At an envelope vertex let $T$ be this common incoming and outgoing flow, and let $\bar s_L,\bar s_R$ be the corresponding flow-weighted mean slopes. By §8 every vertical contact force there points downwards, so
$$
      1\le T(\bar s_L-\bar s_R)\le T(s_L-s_R).
$$
We conclude
$$
                  s_L-s_R\ge 2/N .
$$
Thus the lower chain has strictly decreasing slopes between the two ray values $1,-1$. In particular every finite chain edge has horizontal projection strictly greater than $1/\sqrt2$; no two nonconsecutive chain vertices touch.

The end heights sum to the horizontal span since the ends are on opposite walls. Both are at least $W/2$. Hence $W$ cannot exceed the chain span, which in turn is at most the number of distinct directions allowed. For a triangular lattice with any fixed orientation there are at most three nonvertical unoriented directions, so $W\le3$ independent of the number of layers.

\newpage

## 10. From angles to width

Write $a_i=P_{i+1}-P_i=(\cos\theta_i,\sin\theta_i)$ for $0\le i<m$. Put $s_i=\tan\theta_i$ in this section. We have
$$
     \pi/4>\theta_0>\cdots>\theta_{m-1}>-\pi/4.
$$
By §9 the intervals $[s_i-1/N,s_i+1/N]$ have disjoint interiors and lie within $[-1,1]$. For $f(s)=(1+s^2)^{-1/2}$, midpoint integration and bounded second derivative give
$$
 \begin{aligned}
 W&\le\sum_{i=0}^{m-1} f(s_i)
   =\tfrac N2 \int_{\cup_i[s_i-1/N,s_i+1/N]} f(s)\,ds+O(m/N^2)\\
  &\le N\operatorname{arsinh}(m/N)+O(1/N).
 \end{aligned}
$$
The centered interval of length $2m/N$ maximizes the integral because $f$ is even and decreases away from zero.

**Why count supports?** For $m$ close to $N$ this upper bound would match the limiting coefficient in §6. But the single chain cannot meet the rank condition. Let $d=N-m-1$ be the number of remaining disks. The rest of the argument bounds $d$ below in terms of $m$.

The possible contribution of each extra disk is limited by the geometry of the *actual* envelope. We will use only contacts and nonoverlap. A position corresponding to an ideal equilateral triangle need not be occupied; the count below distinguishes possible and occupied positions.

\newpage

## 11. Disks touching two chain vertices

A disk outside the chain can touch at most two chain vertices, which must be consecutive. Indeed vertices three or more steps apart are horizontally separated by more than $3/\sqrt2>2$. For vertices two steps apart, the two candidate centers touching both are the intervening vertex and its reflection through the midpoint of their chord. The latter is strictly below the chord and horizontally between its ends. It is below the envelope by strict concavity, hence impossible.

Denote by $R_\phi$ rotation through angle $\phi$ and set
$$
              C_i=P_i+R_{\pi/3}a_i .
$$
These are the upper equilateral apices. For a consecutive pair only this upper choice is possible. The lower choice is displaced from the edge midpoint by a vector whose downward component strictly exceeds the absolute horizontal component, since $|\theta_i|<\pi/4$. The whole envelope including rays is 1-Lipschitz, ruling out that choice.

The upper displacement likewise has upward component greater than the absolute horizontal component, so every $C_i$ is strictly inside the wedge. The upper positions increase in horizontal coordinate. In fact
$$
 C_{i+1}-C_i=R_{-\pi/3}a_i+R_{\pi/3}a_{i+1}.
$$
Its angle is $(\theta_i+\theta_{i+1})/2$ and its length is
$$
             2\cos\big(\pi/3-(\theta_i-\theta_{i+1})/2\big)>1.
$$
Thus consecutive upper positions cannot touch, and nonconsecutive ones are horizontally separated by more than $\sqrt2$. Write $a$ for the number of **occupied** positions $C_i$. They have no wall contacts or mutual contacts and each touches exactly two chain vertices.

\newpage

## 12. Contacts with the upper positions

Call a disk outside the chain and not at a $C_i$ a remaining disk. It has at most one chain contact. It can also have at most two contacts with occupied upper positions. Indeed three such contacts would have to be with three consecutive upper positions, since each horizontal increment exceeds $1/\sqrt2$. But the angle at the middle of three consecutive $C_i$ is
$$
           \pi-(\theta_{i-1}-\theta_{i+1})/2>3\pi/4 .
$$
Three points on the unit circle centered at the remaining disk with chords from the middle point longer than one cannot form such an angle. The arc between the outside two through the middle point would have length less than $\pi/2$ by the inscribed angle theorem, yet each of its two parts would exceed $\pi/3$.

To bound the number of remaining disks with **three** contacts to the combined chain and occupied upper positions, mark as exceptional the two endpoints of the chain and every $P_j$ with
$$
     |h-j|\le3\ \text{for some }1\le h<m
                 \text{ with }\theta_{h-1}-\theta_h\ge\pi/12 .
$$
There are at most five such large turns because their sum is strictly below $\pi/2$. Thus at most 37 vertices are exceptional. We claim a remaining disk touching a nonexceptional $P_j$ cannot touch two upper positions.

First, it cannot touch $C_i$ with $i\ge j+2$. For $i\ge j+4$ the horizontal separation of $C_i$ and $P_j$ is greater than $4/\sqrt2-1/2>2$, since the most negative possible horizontal component of $R_{\pi/3}a_i$ exceeds $-1/2$. For $i=j+2$ or $j+3$, project $C_i-P_j$ onto $a_i$. The last two full steps contribute more than $2\cos(\pi/6)$, earlier steps have positive projection, and the rotated step contributes $1/2$. Again the separation exceeds two.

\newpage

## 13. Finishing the local count

The case $i=j+1$ is more restrictive than a distance test alone would suggest. Both $P_j$ and $C_{j+1}$ are a unit from $P_{j+1}$. Therefore the only other candidate center touching them is
$$
            P_j+C_{j+1}-P_{j+1}=P_j+R_{\pi/3}a_{j+1}.
$$
The angle between $R_{\pi/3}a_{j+1}$ and $a_j$ is strictly between zero and $\pi/3$ by the small positive turn, so this candidate would overlap $P_{j+1}$. A remaining disk is distinct from $P_{j+1}$ and cannot occupy either position.

Reflecting horizontally (reversing the chain order) gives the exclusions on the other side: $i\le j-2$ is impossible. Precisely, under $x\mapsto-x$ and reversal the new edge angle list is $-\theta_{m-1},\ldots,-\theta_0$, and upper positions remain upper positions. The exceptional-vertex criterion is invariant under this operation.

This leaves only $C_{j-1}, C_j$. If both are occupied then $P_j$ already touches these two and $P_{j-1},P_{j+1}$. Another disk touching $P_j$ must lie on the upper side between the directions of the two chain neighbors: an incident segment entering the open lower sector would be below the envelope immediately. This uses the envelope property also for a vertical contact, whose lower endpoint could not be below the graph. The upper sector has angle
$$
                \pi+(\theta_{j-1}-\theta_j)<\pi+\pi/12 .
$$
Five touching neighbors in this sector require at least $4\pi/3$ by the $60$-degree separation of their directions. Thus a fifth is impossible.

We conclude that a remaining disk with three contacts to the specified set must touch an exceptional chain vertex. At most $6\cdot37=222$ disks can do so, by the planar kissing bound. The constants here are deliberately conservative.

\newpage

## 14. Two rank tests

First let just the $m+1$ chain disks move. There are $m$ chain edges and two wall contacts. The $a$ occupied upper positions each supply two rows, and each of the $d-a$ remaining disks at most one. Thus §4 requires
$$
                   2(m+1)\le m+2+d+a,\qquad m\le d+a .
$$
In particular $d\ge m/2$ for every size.

Next let the chain and the $a$ disks at upper positions all move. By §11 the only added internal contacts are the $2a$ joining the upper positions to the chain. No additional wall contact is available. By §§12–13 the $d-a$ other disks supply at most $2(d-a)+222$ rows. Hence
$$
          2(m+1+a)\le m+2+2a+2(d-a)+222,
          \qquad m\le2(d-a)+222 .
$$
Together these bounds give $d\ge3m/4-222/4$. As $N=m+1+d$, this implies $m/N\le4/7+O(1/N)$. The width estimate of §10 and the Lipschitz bound for inverse hyperbolic sine now give
$$
                      W\le N\operatorname{arsinh}(4/7)+O(1).
$$
This proves the claims in §3. $\square$

**What the bounds do not control.** A perfectly rigid triangulated patch of one fixed lattice cannot by itself supply the range of directions required on a long lower boundary. But many patches of different orientations, or a disordered network without that structure, are not ruled out. The two rank tests restrict how few disks a successful construction could use. They do not give an absolute bound on its scale.

\newpage

## 15. Checks and possible certificates

**Exact certificate.** The script `certificate.py` reconstructs all walls and all pair distances from the seven centers in §5 using arithmetic in $\mathbb Q(\sqrt3)$. It verifies the determinant and solves $A^T f=g$, then multiplies back. The smallest coefficient is $2-\sqrt3$. The smallest slack in squared distance among nontouching pairs is one. For each individual row deletion the remaining equalities admit a null vector doing nonzero work; one sign of that vector gives descent for the relaxed system. Overlap, a missing disk and two modified force lists are also rejected.

**Independent velocity tests.** The script `compare.py` uses physical horizontal and vertical coordinates, reconstructing the geometry by angles and distances. It solves linear programs for the largest of each signed coordinate with nonpositive work, contact inequalities and unit box constraints. Nonzero feasible motion would allow some signed coordinate to reach one by rescaling. It applies the same test to each one-disk restriction.

| Example | Width | Rank | Individual | Collective |
|:--|--:|--:|:--|:--|
| Seven, §5 | 1.931852 | 14 | strict | strict |
| Two, §6 | 1.000000 | 3 | strict | fails |
| Nine, §6 | 7.212153 | 10 | strict | fails |
| Twenty-five, §6 | 21.322518 | 26 | strict | fails |

The numerical tests are diagnostic. The minimum force for §5 in these coordinates is $(2-\sqrt3)/\sqrt2$ because of the different load normalization.

A general constructive answer could supply a parametric list of positions, strict separation of noncontacts, a nonzero maximal minor and positive equilibrating reactions for every member, with widths diverging. Alternatively a universal width bound would settle the question negatively. A sequence of successful velocity tests through any fixed size cannot decide the question.

\newpage

## 16. Physical context

1. A. Garcimartín, I. Zuriguel, L. A. Pugnaloni and A. Janda, [The shape of jamming arches in two-dimensional deposits of granular materials](https://arxiv.org/abs/1005.5246v2) (2010), especially Fig. 7 on the angles between neighboring contacts and the role of friction.
2. X. Hong et al., [Clogging of soft particles in 2D hoppers](https://arxiv.org/abs/1512.02500v3) (2017). Experiments with nearly frictionless materials and simulations showing the importance of softness. See the introduction for the distinction between a critical opening and very infrequent clogging.
3. C. C. Thomas and D. J. Durian, [Geometry dependence of the clogging transition in tilted hoppers](https://arxiv.org/abs/1206.7052v2) (2013). Statistical aperture estimates using discharge data in a different geometry.
4. D. Hathcock et al., [Stochastic dynamics of granular hopper flows: a configurational mode controls the stability of clogs](https://arxiv.org/abs/2312.01194v3) (2025 version). A dynamical model addressing pauses and persistent clogs.
5. A. Sinha et al., [Facilitating a 3D granular flow with an obstruction](https://arxiv.org/abs/2411.11264v1) (2024). Related geometric motivation involving support near an obstacle.

The question here is newly posed for the precise idealization in §2. These papers motivate it; we do not attribute this formulation to them. Hard disks can have arbitrarily large contact reactions in the model. Rough surfaces, elastic deformation, moving walls, adhesion or an extra boundary supporting the grains all change the admissible motions or the force test.

A static existence theorem would not imply a positive probability of formation under a specific flow rule. Conversely, an experimental absence of clogs in a finite observation window would not give an upper bound valid for every strictly stable packing.
