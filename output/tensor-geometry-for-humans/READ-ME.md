# Tensor Geometry for Humans

[Open the book](tensor-geometry-for-humans.pdf) · [Try the lab](lab.html) · [Edit the source](tensor-geometry-for-humans.tex)

*A Guide to Recent AI Math Breakthroughs*

The [preface](tensor-geometry-for-humans.pdf#page=3) introduces the late-2026 wave of tensor-geometry proofs—spanning matrix multiplication, arithmetic circuits, sunflowers, Fourier transforms, and prime numbers—and lays out the unifying optimization view inspired by [Muhammad Maaz's essay](https://www.mmaaz.ca/writings/tensorgeometry.html) (comparing fast programs against dual price certificates, then geometrizing those certificates via $\mathrm{CAT}(0)$ and Euclidean spaces). Assuming only a first course in linear algebra and light programming familiarity, you can start directly with [Strassen’s seven products](tensor-geometry-for-humans.pdf#page=11), follow [one block down to its scalar products](tensor-geometry-for-humans.pdf#page=13) and [one coefficient through three cuts of the tensor](tensor-geometry-for-humans.pdf#page=17), and then see [what a stronger certificate must do](tensor-geometry-for-humans.pdf#page=31). Marked side quests and optional background boxes are self-contained.

## Digital companions

The print exercises are self-contained. The six optional activities below run offline. Keep the HTML file beside the PDF to use its page links. These links refer to the standalone edition.

| In the book | Activity |
| --- | --- |
| [§1.1 · Strassen’s seven multiplications](tensor-geometry-for-humans.pdf#page=11) | [Multiply](lab.html#multiply) shows how a product contributes to several outputs. |
| [§1.2 · Bilinear maps as tensors](tensor-geometry-for-humans.pdf#page=16) and [§2.1 · Spectral points](tensor-geometry-for-humans.pdf#page=33) | [Layers](lab.html#layers) keeps the selected coefficient highlighted as you switch among the three slices in Figure 1.4. Use the grouping menu to change which axis stays fixed. |
| [§1.4 · Side quest on ghost triangles](tensor-geometry-for-humans.pdf#page=29) | [Extract](lab.html#triangles) shows why three pairs of letters can produce a fourth word. |
| [§3.6 · Crossed wires](tensor-geometry-for-humans.pdf#page=61) and [§4.1 · The tripod](tensor-geometry-for-humans.pdf#page=65) | [Measure](lab.html#rulers) compares two norms and varies the length of a tripod arm. |
| [§5.3 · Memory verification](tensor-geometry-for-humans.pdf#page=95) | [Verify](lab.html#historytrace) sorts a memory trace in two orders. |
| [§6.1 · Rank stability under two errors](tensor-geometry-for-humans.pdf#page=102) | [Perturb](lab.html#errors) changes two entries of a matrix separately and together. |

The later chapters cover [adelic comparison across all primes](tensor-geometry-for-humans.pdf#page=113) (opening with a Kolmogorov-complexity warm-up on infinitely many primes), [the extended Riemann hypothesis](tensor-geometry-for-humans.pdf#page=126), [the *abc* conjecture, Vojta, and Beal](tensor-geometry-for-humans.pdf#page=141) and [periods, transcendence, and elliptic curves](tensor-geometry-for-humans.pdf#page=156) (including the December 19 BSD and Tate conjecture wave). Chapter 11 contains [20 problems](tensor-geometry-for-humans.pdf#page=175), [solutions](tensor-geometry-for-humans.pdf#page=178) and a [guide to the sources](tensor-geometry-for-humans.pdf#page=182). Problem 18 compares the information in two views of a solid, Problem 19 gives an elementary pivot-positions proof of the tensor-rank box theorem, and Problem 20 derives two number-theory corollaries (pairwise gcds and square factors of $n!+1$).

[Appendix A](tensor-geometry-for-humans.pdf#page=186) gives a reading-group meeting plan and paper dependency map. [Appendix B](tensor-geometry-for-humans.pdf#page=191) holds six technical proofs and derivations (degeneration, spanning trees and Gibbs free energy, mod-$k$-flat induction, simultaneous impossibility, Dwork's slope, and Witt carries/Fontaine/Eisenstein). [Appendix C](tensor-geometry-for-humans.pdf#page=200) explores placed tensors across mathematics (3D projections and the box theorem, Witt rings and slice rank, Bose/Fermi prime-power weights, and a five-field comparison table). [Appendix D](tensor-geometry-for-humans.pdf#page=211) covers statistical estimation, curvature and heat flow. The [notation guide](tensor-geometry-for-humans.pdf#page=220) links symbols to their definitions.

## Check the examples

Run these commands here with Python 3.9 or later. These scripts use only the standard library. The separate array examples printed in the book use NumPy.

```sh
python3 -B chapter_one.py
python3 -B worked.py
python3 -B trace.py
python3 -B examples.py
python3 -B board_checks.py
```

| Script | Checks |
| --- | --- |
| `chapter_one.py` | The signed decompositions of M₂ and M₄, recursive multiplication and operation counts through size 16, the three-word example and all 225 pairs of hyperplanes over the two-element field in Problem 13 |
| `worked.py` | The coefficients of M₂, the polynomial product, the spectral points in §2.1, Behrend’s sphere, the missing voxel (App. C.1) and the entropies in Problem 18, 512 tripods, the sorting network, soft rank counts, the masked digit, Witt addition and the constants in Appendix D |
| `trace.py` | The AND gate, signed counts and memory trace in Chapter 5 |
| `examples.py` | Rank halving, sums of squares, rounding in Theorem 6.3 and the finite examples for Problems 14–15 |
| `board_checks.py` | The symmetrized tensor in §6.3 and the related grid calculation |

These checks cover finite examples. The proofs of limiting statements are in the book and the cited papers.

## Rebuild the book

With TeX Live installed, run three passes to settle the contents and links. The figures are drawn in TikZ inside the source file.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error tensor-geometry-for-humans.tex || break
done
```
