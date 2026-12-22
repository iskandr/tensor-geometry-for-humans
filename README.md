# Tensor Geometry for Humans

*A Guide to Recent AI Math Breakthroughs*

[Read the book](output/pdf/tensor-geometry-for-humans.pdf) · [Collected print edition](output/pdf/tensor-geometry-for-humans-collected.pdf) · [Reading-group & lab guide](output/tensor-geometry-for-humans/READ-ME.md) · [Open the offline lab](output/tensor-geometry-for-humans/lab.html) · [Download course ZIP](output/tensor-geometry-for-humans-course.zip) · [Style guide](STYLE.md)

---

In late 2026, a wave of AI-generated preprints from [OpenAI (`openai/math`)](https://github.com/openai/math) (building alongside [Anthropic's October 2026 crossing decomposition](https://hexagonmath.org/pdf/2610.00577v1) and several human follow-ups) used one geometric idea—[assigning prices to multi-index tensors from Euclidean distances between their sites](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)—to attack famous problems across both computational complexity and number theory: the [matrix multiplication exponent ($\omega = 9/4$)](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), [$\mathrm{VP} \neq \mathrm{VNP}$](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) and [the permanent](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf), the [Erdős–Rado sunflower conjecture](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf), [finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf), [sums of squares modulo 8](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), the [extended Riemann hypothesis](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), the [*abc*](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) and [Vojta conjectures](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), [Beal's conjecture](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), [periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) and [odd zeta values](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf), [Schanuel's conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf), the [Birch and Swinnerton-Dyer rank conjecture](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), and [the Tate conjecture](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf).

**Tensor Geometry for Humans** is a self-contained reading-group guide to how that formalism works and why one geometric price function connects five areas of math and computer science—multilinear algebra, communication complexity and quantum entanglement, convex geometry, circuit complexity and proof checking, and arithmetic geometry. It assumes only a first course in linear algebra (plus basic calculus/programming) and introduces complexity theory, probabilistic modeling, $p$-adic numbers, zeta functions, and algebraic geometry as they arise, with *Chapter roadmap* cards (distinguishing constructive algorithms from non-constructive proof machinery), *Before the proof* orientation cards, *Optional background* boxes, vector TikZ diagrams, 20 worked problems with solutions, and a two-page notation guide.

> **Start here:** Read the [Preface](output/pdf/tensor-geometry-for-humans.pdf#page=3) for the five-step progression from matrices to placed and multi-prime tensors, see [how a matrix product becomes a tensor](output/pdf/tensor-geometry-for-humans.pdf#page=16) in §1.2, and check [how two matrix ranks give different spectral points](output/pdf/tensor-geometry-for-humans.pdf#page=35) in §2.1. *(This repository is an extensively rewritten and expanded fork of [`rain-1/8-7-4`](https://github.com/rain-1/8-7-4), originally titled *Eight, Seven, Four*; see [Relationship to `rain-1/8-7-4` & Licensing](#relationship-to-rain-18-7-4--licensing) below for a full summary of what changed and what was retained.)*

---

## Book overview & chapter roadmap

The standalone edition ([output/pdf/tensor-geometry-for-humans.pdf](output/pdf/tensor-geometry-for-humans.pdf)) is organized into four parts, eleven chapters, and four appendices. Chapters 1–3, §§4.1–4.2, and Chapters 6–7 work out the core mechanisms in full (including a dedicated, self-contained Pythagorean proof of [$\mathrm{VP} \neq \mathrm{VNP}$](output/pdf/tensor-geometry-for-humans.pdf#page=72) from Euclidean prices; §4.1's tripod route is independent of Chapter 5); Chapter 5 derives the final diagonalization contradiction while flagging the compression, routing, and compatibility estimates it imports; §§4.3–4.4 and Chapters 8–10 are guided roadmaps that prove the classical arguments by hand and flag which parts of the long 2026 proofs are quoted as black boxes; optional technical proofs live in [Appendix B](output/pdf/tensor-geometry-for-humans.pdf#page=190); and cross-field connections linking placed tensors across mathematics live in [Appendix C](output/pdf/tensor-geometry-for-humans.pdf#page=199) to keep the main narrative linear.

### Part I · Tensors, spectra, and Euclidean prices

| Chapter | Link | What it covers |
| --- | --- | --- |
| **1 · Matrix multiplication as a tensor** | [p. 1](output/pdf/tensor-geometry-for-humans.pdf#page=11) | Opens with the rank bottleneck for $A = BC$, an explicit $2\times 2\times 2$ 3D array for complex multiplication, the flattened $4\times 4\times 4$ array $M_2$ (with all four $4\times 4$ pages displayed in §1.2), and the $\bigl(\begin{smallmatrix}1&1\\1&7\end{smallmatrix}\bigr)$ mod $2, 3, 5$ matrix preview; then unpacks Strassen's 7 products, outer/Kronecker products, direct sums, tensor contraction, single-copy obstructions, and $\widetilde{Q}(M_2) = 4$ (with border subrank and degeneration in Appendix B.1). |
| **2 · The asymptotic spectrum of tensors** | [p. 24](output/pdf/tensor-geometry-for-humans.pdf#page=34) | Unpacks what "asymptotic spectrum" means in plain English, builds Strassen's spectral points from flattening ranks, explains linear programming duality and the Positivstellensatz alongside Strassen duality (with primary references and Wigderson–Zuiddam), proves the max/min formulas for asymptotic rank and subrank (spanning-tree lemma in Appendix B.2), and shows why eigenvalues and Tao–Sawin slice rank still stall at $M_2$ (with full Witt-ring and cap-set proofs in Appendix C.2). |
| **3 · Euclidean geometry in the asymptotic spectrum** | [p. 34](output/pdf/tensor-geometry-for-humans.pdf#page=44) | Turns wire scores into continuous distances, connects SVD entropy to Gibbs's variational identity, Helmholtz free energy, softmax, and variational inference (ELBO), traces the bridge from Strassen and Christandl–Vrana–Zuiddam through Sakabe–Doğan–Walter and Alman–Li–Pratt (2026), devotes a dedicated illustrated section ([§3.4](output/pdf/tensor-geometry-for-humans.pdf#page=54)) to *placed tensors*, develops convex-hull mean width, rotating calipers, and 2D CAD polygon offsetting (§3.5), and uses crossed wires (§3.6) to rule out non-Euclidean norms before handing the flat-triangle tie to §4.1's tripod (with Loomis–Whitney and the Bollobás–Thomason box theorem in Appendix C.1). |

### Part II · Complexity bounds and existence of Euclidean prices

| Chapter | Link | What it covers |
| --- | --- | --- |
| **4 · Matrix multiplication, circuits, sunflowers, and FFTs** | [p. 55](output/pdf/tensor-geometry-for-humans.pdf#page=65) | Steps off the flat plane onto a three-armed tripod (with Thrussell's parallel-resistance discount $w_* = L - R_{\mathrm{eff}}$) for $\omega = 9/4$; devotes a full, slow-paced sub-chapter ([§4.2](output/pdf/tensor-geometry-for-humans.pdf#page=72)) to a complete self-contained proof of $\mathrm{VP} \neq \mathrm{VNP}$ via graph state sums (connecting directly to exact inference in factor graphs), balanced cuts, the backward sweep, orthogonal half-edges, and 2-hub Pythagorean rewiring (following Daniel Lowengrub's exposition); then sketches the permanent, separated clusters (Erdős–Rado sunflowers), and a thin rectangle ($\Omega(N\sqrt{\log N})$ Fourier transforms, unconditional, and tape multiplication, conditional on variable-count Weak ETH). |
| **5 · Existence of Euclidean spectral prices** | [p. 79](output/pdf/tensor-geometry-for-humans.pdf#page=89) | Sketches the existence proof for Euclidean prices in arbitrary dimension via diagonalization, and works out parsimonious tensor traces, offline memory verification with Batcher's sorting networks (highlighting practical GPU and zkVM connections), distributed spatial tick grids, and the self-referential controller. |

### Part III · Integer tensors and multi-prime bounds

| Chapter | Link | What it covers |
| --- | --- | --- |
| **6 · Integer tensors, two errors, and sums of squares** | [p. 90](output/pdf/tensor-geometry-for-humans.pdf#page=100) | Moves to integer entries under simultaneous real and 2-adic errors, proves exact matrix rank halving, states modular comparison for tensors (with the $k$-flat dimension induction in Appendix B.3), and proves the sudden jump from linearly many squares mod 4 ($r_4(n) = n$ for powers of two, $r_4(3) = 4$) to $n^{\sqrt{2}+o(1)}$ squares mod 8. |
| **7 · Adelic comparison across all primes** | [p. 102](output/pdf/tensor-geometry-for-humans.pdf#page=112) | Opens with Tony Feng's two-act framing and Schöning & Pruim's five-line Kolmogorov-complexity proof of infinitely many primes (and the Bloom–Gowers discussion), builds Smith normal form soft rank, lifts the product formula to adelic tensor comparison over number fields (simultaneous impossibility in Appendix B.4), and develops recording costs straight into the three-branch arithmetic roadmap (with Bose/Fermi prime-power weights and logarithmic circles in Appendix C.3). |

### Part IV · Applications to number theory

| Chapter | Link | What it covers |
| --- | --- | --- |
| **8 · The extended Riemann hypothesis** | [p. 115](output/pdf/tensor-geometry-for-humans.pdf#page=125) | Reviews Euler's product, von Mangoldt's explicit formula, ideal factorization, and Weil's finite-field bound alongside Vandermonde determinants (with the Stepanov–Bombieri and Artin–Hasse proofs in Appendix B.5), then traces how Dwork's prime weights and an off-line zero's prime surplus contradict the geometric recording cost of masked base-$q$ digits. |
| **9 · The *abc* conjecture, Vojta, and Beal** | [p. 130](output/pdf/tensor-geometry-for-humans.pdf#page=140) | Proves Mason–Stothers for polynomials, shows what a working hidden-slot test buys for $abc$ before building its finite-field detector with length-two Witt carries, connects $2g - 2 + \deg D$ to Vojta and Bombieri–Lang, and introduces dual-number prime derivatives for Beal's conjecture, Fermat's Last Theorem, and gaps between powerful numbers (with Teichmüller carries, Fontaine's ring, and Eisenstein factoring in Appendix B.6). |
| **10 · Periods, transcendence, and elliptic curves** | [p. 145](output/pdf/tensor-geometry-for-humans.pdf#page=155) | Links monodromy loops and $2$-adic Galois symmetries via period orbits (proving Baker's theorem, elliptic period independence, and odd zeta independence $\pi, \zeta(3), \zeta(5), \dots$ via shuffles in §§10.1–10.3), introduces field derivations and curve residues for Schanuel's inequality ($e, \pi, \ln\pi, e^\pi, \pi^e$ in §10.4), and closes with the December 19 wave on BSD, Tate–Shafarevich, elliptic-curve RH, and the Tate conjecture (§10.5). |

### Problems, appendices, and reference

| Section | Link | What it covers |
| --- | --- | --- |
| **11 · Problems, solutions, and further reading** | [p. 164](output/pdf/tensor-geometry-for-humans.pdf#page=174) | Summary, 20 graded problems with full solutions (including $Q(M_2) = 2$, $\mathbb{F}_{2^r}$ evaluation bounds, pivot-positions box theorem, and sunflower/gcd/$n!+1$ corollaries), cryptography connections, and Lean formalization status. |
| **Appendix A · A reading-group guide and paper map** | [p. 175](output/pdf/tensor-geometry-for-humans.pdf#page=185) | Six core one-hour meeting plans (plus an optional seventh on BSD and Tate) with opening questions and wrap-up checks, plus a dependency table separating proved steps, quoted theorems, and independent routes. |
| **Appendix B · Technical proofs and derivations** | [p. 180](output/pdf/tensor-geometry-for-humans.pdf#page=190) | Six under-the-hood proofs moved out of Chapters 1–9: border subrank and small-field degeneration, the spanning-tree shared-bit lemma and Gibbs variational proof, the modular $k$-flat induction, simultaneous impossibility across places, Stepanov–Bombieri and Dwork's slope, and Witt carries, Fontaine's prime derivative, and Eisenstein factoring. |
| **Appendix C · Placed tensors across mathematics** | [p. 189](output/pdf/tensor-geometry-for-humans.pdf#page=199) | Cross-field connections showing how placed tensors relate to other lines of research: 3D voxel shadows, Loomis–Whitney, and the Bollobás–Thomason box theorem; eigenvalues, big Witt rings, and Tao–Sawin slice rank; Bose/Fermi prime-power weights and logarithmic circles; and a five-field comparison table (tensor networks, quantum entanglement, communication complexity, optimization/GCT, and Arakelov height geometry). |
| **Appendix D · Statistical estimation, curvature, and heat flow** | [p. 200](output/pdf/tensor-geometry-for-humans.pdf#page=210) | Optional extensions inspired by Jay Thrussell's notes: inverse-variance estimation and parallel resistance, Fisher information ($d^2/(d+1)$), 4D scalar curvature, heat-kernel asymptotics, and the Schwarzschild radius constraint. |
| **A guide to the notation & References** | [p. 209](output/pdf/tensor-geometry-for-humans.pdf#page=219) | Two-page linked notation guide (including recycled letters and overloaded words) and 156 linked references. |

---

## The 2026 preprints covered

This book covers the October–December 2026 tensor-geometry wave across three source groups (detailed in [§11.4](output/pdf/tensor-geometry-for-humans.pdf#page=181) and [Appendix A.2](output/pdf/tensor-geometry-for-humans.pdf#page=187)):

- **Anthropic (Claude):** Appendix B of [*A $2^{o(n)}$ time algorithm for 3-SAT*](https://hexagonmath.org/pdf/2610.00577v1) (Oct. 2026) introduced the crossing decomposition splitting two crossed wires with diagonal rank $n^{\sqrt{2}+o(1)}$, used in §3.6 and (in integral form) §6.3.
- **OpenAI ([`openai/math`](https://github.com/openai/math)):** Twenty-four October–December 2026 preprints across six families:

| Family | Preprints & where they appear in the book |
| --- | --- |
| **107 & 379** | [Euclidean prices](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), $\omega = 9/4$ [upper](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf) and [lower](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) bounds, [$\mathrm{VP} \neq \mathrm{VNP}$](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf), [permanent / Hamiltonian cycle](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf), [sunflowers](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf), [finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf), and [tape integer multiplication](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf) (§§3.4–3.6, Chs. 4–5, App. C.1). |
| **382** | [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) (two-error stability and mod-8 squares), [adelic comparison](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), [period orbits](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf), [algebraic independence of odd zeta values](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf), and [Schanuel's inequality](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) (Chs. 6–7, §§10.1–10.4). |
| **383** | [The $abc$ conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf), [Vojta's conjecture, and strong Bombieri–Lang](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) (§§9.1–9.4). |
| **384** | [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) (Ch. 8). |
| **385** | [Simultaneous adelic comparison](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf), [spectral height inequalities](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf), [Beal's conjecture / Fermat's Last Theorem](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), and [Erdős–Mollin–Walsh powerful progressions](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf) (§§7.3–7.5, §9.5, App. C.3). |
| **386** | December 19, 2026 wave: [Birch and Swinnerton-Dyer rank conjecture over $\mathbb{Q}$](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), [finiteness of Tate–Shafarevich groups](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf), [elliptic-curve Riemann hypothesis](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), and [the Tate conjecture / function-field BSD](https://github.com/openai/math/blob/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/paper.pdf) (§10.5). |

- **Human 2026 foundations and follow-ups:** [Sakabe–Doğan–Walter](https://arxiv.org/abs/2601.21553) and [Alman–Li–Pratt](https://arxiv.org/abs/2604.01386) (support functionals and the first explicit positive-characteristic spectral points), [Amanov–van den Berg–Zuiddam](https://arxiv.org/abs/2610.30054) ($\omega \le 9/4$), [Khoruzhii](https://lemmata.iol.berlin/crossing-decomposition) (integral crossing decomposition), [Sra](https://hexagonmath.org/pdf/2611.01066v1) (Euclidean prices for sums of squares over fields), [Barsky–Pérez-Marco–Ramis](https://arxiv.org/abs/2606.01395) and [Le Blanc](https://hexagonmath.org/pdf/2612.01557v1) (eñe product and big Witt ring), [Daniel Lowengrub](https://www.daniellowengrub.com/blog/2026/11/29/vnp) (self-contained $\mathrm{VP} \neq \mathrm{VNP}$ exposition), and [Jay Thrussell](https://zenodo.org/records/25303486) (electrical tripod and 4D curvature/heat-kernel links).

All 2026 preprint claims remain under active mathematical review. OpenAI tracks its Lean formalization coverage for [Family 379](https://github.com/openai/math/blob/main/lean/docs/379.md), [Family 383](https://github.com/openai/math/blob/main/lean/docs/383.md), [Family 384](https://github.com/openai/math/blob/main/lean/docs/384.md), [Family 385](https://github.com/openai/math/blob/main/lean/docs/385.md), and [Family 386](https://github.com/openai/math/blob/main/lean/docs/386.md); note that a Lean proof may take a different route from the corresponding paper. This book itself has no formal verification.

---

## Collected print edition

The [collected print edition](output/pdf/tensor-geometry-for-humans-collected.pdf) is formatted for US Letter double-sided printing (print at actual size, flip on the long edge; the back cover always faces out on the final sheet). The [Guide to Appendices](output/pdf/tensor-geometry-for-humans-collected.pdf#page=7) on page v maps all six optional, non-overlapping appendices:

| Appendix | Purpose | Printed page | PDF page |
| --- | --- | ---: | ---: |
| **A · A reading-group guide and paper map** | Six-meeting plan and paper dependency map. | 175 | [186](output/pdf/tensor-geometry-for-humans-collected.pdf#page=186) |
| **B · Technical proofs and derivations** | Degeneration, spanning trees, mod-$k$-flat, impossibility, Dwork, and Fontaine proofs. | 180 | [191](output/pdf/tensor-geometry-for-humans-collected.pdf#page=191) |
| **C · Placed tensors across mathematics** | Projections/box theorem, Witt rings/slice rank, prime-power physics, and five-field comparison table. | 189 | [200](output/pdf/tensor-geometry-for-humans-collected.pdf#page=200) |
| **D · Statistical estimation, curvature, and heat flow** | Inverse-variance weighting, Fisher information, 4D curvature, and heat flow. | 200 | [211](output/pdf/tensor-geometry-for-humans-collected.pdf#page=211) |
| **E · What can one corner see?** | Two-page board warm-up handout for Meeting 1. | 218 | [229](output/pdf/tensor-geometry-for-humans-collected.pdf#page=229) |
| **F · Marking a chessboard** | Original `rain-1/8-7-4` workshop extending §6.3 to $k$ axes, 7-sheet gadgets, and fault-tolerant rectangles. | 221 | [232](output/pdf/tensor-geometry-for-humans-collected.pdf#page=232) |

The three other untouched `rain-1/8-7-4` notes (`short-proofs.tex`, `seminar.tex`, `tensor-geometry.tex`, plus their standalone A4 PDFs in `output/pdf/`) remain in the repository for provenance rather than being duplicated in print, with their standout standalone arguments folded into Chapter 11 (Problems 19 and 20). References inside Appendix F use its original local page numbers (1–10); the volume page number sits in the bottom margin.

---

## Digital companions, verification, and building

- **Course bundle:** [output/tensor-geometry-for-humans/](output/tensor-geometry-for-humans/) holds the PDF, LaTeX source, [reader's guide](output/tensor-geometry-for-humans/READ-ME.md), [offline interactive lab](output/tensor-geometry-for-humans/lab.html) (six interactive experiments), and five standard-library Python verification scripts (`chapter_one.py`, `worked.py`, `trace.py`, `examples.py`, `board_checks.py`). All nine files are also packaged in [output/tensor-geometry-for-humans-course.zip](output/tensor-geometry-for-humans-course.zip).
- **Mathematical audit & style guide:** [MATH-CHECKS.md](MATH-CHECKS.md) distinguishes self-contained calculations, finite examples verified by Python, and external research claims; [STYLE.md](STYLE.md) records the plain-prose and worked-example conventions enforced across the book.

### Run the Python checks (Python 3.9+, standard library only)

```sh
cd output/tensor-geometry-for-humans
python3 -B chapter_one.py
python3 -B worked.py
python3 -B trace.py
python3 -B examples.py
python3 -B board_checks.py
```

### Rebuild the standalone PDF

Requires TeX Live (`pdflatex` with `newpxtext`, `newpxmath`, `microtype`, `tikz`, `tcolorbox`, `booktabs`, `caption`, `hyperref`, `needspace`, `placeins`):

```sh
cd output/tensor-geometry-for-humans
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error tensor-geometry-for-humans.tex || break
done
cp tensor-geometry-for-humans.pdf ../pdf/tensor-geometry-for-humans.pdf
```

### Rebuild and validate the collected print edition

Requires TeX Live (`pdflatex` and `pdftex`), Python 3.10+, and `pypdf` (or `uv`, which resolves the inline script dependency automatically):

```sh
uv run print-edition/build.py
# or: python3 print-edition/build.py
```

[print-edition/build.py](print-edition/build.py) compiles the book, the [Meeting-1 handout](output/pdf/what-can-one-corner-see.tex), and `marking-a-board.tex` in a scratch directory, restores internal links, and validates all contents targets, page sizes, section order, zero blank interior pages, and zero digital references before writing [output/pdf/tensor-geometry-for-humans-collected.pdf](output/pdf/tensor-geometry-for-humans-collected.pdf).

---

## Relationship to `rain-1/8-7-4` & Licensing

This repository (`iskandr/tensor-geometry-for-humans`) began as a fork of **[`rain-1/8-7-4`](https://github.com/rain-1/8-7-4)** (commits from December 12–14, 2026, originally a 105-page plain-TeX A4 draft titled *Eight, Seven, Four: A first course in tensor geometry*) and intentionally preserves its attribution, git history, and untouched original root files for provenance.

### How much changed from the original repo

While rooted in `rain-1/8-7-4`'s core pedagogy, the book has been **rebuilt from the ground up across 20+ revision passes**:

- **Re-typeset and re-architected in LaTeX:** Converted from a plain-TeX (`pdftex -ini`) A4 draft with raw PDF-literal graphics into a freshly typeset US Letter LaTeX `book` (`pdflatex`, Palatino typography, vector TikZ diagrams) organized into four parts and eleven balanced chapters with direct, non-metaphorical titles.
- **Substantially expanded mathematical scope:** Added full coverage of the **December 14 wave** (simultaneous adelic comparison, Bose/Fermi prime-power laws, logarithmic circles, Fontaine prime derivatives, explicit Beal/Fermat/Erdős–Mollin–Walsh bounds), the **December 19 wave** (Family 386: BSD rank conjecture over $\mathbb{Q}$, finiteness of Tate–Shafarevich groups, elliptic-curve RH, and the Tate conjecture / function-field BSD), **Anthropic's October 2026 crossing decomposition**, and **six human 2026 follow-ups** (Amanov–van den Berg–Zuiddam, Khoruzhii, Sra, Barsky–Pérez-Marco–Ramis, Le Blanc on the eñe product and big Witt ring, and Jay Thrussell on the electrical tripod, Fisher information, 4D curvature, and heat flow, expanded into Appendix D).
- **Rewritten for a linear-algebra-only reading group:** Added *Preliminaries*, Schöning & Pruim's five-line Kolmogorov-complexity warm-up on infinitely many primes (with the Bloom–Gowers discussion), ten *Chapter roadmap* cards (flagging prerequisites, constructive algorithms vs. proof machinery, and downstream uses), thirteen *Before the proof* orientation cards, eighteen *Optional background* boxes (including asymptotic spectra, Gibbs free energy and variational inference, graphical-model tensor contraction, rotating calipers and 2D CAD offsetting, and practical GPU sorting / zkVM tools), fifteen discipline-switch signposts, inline glosses for every advanced term and notation collision, separate technical-proofs (Appendix B) and cross-field connections (Appendix C, with a five-field comparison table) appendices to keep the main flow linear, a two-page linked Notation Guide, 156 linked references, 20 graded problems with full solutions (folding in standout proofs from the standalone notes), a six-meeting reading-group guide and paper dependency map (Appendix A), a two-page Meeting-1 whiteboard handout (Appendix E), a writing style guide ([STYLE.md](STYLE.md)), a mathematical audit ([MATH-CHECKS.md](MATH-CHECKS.md)), and an automated US Letter collected print-edition builder and validator ([print-edition/build.py](print-edition/build.py)).
- **What was retained from `rain-1/8-7-4`:** The opening 8–7–4 matrix-multiplication puzzle, ink/teal/rust color palette, core worked examples (Strassen table, `CAR`/`BAT`/`COT` word triangle, memory trace, bitonic sort trace, 4-voxel sculpture), adapted offline lab (`lab.html`) and Python scripts, plus all untouched original root files (`seminar.tex`, `short-proofs.tex`, `marking-a-board.tex`, `tensor-geometry.tex`, `tensor-lab.html`, `board_checks.py`, `examples.py`, and their standalone A4 PDFs) kept verbatim for provenance.

### Licensing

- **Upstream repository (`rain-1/8-7-4`):** Contains **no `LICENSE` file and no license headers**, so its licensing terms are unknown (under default copyright law, unlicensed repositories are *All Rights Reserved*). Because this edition builds directly on `rain-1/8-7-4`'s structure, palette, examples, lab, and scripts, it does not claim to be a clean-room rewrite or to sever ties with the original work.
- **Primary mathematical preprints (`openai/math`):** Licensed under **Apache License 2.0 (`Apache-2.0`)**.

### File-by-file status

| Files | Status |
| --- | --- |
| `output/tensor-geometry-for-humans/tensor-geometry-for-humans.tex`, `output/tensor-geometry-for-humans/tensor-geometry-for-humans.pdf`, `output/pdf/tensor-geometry-for-humans.pdf`, `output/tensor-geometry-for-humans/READ-ME.md`, `README.md`, `MATH-CHECKS.md` | **Extensively rewritten LaTeX edition derived from `rain-1/8-7-4`.** Freshly typeset (`book` class, Palatino typography, TikZ figures) with rewritten exposition, expanded late-2026 coverage, problems, solutions, bibliography, and tripod cover, while retaining the palette, opening 8–7–4 puzzle, and core worked examples from `rain-1/8-7-4` alongside material from the primary literature and Apache-2.0 `openai/math` preprints. |
| `output/tensor-geometry-for-humans/lab.html`, `worked.py`, `chapter_one.py`, `trace.py`, `examples.py`, `board_checks.py` | **Adapted from `rain-1/8-7-4`** and expanded to stay consistent with the revised chapters, examples, and problems. |
| `seminar.tex`, `short-proofs.tex`, `marking-a-board.tex`, `tensor-geometry.tex`, `tensor-lab.html`, `board_checks.py`, `examples.py`, `output/eight-seven-four-first-edition.zip`, the four standalone A4 PDFs | **Untouched originals from `rain-1/8-7-4`.** |
| `print-edition/`, `output/pdf/tensor-geometry-for-humans-collected.pdf`, `output/pdf/what-can-one-corner-see.tex` and its PDF | **New reading-group and print materials.** The collected edition appends the Meeting-1 handout (Appendix E) and the chessboard workshop note (Appendix F) with a shared Guide to Appendices. |

### Redistribution note

Because this edition builds directly on `rain-1/8-7-4` and its upstream license is unspecified, **keep it as a GitHub fork of `rain-1/8-7-4`** (preserving attribution and commit history under GitHub's Terms of Service) rather than a detached standalone repository, **do not add a permissive open license claiming to cover upstream material**, and **contact the original repository author (`rain1@airmail.cc`) or open an issue on `rain-1/8-7-4`** before republishing or redistributing outside a GitHub fork.
