# Packing conditions for five-part Borsuk partitions in four dimensions

Siyuan Li

Read the [paper](main.pdf) or the [LaTeX source](main.tex).

## Result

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

## How the proof works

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

Rebuild from this directory with Tectonic by running
`tectonic main.tex`. The [checksums](SHA256SUMS) identify the
distributed files. A fresh compilation may change PDF metadata.

Siyuan Li organised the research and set the goals and acceptance
criteria. OpenAI Codex with GPT models developed the proofs, wrote
the paper and conducted the internal reviews. There has been no
independent human verification. We make no priority claim.
