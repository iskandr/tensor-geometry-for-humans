# Writing and Exposition Style Guide

This guide sets the prose, structure, and presentation rules for *Tensor Geometry for Humans* and its companion files. Follow it on every edit.

## 1. Plain, direct prose (no LLM slop)

- **Ban count-contrast formulas.** Never write headings, subtitles, or sentences of the form *"Two puzzles, one idea"*, *"Five fields, one scoreboard"*, *"Three shapes, one bound"*, *"One rule, many theorems"*, or similar parallel antitheses. State plainly what the section does.
- **Minimize analogies and dramatic verbs.** Name the mathematical object or operation directly instead of reaching for metaphors (*scoreboard*, *Rosetta Stone*, *toll*, *wallet*, *detour*, *wall*, *bridge*, *ladder*, *crossroads*, *riddle*, *sneaky*, *kills*, *shatters*, *cracks*, *escapes*, *defeats*, *unmasks*, *pinpoints*).
- **Keep a physical model only when it is a literal formula.** Parallel resistors literally compute $R_{\mathrm{eff}} = (\sum a_i^{-1})^{-1}$, and offsetting a convex polygon by width $t$ literally computes $A(t) = A(0) + 2Wt + \pi t^2$. Do not add loose analogies on top of the math.
- **Keep paragraphs short.** Aim for 2–4 sentences per paragraph. Remind readers in 1–3 plain words what a recurring symbol means when it returns in a later section.
- **Name concrete referents, never vague pointers.** Say *"one invocation of a $2\times 2$ matrix-multiplication subroutine"* rather than *"the call"*, *"square $2^s \times 2^s$ matrices"* rather than *"matrices of side length $2^s$"*, and *"the $M_2$-versus-$D_4$ tie"* rather than *"the opening puzzle"*.
- **Carry one question forward.** What program achieves this cost, and what certificate proves a lower bound? Explain which bound each new tool improves and where it falls short. Put optional examples and alternate proofs in a marked `sidequest` box or a section headed *Side quest*. Readers should be able to skip them and follow the next step.
- **Signpost every shift between mathematical disciplines.** Whenever the text moves into a new field (communication complexity, information theory, additive combinatorics, quantum information, Euclidean convex geometry, electrical circuits, computability, $p$-adic arithmetic, complex analysis, Galois theory, or algebraic cohomology), place a `\fieldswitch{...}{...}` cue explaining why that field enters.
- **Contextualize every chapter and major tool.** Open every chapter (Chapters 1–10) with a `\begin{roadmap}` card listing *Needed from earlier*, *Built here*, *Constructive algorithms vs. proof machinery*, and *Used next in*. Never introduce a heavy formalism (flattening, SVD entropy, asymptotic spectra, placed tensors, sorting networks, Smith normal form, two-error norms) without an explicit plain-language explanation of why we need it, what it enables, and whether it is a practical constructive tool or non-constructive proof machinery.

## 2. Show concrete arrays, matrices, and tables

- **Never describe a small matrix calculation in prose alone.** Whenever an example reduces a matrix modulo $p$, perturbs entries, adds rows, or counts points modulo $p$, display the actual small matrices or a compact table so the reader can see the result without doing mental arithmetic.
- **Orient readers in the array.** Name the axes, draw slices through the tensor, and track a coefficient across changes of view. Label what stays fixed, what indexes rows and columns, and how the same entry is addressed in code.
- **Put Python/NumPy code in dedicated blocks.** Keep runnable snippets inside `\begin{tcolorbox}[codebox]` rather than mixing multi-token code expressions inline with mathematical prose.
- **Build from the smallest concrete instance.** Show the $2\times 2$ or $p = 3, 5$ calculation first, check every entry, and only then state the general $n$-dimensional or arbitrary-prime formula.

## 3. Context by stage of the book

- **Inside front cover (page 2):** Colophon only—brief reading-group introduction (*Our reading group*) and attribution (*Credits and inspirations*). Never put a back-cover pitch or uncontextualized metaphor before the Preface.
- **Preface:** Start with proper context (the October–December 2026 wave of preprints and the unifying optimization idea), list the 2026 results covered (with links), state who the book is for and how to navigate it, distinguish what is proved in full from what is quoted, and note active community review / Lean verification.
- **Chapter 1** follows matrix multiplication from the cost of a program through Strassen's recursive decomposition, basis tests, tensor rank, restriction, and asymptotic rates, returning to the same product in the code and diagrams. Introduce modular rank with the arithmetic applications.
- **Build outside formalisms from scratch.** Assume linear algebra and light programming only; introduce linear programming duality, shadow prices, convex cones, Farkas certificates, $\mathrm{CAT}(0)$ triangles, and Max-Cut / Goemans–Williamson relaxations step by step from tiny numerical examples and diagrams before using them.

## 4. Structure and typography invariants

- **Direct section titles.** Every chapter, section, and aside title should name the mathematical topic plainly.
- **Zero em-dashes** (`---` or `—`) in the LaTeX source (use parentheses, colons, semicolons, or separate sentences).
- **Zero `\forall` or `\asymp`** in the LaTeX source (write "for all" / "for every" and explicit constants or $\Theta(\cdot)$).
- **Complete bibliography hygiene:** 100% of `\bibitem` entries cited (`0` uncited, `0` missing), with verified DOI/arXiv/GitHub links.
- **Layout invariants:** Zero LaTeX warnings/overfulls/underfulls, 2-page standalone Contents (3-page collected Contents including Guide to Appendices), zero short orphan spill pages, even physical page count with the Back Cover on the literal last page.
