# 有理考拉兹循环中奇偶观测的小分母问题

**MoZiling8 · 研究预印本 · v1.0.0 · 2026 年 12 月 29 日**

[英文论文](paper/counting.pdf) · [直接下载 PDF](https://github.com/MoZiling8/collatz-observation-denominators/releases/download/v1.0.0/counting.pdf) · [中文证明](paper/zh-CN.md) · [LaTeX](paper/counting.tex) · [完整发布包](https://github.com/MoZiling8/collatz-observation-denominators/releases/tag/v1.0.0) · [English](README.md)

在相同的半周期和变号数下，把一个变号点移动一格，观测分母的二进制位数可以从 231 变成 27,714。本文证明这种差距能沿无限多个长度持续出现。

| 半周期 | 半圈变号数 | 移动前分母位数 | 移动后分母位数 |
| ---: | ---: | ---: | ---: |
| 30 | 15 | 28 | 58 |
| 4,620 | 1,767 | 183 | 9,241 |
| 13,860 | 4,973 | 231 | 27,714 |

## 研究结果

把有理循环的状态全部相加，再依次用每个平移后的奇偶字筛选状态求和。总和的约分分母记为 $`Q_0`$，全部这些读数的最小公分母记为 $`Q_1`$。

- **逐层计数。** 对每一个允许的重量 $`K`$，当二进字长 $`n`$ 增大时，几乎所有本原字的 $`\log_2 Q_0/n`$ 趋于 1。定理 8 的有限界也能处理 1 很少的情形。
- **逐个搜索。** 定理 2 用正反两个方向较小的分母和最小轨道元素，把总和为整数的全部候选旋转类逐个生成，并检验所有平移。位运算上界为 $`2^{n/2+o(n)}`$，工作空间为多项式量级。第 4 节说明了与已有文献的关系。
- **逐字反例。** 符号平移 $`h`$ 后取反，用 01、10 编成二进字，此时 $`L=Q_0=Q_1`$。在半圈变号数 $`k`$ 与 $`h`$ 的比值趋于任意指定的 $`0<\delta<1`$ 时，存在一列本原字，移动一处变号一格前后分别满足

$$
\log_4 L\sim\frac{(\log k)^3}{2(\log\log k)^2},
\qquad \frac{\log_4 L'}h\to 1 .
$$

拉长符号后，变号数的增长可以受任意趋于无穷的上限约束。两种分母都大于 1。上述反例排除逐字统一的正指数率，未推翻[一阶奇偶观测问题 FC6](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md)，也未解决考拉兹猜想。

## 复算与贡献

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

[复算说明](REPRODUCE.md) · [英文证明导读](docs/review.md) · [引用信息](references.bib) · [文件校验](SHA256SUMS.txt) · [搜索结果](checks/integral.tsv)

MoZiling8 选择研究方向，提出变号数增长、正反读和一阶奇偶观测等问题，要求核查证明、查新、复算并发布。OpenAI Codex（GPT-6）承担主要数学推导、例子构造、程序编写与运行、文献检索和中英文写作。成果主要由 AI 生成，内部复核由同一 AI 系统使用另外编写的程序完成。未声明终稿证明的任何部分已由人类独立核验并理解，尚无同行评议或形式化验证。 详见[人机分工](docs/provenance.md)。
