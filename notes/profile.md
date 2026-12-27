[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# Green 第 12 题的平移重合与能量指数 1/11

2026-12-27 上海。[中文论文](../papers/Green12-profile-zh.pdf) · [English manuscript](../papers/Green12-profile-en.pdf) · [独立 LaTeX 源码与核验](../papers/Green12-profile-sources.zip)。两版各 19 页，内部研究稿，未署名、未投稿，解析证明尚待独立审查。

## 1. 原题、外部状态与路线选择

[Ben Green 题单第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9) Problem 12，形式名 Green12.green_12。对所有有限阿贝尔群 \(G\) 及密度为 \(\alpha\) 的任意子集 \(A\)，计有序十元组满足 \(x_i+y_j\in A\) 对 \(j=i,i+1,i+2\bmod 5\) 同时成立，允许重复。目标 \(|G|^{10}\alpha^{15}\)。非空时计数比记为 \(T(A)\)，空集平凡。平移列号后图为十点 Möbius ladder，\(H=K_{5,5}\setminus C_{10}\)。一般非负权的十五边乘积平均记作 \(\mathcal T\)。

同日原题版本、作者修订、arXiv、Zenodo、GitHub 未合并 PR 和议题、形式化及独立核验详见[群阶稿第 4 节](order.md)与[单循环稿第 6 节](latin.md)。[Liu 源码](https://github.com/GaryHaoyuLiu/green-12/tree/44746c01779e37bc6073c5ad88e73d5c6dc2fb18)涉及 \(2/19\) 及 640 阶，[Pullagurla v1](https://zenodo.org/records/25652581) 报告 \(4/39\) 及 800 阶，未独立重编、重验。尚未核实一般证明或反例，外界一般状态待核。本轮重新读过题单第 9 页，又以题号、图名和 Sidorenko 检索，核对 [Davis 等的部分结果](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/)。本次网页工具未能重新打开 Pullagurla 的 Zenodo 原记录，所述版本与范围以当日已存核查为准。平台撤题本身不说明是否已解。内部一般界仍为密度至少 \(1/14\)，以及群阶至多 2338 的全部密度。本文没有改动这两个数值。


[三角形迹稿](trace.md)（SHA-256 为 578c04e13469ab2bf44ed901b8c84a5c9a0d68d31dd09d4584c95aacf5bf880a）给出了两条标记边的联合积分，但将测试函数的范数平方按能量统一放大。前稿末尾提出的问题是怎样看清哪些公共平移真的会产生两条标记差。相比继续改动迹界的常数，本轮优先计算范数、交集内部点对与两条边的联合权，比较标准是能否改变能量幂次并证明两版有限判据确有差别。单独优化前稿系数 2 无法改变相应幂次。条件互信息路线目前未给出更低的一般能量指数。

## 2. 可直接检查的有限结论

取均匀概率，设 \(V=N/|A|,\ f=V1_A,\ C(t)=\int f(x)f(x+t)dx,\ y=\int C^2,\ w=C/y,\ d\sigma=C^2dt/y\)。定义
\[
 \Phi=\int(C*C)(t)d\sigma(t),\qquad H_s=(y/\int C^{2-s})^{1/s}.
\]
卷积按均匀概率。恒有 \(1\le\Phi\le y\)，且 \(\Phi=y\) 当且仅当 \(A\) 是子群陪集。第 13 节从有权等值层取直积，给出对任意非负偶权的有限不等式。第 14 节对每个非空集合证明
\[
     \sqrt{T\Phi}\,m_3(G) H_{3/14}^3\ge y^{17/2},
     \qquad T^{3/2}V\Phi H_{3/14}^6\ge y^{17},
     \qquad m_3(S)=\int_S C^3 .
\]
所以若至少 \(m>0\) 比例的能量来自 \(C\le By\) 的位移，\(y^{11}m^{28}\ge V\Phi B^6\) 即可保证 \(T\ge1\)。当 \(B,1/m,\Phi\) 一致有界时给出 \(V^{1/11}\) 量级门槛，无需假设群阶趋于无穷。第 15 节允许 \(3/14\le s\le2/9\)，得 \(T^{3/2}VD_sH_s^6\ge y^{16}\)，其中 \(0<D_s\le1,\ D_{3/14}=\Phi/y\)，且 \(y\le H_s\le H_{3/14}\)。右端点即使舍去 \(D_s\)，对每个非陪集仍严格改进前稿的指定矩下界。

第 14、15 节消去 \(m_3(G)\) 以及第 19 节对子空间的比较使用 \(m_3(G)^4\le TV^2\)，按[固定一行稿](../ARCHIVE.md) (`PINNING_ONE_ROW_FOR_A_SHARP_THIRD_MOMENT_BOUND_AND_DISTINCT_CUBES_AT_ALL_GROUP_ORDERS.md`)在第 14 节重列集合版证明。唯一外部定理是 [Sidorenko 1993 年论文](https://www.academia.edu/115039731/A_correlation_inequality_for_bipartite_graphs) 的一侧至多四点情形，本轮核对了 [Conlon 与 Lee 引言第 2 页](https://www.its.caltech.edu/~dconlon/Holder.pdf#page=2)。第 2、3、13 节定理不依赖此外部定理。

## 3. 重复赋值与两条标记边

取 \(d\mu=f\,dx,\ p=b-x,\ j=z-x,\ W=w(j-p)\)，并定义
\[
 \mathcal C_D(I)=\int_{j,j-p\in I}w(j)W^2\left(\int_D f(x+h)f(b+h)f(z+h)dh\right)d\mu^3 .
\]
第 10 节证明，若 \(I\subset\{w\le B\}\) 对称，可在范数积分中把两个位移都限于 \(w\le5B\)。当未标记的第三条差过大时，直接用逆矩中的平方根比值支付。无例外位移时两个测试变量都可直接限制在 \(I\)。第 11 节将联合积分写为按 \(h\) 混合的两个条件矩的乘积平均。若 \(\mu_h\) 为 \(A\cap(A-h)\) 上的均匀概率，得到
\[
 \mathcal C_D(I)\le B^3\int_D C(h)^3\,\Pr_{\mu_h^2}(z-x\in I)dh.
\]
这允许三次矩很高的公共平移，只要它的交集内部几乎没有标记差。

固定含零的 \(l\) 个例外位移，余下记为 \(D\)。当 \(V\to\infty\)，若有对称集 \(I\) 满足 \(\sigma(I)\to1,\ \sqrt\Phi\,\mathcal C_D(I)=o(y^{11/2})\)，则
\[
 y\ge c(V\Phi)^{1/11}\quad\Longrightarrow\quad
 \liminf T\ge 6c^{22/3}/(4^{2/3}l^{4/3}).
\]
当 \(l=1\) 时可取 \(c=0.889\) 保证最终 \(T>1\)。这是带条件的能量结论。只用能量的内部渐近充分条件仍为 [三类位移稿](shifts.md) 的 \(y\ge0.608 V^{8/67}\)。

## 4. 分离例、核验和限制

第 16 至 19 节取 \(q=2^{4n},\ N=32q^{55/2},\ V\sim2.84q^{11}\)。在二元向量空间中取三维二次映射的图的原像，混入小质量子空间，再独立抽点。此时 \(y\sim q,\ \Phi\to2,\ m_3(G\setminus\{0\})\sim q^{11/2}/4\)，但标记后的联合积分为 \(O(q^3)\)。保留第 12 节极小化前的两项得到下极限至少 \(0.0651048710\ldots+0.9757979934\ldots>1.0409\)。前稿的两条有限判据即使保留联合积分也不通过。该例只区分所列判据。单独限制到子空间可证 \(T\gtrsim q^{91/4}\)，因此实际计数远高于两项之和。

已重新校验上稿 461 份输入并重建中英文 PDF。新程序检查 1284 个集合输入、824 项行列限制、12377 项迹、3852 项位移分拆、37131 项联合积分、60822 项有限界、6420 项加权直积式、3852 项变参数界和四元域上的 4096 个位移。另加的模 13 六点区间触发了 6 项第三条边超过 \(5B\) 的分支。原计数和四次方界用整数与分数，其余数值检查用浮点容差。有限计算不能证明解析论证。程序没有模拟渐近随机抽样，构造依赖正文的概率证明。文件、散列、命令、版本和重建输出见[恢复清单](../ARCHIVE.md) (`RECOVERY.json`)。项目历史恢复仍为部分覆盖。

一般问题未解决。一个仍可直接推进的缺口是 \(H_s/y\) 与 \(\Phi\) 同时很大的情形。第 2 节的平移平方差恒等式可用来考察大重合位移对 \(C\) 的近似周期性，再同第 11 节交集内部的标记概率比较。若两者能迫使某个子群陪集内有足够质量，则可尝试第 19 节的局部下界。本文尚未证明这种逆向结论。
