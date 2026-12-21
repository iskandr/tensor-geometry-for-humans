# Let the figures carry more of the argument

Editorial recommendations for *Eight, Seven, Four* · 17 December 2026

These notes refer to the draft before the figure edits. The [page 17 sample](output/pdf/figure-1-5-sample.pdf) is now incorporated in the [revised book](output/eight-seven-four/eight-seven-four.pdf#page=27). The two matrices appear once on that page, alongside the argument about recovering three independent products.

**Spend the space you save on the next inference.** A good lead gives the reader something to look for. The drawing supplies the evidence. The caption explains how to read it or names a consequence. The next paragraph does the part that still needs an argument. A useful test is to cover the caption. If the only thing lost is a list of labels already in the drawing, try a different caption.

Page and source line numbers below refer to the earlier draft. Figure numbers are unchanged.

## Six edits I would make first

### 1. Figure 1.5 · Two flattenings · pp. 17–18

**Keep the first matrix on p. 11.** In §1.3 it proves a lower bound on the cost of multiplication. In §1.5 the question is which test rules out recovering three independent products. The reader needs to compare two choices of rows.

- **Before** (1070–1085) — Keep the polynomial and the names of the inputs and outputs. Delete the pair of arrays at 1071–1084. Move the reshape instructions to a short code note after the argument.
- **Inside** (1141–1193) — Keep the two arrows, matrix dimensions, highlighted entry and formulas beneath the matrices. Remove the arrow labels that repeat the panel headings, the second copy of each rank in the headings and “only 2 rows!”
- **Caption** (1195) — “In each flattening of $P$, one index names the row and the other two name the column.”
- **After** (1199–1207) — Replace the repeated display of ranks with the reason for them. Columns $ac,ad,bd$ form a three-by-three identity on the left. Columns $cu,cv$ form a two-by-two identity on the right. Both flattenings of $D_3$ have rank three. The first-input rank would have to increase under restriction, which is impossible.

**Give the lab a new question.** The page settles the output and $X$ cases. Ask readers to predict the ranks with $Y$ on the rows, then check both tensors in Layers. The sample fits the argument, lab prompt and code note on one page at the book’s original type size.

### 2. Figure 2.6 · The missing voxel · p. 39

The drawing, its two bottom notes, the caption and the next paragraph all reveal the solution. Keep the four cube labels, the dashed corner, and the three grids showing which voxels share a pixel. They let the reader verify the answer.

**Lead** (2008–2010)

> A friend sees only the three shadows of your four cubes. Which cube could you take away without your friend noticing?

**Drawing and caption** (2062, 2114, 2116) — Remove both bottom notes. Give the reader a way to check the deletion.

> Each dashed square marks pixel $00$. The two addresses inside it belong to cubes that cast the same shadow there.

**After** (2120–2122) — Replace the repeated list of all three views with a bridge back to Chapter 1.

> We can remove $000$ because a different cube covers its place in each view. Now read the three coordinates as choices between C/B, A/O and T/R. The cubes that remain spell CAR, COT and BAT. The missing cube spells CAT.

Keep the explanation that follows. A matrix with just two columns cannot have rank three. That gives the reader a reason to add the address factor.

### 3. Figure 3.1 · The stale read · pp. 53–54

Keep the two orders, the bracket and “wrote 2, read 7.” Delete the sentence under the diagram (2639–2640). It reads the bracket aloud. Keep the invitation on p. 53 to look at the left side first.

**Caption** (2642)

> Within one address, the value leaving a row must equal the value entering the next. Compare the two bracketed rows for $A$.

The reader can now check any such trace. Keep the following paragraph about a prover dropping a write. It explains the need for Figure 3.2.

### 4. Figure 2.9 · The Fourier rectangle · p. 49

The two prices are printed under the panels. The long caption repeats them and gives the small-$L$ expansion that the following text uses again. Keep the construction of $T_M$, the local map at $O$ and the cited tightness result (2463–2469). The drawing alone cannot establish that the Fourier route is optimal.

**Caption** (2504)

> Both prices contain the same $L\log_2 N$ term. What remains is the difference between the diagonal of the rectangle and its width, multiplied by $\log_2 N$.

**After** (2508–2514) — Put the small-$L$ calculation directly below the figure, ahead of the signal-processing aside. This is the one place to write the gap.

$$
(\sqrt{1+L^2}-1)\log_2 N
= \frac{L^2}{\sqrt{1+L^2}+1}\log_2 N
\approx \tfrac12 L^2\log_2 N.
$$

The middle expression makes the quadratic dependence visible. Explain why $L$ of order $1/\sqrt{\log_2 N}$ gives a constant gap. In the gate-count paragraph refer back to “this constant gap” and retain the hypothesis on circuit size.

### 5. Figure 4.2 · Two primes, one bound · p. 67

Keep the preceding one-prime example (3147). It gives the reader a baseline. Replace just its last sentence with “What changes if we replace the Smith diagonal $(1,4)$ by $(1,12)$?”

Keep the numerical labels in the plot. Remove the sentence beneath the stacked bar (3199). Make the caption explain why the first bar survives and a second one appears. This preserves the exact arithmetic behind the rounded values.

**Caption** (3202)

> At $\lambda=1$, replacing $4$ by $12=4\cdot3$ leaves the loss at $2$ unchanged at $\ln(8/5)$ and adds $\ln(3/2)$ at $3$. Equation (4.5) bounds their sum.

Use the existing equation reference in TeX. The chart supplies the decimal values, total and ceiling.

### 6. Figure 7.2 · The shuffle square · p. 106

Keep the product of integrals (4357). Replace the list of two inequalities and the answer immediately before the picture (4359) with “At a point above the diagonal in Figure 7.2, which variable comes first?”

**Caption** (4375)

> Read the variables in increasing order. Each $s$ contributes the letter $f$ and each $t$ contributes $g$.

**After** (4379)

> The two triangles give $fg+gf$. With longer words, the letters of each word must keep their own order. Where can we insert T into CA?

Let the existing TCA, CTA, CAT example answer that question. Keep the repeated-letter calculation. It explains a multiplicity the two triangles cannot show.

## The rest of the book

The following are smaller edits or deliberate decisions to keep a reminder. The table uses the current figure numbers so the notes survive changes in pagination.

| Figure | Printed page | Recommendation |
|---|---:|---|
| **1.1** Shared label | 7 | Keep a short key for the shaded face. “The face carries one index $i$ shared by all three sites.” The preceding formula gives the range of $i$. |
| **1.2** Tensor operations | 8 | Retain the paired-index rule, the $D_5$ and $D_6$ examples, and the two meanings of $\otimes$ in the text. Replace the inventory of blocks in the caption with “When $T=D_2$, the product on the right contains two copies of $S$. Which entries of $D_2$ put them there?” Move the NumPy assignments to a short note after the two examples. |
| **1.3** Three wires | 9 | Preserve the comparison across two pages. “In Figure 1.1 all three sites know the same index. Here each index is shared by just two sites.” The vertices already show the pairs. |
| **1.4** Ghost triangle | 14 | End the spellchecker setup on p. 13 with “Which word passes all three checks even though it is missing from the dictionary?” Remove the list of edges at 926. Caption the answer “CAT borrows one edge from each of the three words.” Keep the step sizes and $1+3=2\cdot2$ in the proof. Check that the picture precedes the general recipe after reflow. |
| **1.6** Spectrum | 20 | Let the caption distinguish what the marks mean. “Each point on the left records two values of a function. On the right, the cuts attain 4, Strassen gives an upper bound of 7, and Chapter 2 seeks a value above 4.” Draw the bound as a tick and the sought value as a question mark. |
| **1.7** Slice rank | 25 | Keep the definition and the permission to change axes between summands. Put just $M$ on the top face. Caption “Fix $u$. The matrix $vw^\top$ on the left has rank at most one. The matrix $M$ on the right can have any rank.” Remove the two explanatory sentences under the cubes if using this caption. |
| **2.1** Triangle | 28 | Retain the equations in the text. Replace the three equations in the caption with the explanation the picture can supply. “The two tangents from each vertex to the incircle have equal length. That common length is the vertex weight.” |
| **2.2** Square | 31 | Keep the equal-sum argument in the text and the numerical inequality under the square. Use the lead “Pair the corners in two ways. Does the total stay the same?” in place of the numerical answer before the figure. |
| **2.3** Projection | 32 | Keep the no-backtracking argument and the equation after the picture. End the setup at 1746 after identifying the two chains. Caption “A trip around the boundary covers the shadow once in each direction.” |
| **2.4** Offset | 34 | Keep the caption. It introduces the difference between first- and second-order growth. Retain the full-turn argument for arbitrary polygons. |
| **2.5** Crossing | 37 | Let the tally show the lengths. Shorten the caption to “Both dashed wires cross the dotted cut. In the solid route for $T_+$, only the middle wire crosses it.” Put just “capacity $r$” by the wire. Keep $r\le n^{\sqrt{2}+o(1)}$ in the factorization and the scaling constant in the proof on p. 38. |
| **2.7** Tripod | 42 | Keep the warning about scale. “Read lengths from the labels. The dashed sides show tip-to-tip distances along the solid arms.” Delete the matching explanation from the setup on p. 41. |
| **2.8** Resistors | 43 | Keep the derivation on p. 42 and the general parallel formula. Caption “The resistors stay the same. The meter connects to two tips on the left and to the hub and joined tips on the right.” Let the worked example introduce $w_*=8/3$ after the bound is stated. End the diagram at $R_{\rm eff}=1/3$. |
| **3.2** Sorting network | 54 | Keep the dashed and solid comparator key. Name Batcher and the first four records once in the lead. Retain the point that whole records move, even though the picture shows only keys. |
| **3.3** Controller | 57 | Keep the distinction between every controller and the special one. Delete the last caption sentence on finite-field agreement. It is already on the arrow and explained above. Keep the contradiction in the proof. |
| **4.1** Square with hubs | 64 | Caption “The dashed target stays fixed. Moving the hubs apart shortens four outer arms and lengthens one middle wire.” Leave the derivative and Taylor bound in the proof. Keep the two cut directions in the prose. |
| **4.3** Alice | 74 | Let the geometry and the displayed subtraction carry the two prices. Caption “Only the cost of sharing $k$ changes. Chapters 5–7 ask what it costs to record different kinds of information.” Keep the caveat about a zero price increase and the three concrete chapter questions. |
| **5.1** Critical strip | 78 | Keep the qualifier “hypothetical.” Caption “The two dots inside the strip lie on the critical line. A single hypothetical zero off the line would give all four squares.” This leaves room for the trivial zero at $-2$. |
| **6.1** Projective line | 90 | Keep the general reduction rule on p. 89. Replace the list of three residues there with “Figure 6.1 works this out for $3+125=128$.” Caption “The powers $5^3$ and $2^7$ each give just one prime in the radical. Here $\operatorname{rad}(abc)=2\cdot3\cdot5=30$.” |
| **7.1** Logarithm loop | 100 | Preserve $du/u=i\,dt$ and the definition of monodromy on p. 99. Caption “The loop and the segment give the two columns of the period matrix below. For $du/u$ their entries are $2\pi i$ and $\ln 2$.” Start the next paragraph by asking what integrating $du$ gives. |

## Check after the next build

1. **Read just the pictures and captions.** Can a reader distinguish a bound from an attained value, a dashed distance from a wire, and a hypothetical zero from an example on the line?
2. **Read just the argument.** Definitions, hypotheses and justifications should still be available in text or equations. Keep a verbal explanation wherever color or placement would otherwise carry the only copy of a mathematical fact.
3. **Check the page turns.** Keep Figure 1.5 with the comparison to $D_3$. Check Figures 1.4, 2.7, 2.8, 3.1, 6.1 and 7.1 where the setup currently ends on the preceding page. If pagination moves, update the [lab’s PDF page links](output/eight-seven-four/lab.html).
