[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# 隔位重复与 Green 第 12 题的有限群阶界

2026-12-27 上海。[中文补篇](../papers/Green12-order-zh.pdf) · [English supplement](../papers/Green12-order-en.pdf) · [源码与核验程序](../papers/Green12-order-sources.zip)。各 10 页，未署名、未投稿，内部待审。

## 1. 问题、方向与所得范围

[Ben Green 题单第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9) 的 Problem 12，形式名 Green12.green_12。对每个有限阿贝尔群 \(G\)，阶为 \(N\)，每个集合 \(A\) 的大小 \(s\) 和密度 \(\alpha=s/N\)，问满足所有 \(x_i+y_j\in A\) 的有序十元组数 \(X\) 是否至少为 \(N^{10}\alpha^{15}\)。下标模五取 \(j=i,i+1,i+2\)，允许重复。列号平移后 \(j=i,i\pm1\)，图为十点 Möbius ladder \(K_{5,5}\setminus C_{10}\)。

已从[上轮](exchange.md)清单核对 408 个输入，重建交换两列的两版 PDF 与保留件逐字节一致。上一轮的 \(77/5\) 指数及 23 层等价检验尚有缺口。接手后考察固定一条横档、交换对面两列与条件四圈的方法。下文第 3 节记录可复核的部分。仅考虑典型路径的互信息可能漏掉重复顶点带来的大贡献。为直接扩大原不等式成立的范围，本轮保留这些重复并处理了此前计数遗漏的隔位重复。

**本轮内部结论。** 论文第 1 至 6 节把全密度群阶界由 \(2268\) 提高到 \(2338\)，即多覆盖 70 个群阶。第 7 节给出新的稀疏充分条件。写 \(u=N^{-1/5},\ \ell=s/N^{3/5}\)，则充分大的 \(N\) 上，存在绝对常数 \(C\) 使
\[
 \ell\le 2^{1/10}+2.2525409023\ldots u+2.9414261270\ldots u^2-Cu^3
 \quad\Longrightarrow\quad X\ge N^{10}\alpha^{15}.
\]
系数以论文的精确式为准。前稿显式条件的二阶系数为 \(63/25\)，直接展开其估计得 \(2.5352999288\ldots\)。新渐近式未给出确定的起始群阶，有限部分独立核验。沿用[中文主稿](../papers/Green12-zh.pdf)及[英文主稿](../papers/Green12-en.pdf)第 3、4 节，密度至少 \(1/14\) 的结论不变。**一般情形未解决。** 

## 2. 验证与修正

- [主稿源包](../papers/Green12-sources.zip)中的 dense.py 与 sparse.py 已按原始散列和 expected.json 重放。新程序在新源包的 Green12-order 目录用 python3 -B verify.py 重放。4229 组参数中，120 组进入精细比较，共 18362 个最大表示数检验。精细比较的最小余量除以 \(s^5\) 为 \(0.095474786\ldots\)，出现在 \((N,s,M)=(2325,166,36)\)。这里 \(M\) 是非零差最大表示数。对 \(N=2339\) 未作全密度结论。
- 另在循环群阶 4 至 9 和二元初等阿贝尔群阶 4、8 上检查 581 个含零、大小至少三的真子集。程序核对 A 类权重恒等式、误差估计和隔位计数的矩。有限检验均用整数与有理数。它们不能代替解析论证或独立审稿。
- 有限证明修正了早期估计中将 \(z\) 默认为 \(A\) 中元素的错误。第 4 节用 \(r_i\) 个 \(y\) 支付上界。隔位事件允许 \(u=v\) 和 \(y=z\) 或 \(y=w\)。第 6 节分别处理两种相邻重复估计，取其一后才加隔位事件。大群部分直接使用最大表示数无法控制余项，故第 7 节改用两级截断。截断总权的损失用 \(10kZ\) 补偿，未归一化误差为 \(O_J(u^{-12})\)。
- 两份 PDF 均已逐页渲染检查。用新源包运行 python3 -B build.py --cached。固定工具链时要求与保留 PDF 字节一致。命令及散列见本轮恢复清单。

## 3. 固定横档的另一个必要条件

设 \(k_{xt}=1_A(x+t)/\alpha\)，用归一化计数测度，\(\mu(x,t)=k_{xt}\) 表示概率密度。写 \(T=X/(N^{10}\alpha^{15})\)，仅讨论非空集。对两条横档 \(v=(x,t), z=(a,y)\)，令
\[
 R(v,z)=k_{xy}k_{at},\qquad M(v,z)=\int R(v,w)R(w,z)\,d\mu(w).
\]
本节 \(M\) 指核。设 \(P=\int M\,d\mu^2\)，\(D=\int M^2\,d\mu^2\)。\(D\) 是立方体的十二边密度，\(P=\int(R1)^2d\mu\ge t(C_4,k)^2\)。这里 \(t(C_4,W)\) 是两行两列独立均匀、四个角都取 \(W\) 的乘积平均。固定 \(v\) 后，令 \(m_{ij}=\sqrt{M(v,(a_i,y_j))}\)。展开五个横档，交换 \(y_1,y_2\)，得到精确恒等式
\[
 T=\int t(C_4,k\sqrt{M(v,\cdot)})\,d\mu(v)+
 \frac12\int \mathbb E_{a_1,a_2,y_1,y_2}
        \Big(\prod_{i,j=1}^2k_{a_i y_j}\Big)(m_{11}m_{22}-m_{12}m_{21})^2\,d\mu(v).
\]
确实交换前后两项分别为四角权乘 \(m_{11}^2m_{22}^2,m_{12}^2m_{21}^2\)。由四圈两次柯西和 Jensen，首项至少为 \((\int\sqrt M\,d\mu^2)^4\)。用 Hölder 得 \(P^3\le D(\int\sqrt M\,d\mu^2)^2\)。于是
\[
               T D^2\ge P^6\ge t(C_4,k)^{12}.
\]
故若 \(D\le P^3\)，原题已成立。一般情形还缺少对高立方体密度时的下界。一个可检验方向是在 \(\mu^2\) 中保留重复行、列和低重合区域的不同贡献，连同上面的平方差一起估计。有限域扭曲样本与两步条件熵计算仍为探索，不作为论文的证明输入。

## 4. 外界核查，2026-12-27 上海

[作者主页](https://people.maths.ox.ac.uk/greenbj/) 标注题单更新于 2026 年 1 月，[题单](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9)第 2 页脚注称 2025 年 12 月修订。第 9 页量词如上。本轮按题号、形式名、图名、Sidorenko、Abelian sum 等交叉检索题单、arXiv、Zenodo、GitHub、形式化和独立核验。需补记两项前轮文献记录遗漏的结果。

- G. H. Liu [封存版本 44746c0](https://github.com/GaryHaoyuLiu/green-12/blob/44746c01779e37bc6073c5ad88e73d5c6dc2fb18/research/green-verified-closeout.md)，12 月 16 日已有 [2/19 的提交](https://github.com/GaryHaoyuLiu/green-12/commit/539bc7d41a746ee9a28e26aa465e96f7d61000e8)。本轮读两份 Lean 4.30.0 包 Final19.lean、Final640.lean 中的 G12.green12_two_over_19 与 G12.green12_order_640，条件分别为 \(2N\le19s\) 与 \(N\le640\)。检查了题目重述和作者的公理记录，未独立重编。两个 [artifacts](https://github.com/GaryHaoyuLiu/green-12/tree/44746c01779e37bc6073c5ad88e73d5c6dc2fb18/artifacts) 包 green12-2of19.zip、green12-order640.zip 的 SHA-256 分别为 a7d4bc649ae9639ebc9d253deb5b59fb06cb57d246070ef933a2772ea8ae9d00、bb3e7e2445855b0b579aaeade6bd35d5c8957d976d181aca8b7bf056c40a11c6。
- A. R. Pullagurla [12 月 26 日 v1](https://zenodo.org/records/25652581) 定理 1 对均值一 \(0\le f\le39/4\)，推论 2 给出密度至少 \(4/39\)。定理 3 处理 \(N\le800,\ 39m<4N\) 的 \(m\)-正则等边二部图，合得推论 4 的全密度 \(N\le800\)。从 Zenodo API 读取原包，ZIP 的 SHA-256 为 4f3589e06ae8950d8f4f86826272ebb04cc14e07cc1d247b5ef751370df95ef3，原稿为 66a6ab345e1bf22367a13ce0091a93c8d87cae83fb1f5b6388a86eb3d3a8e58b。核对作者证书散列，未运行其计算机辅助证明，尚未同行评审。另见[较早版本的稀疏段](https://zenodo.org/records/25425806)。
- [Bimrose 的源码](https://github.com/MBimrose/formal-results/blob/0577eab82fab7e6120d87198b859469364e73a97/results/green-12-density-one-seventh/Solution.lean#L5336-L5346) 及 [Palomar 登记](https://data.palomar-registry.org/entries/PALOMAR-2026-12-25-000132-v1.json) 只覆盖 \(1/7\)。[12 月 26 日文献更新](https://github.com/MBimrose/formal-results/blob/506585aec624d987c78523326d4add79c9876760/results/green-12-density-one-seventh/LITERATURE.md) 已记录 Liu。 [Davis 等](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/) 汇集了四分之一与谱、低阶矩结果。核对了 [CI 记录](https://github.com/1337isnot1337/solved-conjectures/actions/runs/51615033210) 和 [议题 1414](https://github.com/1337isnot1337/solved-conjectures/issues/1414#issuecomment-8087320419)。
- Peng–Wu [25032663](https://zenodo.org/records/25032663)、[25018435](https://zenodo.org/records/25018435) 两条 1.0.0 的 TeX 与本项目前期检查相同。第一条含密度 \(5/13\) 等情形，第二条的反例针对更强的谱断言。Yi Yu 的 [24740272](https://zenodo.org/records/24740272)、[24894846](https://zenodo.org/records/24894846) 为 \(10/17\)、\(9/20\) 及相关充分条件。
- 对 GitHub 的 Green12.green_12 精确检索及声明检查中，[316820](https://github.com/lefttosolve2/open-math-agents/pull/316820) 保留低能量假设，[269660](https://github.com/lefttosolve2/open-math-agents/pull/269660) 与 [330519](https://github.com/lefttosolve2/open-math-agents/pull/330519) 为中间能量段，[289955](https://github.com/lefttosolve2/open-math-agents/pull/289955) 拆分密度，[308301](https://github.com/lefttosolve2/open-math-agents/pull/308301) 处理能量子题。[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/GreensOpenProblems/12.lean) 一般题仍有 sorry。[另一个阿贝尔 Cayley 反例](https://github.com/tomato414941/truth-mines/pull/873) 所涉为 35 点图。[平台撤题日志](https://github.com/conjectures-io/conjectures-tasks/blob/main/tiers/tier-1/RETIREMENTS.md) 未给出已解认定。

此次未确认覆盖全题的外部证明或反例，外界一般状态待核。不主张首证或外界最优。上述外部资料用于范围对照，均无需参与补篇的重建和计算检验。历史恢复部分覆盖。
