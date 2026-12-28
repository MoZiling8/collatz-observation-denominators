# Reading the proof

[Article](../paper/counting.pdf) · [Source](../paper/counting.tex) · [Exact checks](../REPRODUCE.md)

## Where the arguments separate

**Two observables.** Lemma 4 computes the denominator of the total from a word and its reversal. They are correlated. No independence assumption enters the proof. Lemma 5 uses sign reversal after half a period to make the joint denominator equal to that of the total. This equality is specific to the paired model.

**Uniformity.** In Lemma 6 the maximizing indices may depend on the prime and may coincide. In Lemma 7 check the first and last positions where prefix counts differ. For change sets the rational root test replaces the valuation argument. In Theorem 8 use only the prescribed adjacent pairs of intervals. Allowing every cut without compensation would lose a factor of the length.

**Enumeration.** Proposition 9 counts primitive rotation classes, with reversal kept separate. A generator with denominator one must still be allowed. The implementation uses the tighter integer bound (14) and breaks ties using least rotations. Tags are measured afresh in each orientation. The storage claim is for [the streaming enumerator](../checks/enumerate.py). The small validation runs retain sets for comparison. Proposition 10 counts paired candidates and does not estimate the cost of obtaining divisors.

**Construction.** Lemma 11 includes a row shift and sign reversal at the last column. In Proposition 12 the quotients are pairwise coprime but may share a factor with the common base. Example 13 shows why the gcd correction matters. Lemma 14 forces a large divisor after one flip. In Theorem 3 the number of changes is fixed before stretching. The density parameter refers to the unstretched word. Corollary 15 permits a wider class of changes without fixing that count.

## Earlier work and limits

[Belaga, equation (3.6)](https://www.impan.pl/shop/en/publication/transaction/download/product/82606) gives the minimum bound used in (14). [Hong, Theorem 1 and Lemma 9](https://hexagonmath.org/pdf/2612.04976v1) and [Sharma, Theorem 5.3](https://arxiv.org/abs/2612.19161) provide context for cancellation at fixed weight. Section 4.2 derives a second proof of the total counting exponent from cyclic deletion. No priority or optimality claim is made for that exponent. Compare the earlier [fixed-run bound](https://hexagonmath.org/abs/2612.10385v1) with the growing counts in Theorem 3.

The estimates allow isolated exceptions. A counterexample to [FC6](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md) would require a primitive cycle with $`Q>1`$ and $`Q_1=1`$. The examples of Theorem 3 have $`Q_1>1`$. See [contributions and review status](provenance.md).
