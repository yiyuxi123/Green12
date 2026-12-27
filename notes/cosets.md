[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# 随机陪集中的十点莫比乌斯梯

2026-12-26 上海。Green12.green_12，Ben Green 第 12 题。本文为内部核查记录。完整双语证明、依赖与程序见 [中文稿](../papers/Green12-cosets-zh.pdf)、[English](../papers/Green12-cosets-en.pdf)、[两版 TeX 源稿与核验包](../papers/Green12-cosets-sources.zip)。未署名、未投稿，待独立审查和形式化。

## 1. 核查与方向

[原题第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9) 问任意阶 \(N\) 的有限阿贝尔群 \(G\)、任意密度 \(\alpha\) 的集合 \(A\)，是否有至少 \(N^{10}\alpha^{15}\) 个有序十元组，使所有 \(x_i+y_j\) 在 \(j=i,i+1,i+2\bmod5\) 时落入 \(A\)。允许重复。列号平移后取 \(j=i,i\pm1\)，图是 \(K_{5,5}\setminus C_{10}\)，即十点 Möbius ladder。

[上稿](entropy.md) 的 400 份输入及有限核验程序已复核。上稿表明，对每次都生成额外三点见证的构造，统一指数 \(77/5\) 和群阶损失 \(2/13\) 都可能达到极限。继续调整这类抽样的混合比例不能覆盖临界稀疏集合的主要计数。本次转向排除见证后的计数，要求同一个随机母集的所有子集同时成立，并用反向转移保证能表现真正的稠密亏损。

外部状态沿用上海同日的[主稿第 1.2 节](../papers/Green12-zh.pdf)及上稿第 1 节的预印本、作者版本、形式化和仓库核查范围。又查题号、等价图、GitHub 议题和一般解答。[平台日志](https://github.com/conjectures-io/conjectures-tasks/blob/main/tiers/tier-1/RETIREMENTS.md)的撤题不说明已解。[Davis 等](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/)列有四分之一与带条件结果及 [Bimrose 七分之一的源码](https://github.com/MBimrose/formal-results/blob/0577eab82fab7e6120d87198b859469364e73a97/results/green-12-density-one-seventh/Solution.lean#L5311-L5340)，本次未另行编译。重新直连 [Peng–Wu](https://zenodo.org/records/25032663) 未成功，不扩大既有核查范围。外界一般解答状态待核。

随机集合稠密模型的背景见 [Conlon–Gowers](https://arxiv.org/abs/1011.4310) 及 [Nenadov v1，第 1.1 定理](https://arxiv.org/abs/2610.39176v1)。后者处理随机抽取超图顶点，给出与稠密子集的比较。本文在一个商点入选时允许整个陪集内部自由选点，证明覆盖任意不分裂扩张和不受限制的陪集大小。标量商群阈值与稀疏超图的二阶矩尺度一致。这里提供独立论证，不主张优先权。

## 2. 结论和边界

写 \(N=M|H|\)，从商群 \(K=G/H\) 的 \(M\) 个元素中按概率 \(p\) 独立选取，原像为 \(B\)，密度 \(q\)。以 \(T\) 表示十五个函数值的乘积平均，\(I\) 只计十五个和在商群上互异的赋值。假设 \(M,Mp\to\infty\)。第 1.1 定理给出一个对所有 \(s\) 同时有效的结论。当 \(pM^{4/7}\to\infty\) 时，
\[
 \min_{A\subseteq B,\,|A|=s} I(1_A/q)
    =\min_{0\le d\le1,\,\mathbb E d=s/|B|}T(d)+o_{\mathbb P}(1).
\]
两个方向都可配对，允许观察母集之后决定全部细节。若增长条件不满足，则沿子列出现固定正比例的孤点，双向转移失败。临界常数尺度下，对每个固定相对密度 \(1/14\le r<1\) 也有极小值缺口。反例涉及商群上互异的计数，不能用来否定原题。

[旧随机母集稿](../ARCHIVE.md) (`A_UNIFORM_TRANSFER_FOR_EVERY_SUBSET_OF_A_RANDOM_AMBIENT_SET_AND_THE_RELATIVE_ONE_THIRTEENTH_BOUND_IN_GREEN_12.md`)第 2 节在 \(p\asymp N^{-2/5}\) 时给出 \(|H|\le N^{1/65-\epsilon}\) 的充分范围。现为 \(|H|=o(N^{3/10})\) 的充要条件。此处是对转移本身的界。若又有 \(Mp^3\to0\)，排除对整个商群母集的额外见证仍保留极小值。第 7 节使用 [主稿定理 1.1](../papers/Green12-en.pdf)，对应[十四分之一证明](dense.md)，给出临界规模上所有相对密度至少 \(1/14\) 的子集严格满足原题。

第 8.1 定理将一般原题等价地写成一列固定群上的检验。对每个固定 \(j\ge1\)，取相对密度 \(2^{-j}\)（向下取整），还可排除商群额外见证，并容许乘法因子 \(\exp(-\sqrt j)\)。第 9 节给出无需第 7 节稠密输入的 \(77/5\) 熵证明，覆盖 \(j=1,\ldots,13\)。\(j=14\) 起这个比较失效。任意大的固定 \(j\) 尚待证明。等价命题不改变无条件精确密度界和全覆盖群阶。

下一步应优先检验能否对一切 \(j\) 得到对数损失 \(o(j)\)，或证实某类模型仍会付出正比例损失。若转移后仅使用已知的统一 \(77/5\) 指数，损失为 \((2\log 2/5)j\)，改变抽样参数并不能消除它。

## 3. 可重复核查

在源码包的 Green12-cosets 目录，以 Python 3 执行 verify.py 并与 expected.txt 比对。程序逐个核查所有非空子图、十组三点见证全命中时的单位系数、非分裂 \(\mathbb Z/52\to\mathbb Z/26\) 的两个根坐标取值与全部根边，以及三个有理模型的边缘和熵。用 \(\log2=2\operatorname{arctanh}(1/3)\) 的有理上下界核实 \(j=13,14\) 的分界。重建 PDF 执行 python3 -B build.py --cached。完整重放命令和校验值在项目恢复清单中。上述有限核验不能替代对解析证明的独立审阅。
