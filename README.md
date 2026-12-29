# Packing conditions for five-part Borsuk partitions in four dimensions

Siyuan Li

For a bounded set $X$ in Euclidean four-space of positive diameter
$D$, a point is **compatible** if it is within distance $D$ of
every point of $X$. The two papers give sufficient conditions
for a partition into at most five nonempty parts, each of diameter
strictly below $D$. Neither requires a circumradius bound.
The general four-dimensional Borsuk problem remains open.

## A long side in a compatible triangle

Read the [paper](longside.pdf) or the [LaTeX source](longside.tex).

**Three compatible points** suffice if all their mutual distances
are at least $D$ and the longest side is at least $1.005D$.
If two sides exceed $D$, the first paper already applies. The
case addressed here has two sides of length $D$ meeting at a
point of the closure of $X$.

Theorem 2 gives a more general test using weighted squared-distance
deficits for a compatible equilateral triangle. The proof compares
walks of four diameter edges at twenty rotations of five sectors.
An exact [Python verifier](verify.py) rules out the resulting
inequalities. Section 8 replaces this step by an argument for
the weaker threshold $1.011D$.

Section 9 gives a convex body where the maximum possible longest
side is exactly $1.005D$. Neither packing test in the first paper
works for this body, even if the points are chosen afresh. The
same holds for the [small enclosing ball](https://github.com/SatoriYoukai/borsuk-diameter-triangles/blob/93c83ec74c4e79b13e25849e6b2b38184a305ef8/extension.pdf)
and [exterior three-point](https://github.com/SatoriYoukai/borsuk-diameter-triangles/blob/93c83ec74c4e79b13e25849e6b2b38184a305ef8/sphere.pdf)
tests. These comparisons concern the exact hypotheses. The body
itself admits a partition into at most three such parts.

## Packing conditions for five-part Borsuk partitions in four dimensions

Read the [paper](main.pdf) or the [LaTeX source](main.tex).

### Result

Let $X$ be a bounded set in Euclidean four-space with positive
diameter $D$. Look for points that are each within distance $D$
of every point of $X$. Either of the following suffices.

* **Four points** at pairwise distances at least $D$.
* **Three points outside the closure of $X$** at pairwise distances
  at least $D$.

Then $X$ splits into at most five nonempty parts, each of diameter
strictly less than $D$. There is no circumradius assumption. In
particular, three points suffice if two of the three distances
exceed $D$ and the third is at least $D$.

The conditions are independent. Neither is assured for every set.
The general four-dimensional Borsuk problem remains open.

### How the proof works

Each point can be added to $X$ individually without increasing the
diameter. Adding them all at once may increase it. In the three-point
case we find an equilateral triangle outside the closure and use five
sectors in its normal plane. This leaves only four-point configurations
with five or six distances equal to $D$. They lead to a partition using
either a regular tetrahedron or three sectors and two half-spaces.

The paper gives a compactness argument for a uniform diameter factor
below one and small errors in the distance bounds. In the three-point
case it fixes a positive lower bound on the distance from $X$.
It does not give explicit constants. The final section gives an
example where only the four-point test works among the two tests
above and even a different choice of four points cannot meet the
[earlier four-anchor condition](https://github.com/SatoriYoukai/borsuk-large-radius/blob/5311a1549e2a4e29e4a75c3b6560793e44a05c5c/anchors.pdf)
at squared circumradius $0.360D^2$.

The proof is self-contained and requires no numerical certificate.

## Verification

To check Section 7 of the long-side paper, run the following
from this directory with Python 3.10 or later. The script uses
only the standard library, reads no data files and requires no
network access. Run it with assertions enabled.

```text
python -B verify.py
PASS: 13305 excluded leaves
```

The verifier checks eight trigonometric lower bounds by exact
rational arithmetic, then propagates integer lower bounds for
real variables. The count is the number of contradictory leaves
in this search. A surviving branch would stop the run with an
error. The geometric reduction is in Sections 2–6.

Both versions of the long-side argument use Theorem 1 of the
first paper and Corollary 2 of the [large-radius paper](https://github.com/SatoriYoukai/borsuk-large-radius/blob/58859031c5bd683d1c4ac300d26ec8a304c83475/corridor.pdf).
That corollary has [separate computational dependencies](https://github.com/SatoriYoukai/borsuk-large-radius/tree/58859031c5bd683d1c4ac300d26ec8a304c83475)
outside the scope of this verifier.

Rebuild the PDFs with `tectonic main.tex` and
`tectonic longside.tex`. The [checksums](SHA256SUMS) identify
the distributed files. A fresh compilation may change PDF metadata.
The first paper and its source retain their [original bytes](https://github.com/SatoriYoukai/borsuk-packing-conditions/tree/c3df60f26f38a7d228d0d2224f58162d7bd224ee).

Siyuan Li organised the research and set the goals and acceptance
criteria. OpenAI Codex with GPT models developed the proofs, wrote
the papers and verifier, and conducted the internal reviews.
Section 3 of the long-side paper adapts an earlier joint estimate
for the two endpoints of a unit edge. Google Antigravity with
Gemini 4 Neon contributed to that estimate and proposed the
construction behind the example in Section 9. There has been no independent
human verification. We make no priority claim.
