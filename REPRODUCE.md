# Reproducing the computations

Run the command below in a clean checkout of v1.0.0 or in the extracted release directory. Use Python 3.11 or later with assertions enabled. The recorded outputs were produced with CPython 3.13.0. The checks require only the standard library and no network access.

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

The [runner](checks/reproduce.py) checks the complete inventory against [SHA256SUMS.txt](SHA256SUMS.txt), excluding Git metadata and the manifest itself. It then compares each result line by line with its recorded output. Write any new output outside the release directory.

## Running individual checks

~~~sh
python -I -B -S -X utf8 checks/verify.py
python -I -B -S -X utf8 checks/verify.py --extended
python -I -B -S -X utf8 checks/enumerate.py 36 --through --bounds
python -I -B -S -X utf8 checks/enumerate.py 36 --through
~~~

- [verify.py](checks/verify.py) checks the two denominator identities, window estimates, interleaved examples and the search. The short run covers binary words through length 13, sign inputs through half-period 11 and integral totals through length 26. The [extended log](checks/checks.txt) uses 18, 15 and 36 respectively. The full run checks 453,148 admissible labelled words and compares primitive rotation classes with the search. Large examples use direct summation on the encoded word and Lemma 5. The verifier does not evaluate each shift of those large words.
- [enumerate.py](checks/enumerate.py) implements the streaming search. The [bounds run](checks/bounds.txt) counts odd starts before the coprimality test using (12) and (14). These counts are 17,550,444 and 5,446,695. They measure search ranges, not elapsed time. The same classes are recovered with both cutoffs.
- The [search table](checks/integral.tsv) contains length, weight, least rotation, the state denominator Q, total denominator Q0, joint denominator Q1 and a flag for Q greater than one and Q1 equal to one. Of its seven entries, the first is an integral control. All six nonintegral classes are detected by shifts. The counts from the two programs overlap.
- Omit `--through` to process a single length. The time bound remains exponential. No finite result here proves general detection.

## Building the paper

The [LaTeX file](paper/counting.tex) is self-contained. Copy it to a separate directory to build. The supplied [PDF](paper/counting.pdf) was built with Tectonic 0.17.0. A separate build with TeX Live 2026 also gave 11 pages. The bytes may vary with the compiler, fonts and metadata.

~~~sh
tectonic --untrusted counting.tex
~~~

Alternatively run the following command three times with a current TeX Live distribution containing amsart, geometry, amssymb, booktabs and hyperref.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error counting.tex
~~~

## 中文说明

解压完整发布包，在其顶层目录运行第一条命令。程序先检查全部文件及其 SHA-256，再分别执行扩展复算、比较两种起点范围、核验流式搜索的全部输出。若只想快速测试，可单独运行不带参数的 verify.py。请在其他目录编译 TeX。两套程序的样本有重叠，不宜把样本数相加。详见[中文证明](paper/zh-CN.md)和[贡献说明](docs/provenance.md)。
