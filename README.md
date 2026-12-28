# Small denominators of parity observations on rational Collatz cycles

**MoZiling8 · Research preprint · v1.0.0 · December 29, 2026**

[English paper](paper/counting.pdf) · [Download PDF](https://github.com/MoZiling8/collatz-observation-denominators/releases/download/v1.0.0/counting.pdf) · [LaTeX](paper/counting.tex) · [Release](https://github.com/MoZiling8/collatz-observation-denominators/releases/tag/v1.0.0) · [中文首页](README.zh-CN.md) · [中文证明](paper/zh-CN.md)

How much can one local change affect what a parity observation detects? In the last row of Table 1, moving a single change of sign one place increases the observation denominator from 231 bits to 27,714 bits. The half-period and number of changes stay fixed.

| Sign half-period | Changes | Bits before | Bits after |
| ---: | ---: | ---: | ---: |
| 30 | 15 | 28 | 58 |
| 4,620 | 1,767 | 183 | 9,241 |
| 13,860 | 4,973 | 231 | 27,714 |

## Three results

On a positive rational Collatz cycle, observe the total and the sums selected by each shift of its parity word. Write $`Q_0`$ for the reduced denominator of the total and $`Q_1`$ for the least common denominator of all these observations.

1. **Counts at every weight.** For primitive words of shortcut length $`n`$ and admissible weight $`K`$, set $`D=2^n-3^K`$. For fixed $`0<\varepsilon\le1`$ the proportion with $`Q_0\le D^{1-\varepsilon}`$ is $`O_\varepsilon(1/n)`$ uniformly in $`K`$. Theorem 8 gives a finite bound that also applies to the paired model.
2. **Deterministic enumeration.** Theorem 2 lists all primitive rotation classes with integral total and checks every shift in at most $`2^{n/2+o(n)}`$ bit operations and polynomial working space. Section 4 explains the relation to Belaga's cycle minimum and Hong's deletion argument.
3. **Instability at a fixed change count.** Encode signs by 01 and 10 with sign reversal after $`h`$ places. Here $`Q_0=Q_1=L`$. For every limiting change density strictly between zero and one, Theorem 3 gives examples with $`k`$ changes in a half-period and

$$
\log_4 L\sim\frac{(\log k)^3}{2(\log\log k)^2},
\qquad \frac{\log_4 L'}{h}\longrightarrow 1 .
$$

The prime on $`L'`$ denotes the displaced word. Both denominators exceed one. The paper also treats arbitrarily slowly growing allowances on $`k`$ after stretching. The [single-tag problem FC6](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md) and the Collatz conjecture remain open here.

## Reproduction and review

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

[Instructions](REPRODUCE.md) · [Proof guide](docs/review.md) · [BibTeX](references.bib) · [Hashes](SHA256SUMS.txt) · [Search output](checks/integral.tsv)

MoZiling8 selected the direction and asked for verification and publication. OpenAI Codex (GPT-6) developed the arguments, code and text. This work was primarily AI-generated. No independent human verification, peer review or formal verification is claimed. See [human and AI contributions](docs/provenance.md).
