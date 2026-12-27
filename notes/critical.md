[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# 重复顶点计数的精确次项与 Green 第 12 题的单一密度检验

## 1. 范围和方向，2026-12-26（上海）

[Ben Green 第 12 题，第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9)，形式名 Green12.green_12。任取阶为 \(N\) 的有限阿贝尔群 \(G\) 和密度为 \(\alpha\) 的子集 \(A\)，记 \(X\) 为所有 \(x_i+y_j\in A\) 对 \(j=i,i+1,i+2\bmod5\) 同时成立的有序十元组数。允许重复，目标是 \(X\ge\alpha^{15}N^{10}\)。列号平移后令行 \(i\) 邻接列 \(i,i\pm1\)，图为十点 Möbius ladder \(H=K_{5,5}\setminus C_{10}\)。

令 \(s=|A|\)。空集平凡。下文 \(Y\) 只计 \(X\) 中至少两行同值或至少两列同值的赋值。行值等于列值本身不算重复，边和相同也不足以算入 \(Y\)。写
\[
 u=N^{-1/5},\qquad l=s/N^{3/5},\qquad
 a=2^{1/10},\quad b=2^{2/5}+2^{-1/10}=2.25254090\ldots .
\]

**定理一。** 下列三个界的最大值给出对所有群阶成立的充分条件
\[
 \boxed{\quad
 \alpha\le N^{-2/5}\max\{1,\ a+2^{2/5}u-\tfrac{13}4u^2,\ a+bu-8u^2\}
             \quad\Longrightarrow\quad X\ge\alpha^{15}N^{10}.\quad}           \tag{1}
\]
事实上只用 \(Y\) 即可。结合[稠密端的 \(1/13\) 稿](../ARCHIVE.md) (`A_POSITIVE_FOURIER_CORRECTION_TWO_CENTERED_ROW_TESTS_AND_GREEN_12_AT_ONE_THIRTEENTH.md`)和第 3 节的整数检验，群阶 \(N\le1222\) 时所有密度都通过。只用这组检验时，\(N=1223,s=94\) 是首个未通过的数值对，不能据此判断存在反例。

**定理二。** 在 \(l\) 属于任意固定的正实数紧区间时，对每一个群都有
\[
 \boxed{\quad
    \min_{A\subseteq G,\ |A|=s}\frac{Y}{Ns^5}
       =2+(20l^3+10l^8)u+O(u^2).\quad}                                    \tag{2}
\]
余项常数只依赖该区间。因目标除以 \(Ns^5\) 是 \(l^{10}\)，只计重复顶点时 (1) 的主项 \(a\) 和次项 \(b\) 都无法提高。对全部 \(X\) 没有给出这种上限。

**定理三。** 固定任意正数列 \(\rho_N\to0\)，满足 \(\log(1/\rho_N)=o(\log N)\)，如 \(\exp(-\sqrt{\log N})\)。原题等价于对充分大的 \(N\) 的每个 \(N\) 阶有限阿贝尔群，仅在
\[
              s=\left\lceil (a+\rho_N)N^{3/5}\right\rceil                    \tag{3}
\]
这个大小证明原题。还可把检验限制为每个固定非平凡有限阿贝尔群 \(B\) 的幂 \(B^{100h}\)，其中 \(h\) 在任一给定的无穷正整数子集中趋于无穷，起点可依赖于 \(B\)。这里要求逐项下界，若只要求计数比的下极限至少为一，整侧同值的赋值就已足够。第 5 节给出允许的定量误差。

**研究方向。** [上稿](../ARCHIVE.md) (`TWENTY_COLLISION_PATTERNS_AND_A_UNIFORM_SPARSE_DENSITY_BOUND_FOR_GREEN_12.md`)（SHA-256 为 20240c7f24b178a13719ddb66ce7ca2eca9871e76d4db172ef84031ad7ead9f2）数了四行相同和三行相同且两列相同的赋值及其转置。继续增加三行相同的模式在普通稀疏样本中通常只影响更小的项。漏掉的同阶贡献来自只有一对相邻行相同的赋值。固定一个列值和中间行后，两侧分别有相同的补全数。为控制交集，先排除少数列重合，再对一条差的重合数设上限。第 4 节用按群阶各素因子核验的秩界，说明为何处理完这一项之后应转向行列各自互异的赋值。

[固定常数归约](../ARCHIVE.md) (`FIFTH_CRITICAL_SUPPORT_EQUIVALENCE.md`)使用 \(l\to c>a\) 及大素数特征的低秩计算。[互异边和归约](../ARCHIVE.md) (`POLYNOMIAL_GAP_REDUCTION_TO_RAINBOW_COPIES_AT_CRITICAL_SIZE.md`)使用 \(c=2\) 和张量幂放大。这里让系数趋于 \(a\)，无需辅助群或控制二阶挠元。下文重新证明所用的计数和放大步骤。

**内外进度。** 一般情形尚无内部证明。本日作者题单与修订、预印本、Zenodo、GitHub 议题和未合并 PR、形式化及独立核验见[能量稿](../ARCHIVE.md) (`TWO_RECTANGLE_MARGINALS_AND_THE_ADDITIVE_ENERGY_EXPONENT_509_OVER_3815.md`)和上稿各自首节。本轮补查 Green12.green_12、十点 Möbius ladder、Sidorenko、稀疏计数与 Turán 问题。[Davis 等汇集页](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/)有四分之一密度及其他附加条件结果。[Bimrose 的 Lean 源码](https://github.com/MBimrose/formal-results/blob/0577eab82fab7e6120d87198b859469364e73a97/results/green-12-density-one-seventh/Solution.lean#L5260-L5310)有七分之一密度结果，本机未重编译。一般外部解答仍待核实。本文为内部稿，未形式化，待独立审阅。

## 2. 只用一个相邻行对

沿用上稿
\[
 r(t)=|A\cap(A-t)|,\quad R_j=\sum_{t\ne0}r(t)^j,\quad k=R_1=s(s-1),
 \quad P=s(s-1)(s-2),\quad m=k/(N-1).
\]
当 \(s=N\) 时原题直接成立。以下的有限加强取 \(2\le s<N,\ m\ge2\)。记
\[
 \begin{split}
 B_0&=2s^5+10kR_3+10R_2^2-10s^2R_2-40s^4-46s^3,\\
 H_2&=P+R_3-3R_2+2k,\qquad
 K=\frac{(3m-2)^2}{4(m-1)},\qquad W_* = Pm(m-1)-K H_2 .
 \end{split}
\]
有下列只需差值表示数的检验
\[
                     \boxed{\quad Y/N\ge B_0+\frac{10(W_*)_+^2}{s(N-s)} .\quad}     \tag{4}
\]
\(B_0\) 为上稿式 (3)，其证明只计了有一侧至少连续三点同值或至少四点同值的赋值。固定一行后其单位是实际个数除以 \(N\)，因为行加常数、列减同一常数不改变任何和。

**新计入的部分。** 取五行为
\[
              (0,0,i,c,j),\qquad c\ne0,\quad i,j\notin\{0,c\}.
\]
允许 \(i=j\)。写列值为 \(y_0,\ldots,y_4\)，另要求
\[
 z=y_3\notin A,\quad y_1\ne y_2,\quad y_0\ne y_1 .
\]
必有 \(z+c,z+i,z+j\in A\)，其余四列的值均在 \(A\)。行侧恰有一对相邻点同值，列侧只可能有 \(y_4=y_0\) 这一对相邻点同值。故与旧计数互斥。五种旋转互斥，另有五种转置也互斥。若与转置重叠，转置的同值列对只能为 \(4,0\)。按同一规则，行侧唯一允许的相邻同值对就只能是 \(3,4\)，与 \(0,1\) 矛盾。

置 \(h(i,c)=|\{v:v,v+i,v+c\in A\}|\)。给定 \(c,z\)，先选 \(y_2\) 有 \(h(i,c)\) 种，再选 \(y_1\) 至少有 \(r(i)-1\) 种。另一侧选 \(y_4\) 有 \(h(j,c)\) 种，选 \(y_0\) 需避开已选定的 \(y_1\)，至少有 \(r(j)-1\) 种。若相应 \(h\) 为零则贡献为零。所以单个放置至少给
\[
 \sum_{c,z} W_{cz}^2,\qquad
 W_{cz}=\sum_{\substack{i\ne0,c\\ z+i\in A}} h(i,c)(r(i)-1).
\]
外和限制 \(z\notin A,\ z+c\in A\)，共 \(s(N-s)\) 对。令 \(\sum'\) 表 \(i,c\) 非零且互异。先计 \(z\) 得
\[
 W:=\sum W_{cz}=\sum' h(i,c)(r(i)-1)(r(i-c)-h(i,c)).
\]
复制 \(v\) 后按两个起点的差分组得到
\[
               \sum' h(i,c)^2=\sum_t r(t)(r(t)-1)(r(t)-2)=H_2.              \tag{5}
\]

**截断。** 先把 \(r(i)-1\) 换成它与 \(K\) 的较小者，只会降低计数。被扣的平方和至多 \(K H_2\)。其余部分按 \(h(i,c)/P\) 抽样，相当于从 \(A\) 中均匀抽三个互异的有序点 \(v,v+i,v+c\)。两条差 \(i,i-c\) 各自有分布 \(r(t)/k\)（\(t\ne0\)）。于是令 \(x=r(i),y=r(i-c)\)，有 \(\mathbb E(1/x),\mathbb E(1/y)\le1/m\)。

对任意 \(x\ge1,y>0\)，有
\[
 \min(x-1,K)y\ \ge\
        3m^2-2m-\frac{m^3}{x}-\frac{m^2(m-1)}{y}.                           \tag{6}
\]
含 \(K\) 的分支直接用 \(Ky+m^2(m-1)/y\ge 3m^2-2m\)。另一分支令 \(X'=x/m,\ h'=1/m\le1/2\)，对 \(y\) 取极小只须证
\[
  2\sqrt{(X'-h')(1-h')}\ge3-2h'-1/X'.
\]
右端正时，平方作差再乘 \(X'^2\) 恰为
\((X'-1)^2[4(1-h')X'-1]\ge0\)，因 \(X'>(3-2h')^{-1}\)。故取期望后至少为 \(m(m-1)\)，即 \(W\ge W_*\)。对 \(W_{cz}\) 用 Cauchy 得 (4)。

## 3. 不带差值条件的推论

若 \(u\ge1/5\)，由 \(1/a<(8-13/4)/5\)，(1) 中第三个界不超过第二个。由上稿只需处理
\[
             0<u\le1/5,\qquad 1<l\le L(u)=a+bu-8u^2<5/4 .
\]
令 \(v=s^2/N=l^2/u,\ U=R_3/s^3\)。此时 \(v(1-1/s)\le m\le v,\ m\ge2\)。有 \(K\le9m/4\) 且 \(H_2\le P+R_3\)，因 \(R_2\ge k\)。用 \(Pm^2\ge s^3 v^2(1-5/s)\) 而 \(Pm\le s^3 v\)，得
\[
 W_*\ge s^3v^2\left(1-\frac5s-\frac{13}{4v}-\frac{9U}{4v}\right).
\]
利用 \((1-t)_+^2\ge1-2t\) 和 \(s(N-s)\le sN\)，(4) 中新增项除以 \(s^5\) 后至少为
\[
              10l^8u-100l^7u^4-65l^6u^2-45l^6u^2 U.                        \tag{7}
\]
最后一项与 \(B_0/s^5\) 合并后，\(U\) 的系数为 \(10(1-1/s)-45l^6u^2\)，由 \(l<5/4,\ u\le1/5\) 为正。这是无需另设三次矩条件的原因。

如上稿第 3 节，由 Jensen，\(R_2\ge s^4(1-1/s)^2/N\ge s^2/2\)，
\(U\ge l^3u(1-1/s)^3\)。代入合并后的正系数项，对 \(R_2^2-s^2R_2\) 用单调性，得
\[
 \begin{split}
 \frac{Y}{Ns^5}\ \ge\ &
  2+20l^3u-10lu^2-40u^3-46u^6-80l^2u^4\\
 &+10l^8u-65l^6u^2-100l^7u^4-45l^9u^3 .                                  \tag{8}
 \end{split}
\]
其中用 \((1-1/s)^4\ge1-4/s\)，且 \(1/s=u^3/l\)。在任意 \(l\) 的正实紧区间，充分大时同一估计仍成立，第一行的 \(-40u^3-46u^6\) 在 \(l<1\) 时保留为 \(-40u^3/l-46u^6/l^2\)。由此得 (2) 的下界。

将 (8) 右端减 \(l^{10}\) 记为 \(F(u,l)\)。在所需区间
\[
 F_{ll}\le680l^6u-1950l^4u^2-90l^8<0
\]
由 \(680^2<4\cdot1950\cdot90\)。只需检查 \(l=1,L(u)\)。\(F(u,1)\) 关于 \(u\) 为凹函数，两端为正。\(F(u,L(u))\) 的常数项和一次项为零，其余除以 \(u^2\) 后得到十八次多项式。程序用 \(a^{10}=2,\ b=a^4+a^9/2\)，在 \(0\le u\le1/5\) 验证全部十八次 Bernstein 系数为正。具体说，若除后的多项式为 \(\sum c_j u^j\)，则第 \(i\) 个系数为
\(\sum_{j\le i}c_j 5^{-j}\binom ij/\binom{18}j\)。这是以 \(5u\) 为参数的二项分布概率为基的展开。先在 \(\mathbb Q[a]\) 下约化，再用有理端点按各项符号向下取界。因此 (1) 成立。

**小阶检验。** 由上稿已覆盖 \(N\le1105\)。在 \(1106\le N\le1222\) 只需考虑 \(s^5>N^3,\ 13s<N\)。写 \(k=(N-1)h+d,\ 0\le d<N-1\)，由整数凸性 \(R_j\ge r_j=(N-1-d)h^j+d(h+1)^j\)。固定 \(R_3\)，(4) 的右端关于 \(R_2\ge r_2\ge s^2/2\) 非减。若 \(B_0(r_2,r_3)\) 还不足，验
\[
 m\ge2,\qquad 2K\big(Pm(m-1)-K(P+r_3-3r_2+2k)\big)_+\le s(N-s)k .
\]
后一个条件保证在 \(R_2=r_2\) 时 (4) 的右端对 \(R_3\ge r_3\) 非减，因导数在左端非负且函数凸。故可代入两种整数下界。程序逐个验算，新增通过 265 个群阶和集合大小的组合，随后 \(N=1223,s=94\) 时这个下界不够。

## 4. 上界与重复顶点方法的限制

这一节只需计算固定大小的均匀随机集合的期望。下面的秩估计也将用于第 5 节的非均匀母集。十五条边的向量为 \(e_i+e_{5+j}\)，以十个变量的和读出群元素。对一份赋值，把各条边按读到的群元素是否相等分成 \(15-d\) 类，称为其精确划分。取所有同类边向量之差作矩阵的行，令 \(r_p\) 为在 \(\mathbb F_p\) 上的秩，\(r=\min_{p\mid N}r_p\)。任一给定划分对应的赋值数至多
\[
                                 N^{10-r}.                                  \tag{9}
\]
事实上在每个 \(p\) 主分量上，取非零模 \(p\) 的 \(r_p\) 阶子式，它在该分量上可逆。因而给定其余变量，这 \(r_p\) 个变量至多一种选择。各分量相乘得 (9)。

图连通，边向量的秩在任意特征均为九。取达到 \(r\) 的特征，把这些向量模掉差空间。像空间维数为 \(9-r\)，不同向量数至多 \(15-d\)，故 \(d\le6+r\)。实际划分可以比模 \(p\) 后的合并结果更细。下表列出所有由边差生成的低秩空间中，十五减去不同像数的最大值及达到最大值的空间数。只有 \(r=1\) 的最后一列计数另按是否涉及同侧顶点等式区分。

|秩|最大合并数|特征二的空间数|其他特征的空间数|其中秩一同侧顶点等式|
|---|---|---|---|---|
|1|2|15|10|10|
|2|4|120|60| |
|3|7|20|20| |

第 6 节从零空间开始逐次加入一个独立边差，按行最简形去重，直接检查 \(p=2,3,5,7,11,13,101\)。秩至多三时，基的独立性、不同空间判别和边差成员判别只需至多四阶子式。每个边差的欧氏范数至多二，由 Hadamard 界子式的绝对值至多十六。因此 \(101\) 的计算覆盖全部 \(p>16\)。

若 \(r=1,d=2\) 且有重复顶点，该侧的一对相等顶点有共同邻点，故空间包含一个纯顶点差。合并两对边要求有两个共同邻点，所以是相邻行对或相邻列对，共十种。若 \(r=3,d=7\)，二十个空间已被上稿的二十个放置用尽。具体地，四行合一时只剩五个与共同行相接的边和加三条单边。连续三行合一且互补位置的两列合一时，只剩八条不同边。取行 \(0,1,2\) 合一，列 \(3,4\) 合一，各列块 \(0,1,2,\{3,4\}\) 分别给 \(2,1,2,3\) 条边。这些等式均来自同侧顶点共同邻点处的边差。连同转置都给不同的三维空间。达到最大合并数时实际划分必须等于该模 \(p\) 划分。

若 \(r=4,d=10\)，五个像向量线性无关。对每一类，存在模 \(p\) 赋值使该类取一，其余全零。删去此类边必使图断开，否则其余零和迫使所有行相同、所有列等于该行值的相反数。枚举顶点割可知至多三条边的割都恰为一个顶点的三星。五类共十五条边，故每类均为三星。五个中心形成独立顶点覆盖，只能是连通二部图的一整侧。这样只剩两种整侧全同划分。

现取均匀随机的 \(s\) 元子集。一份赋值通过十五个条件的概率为 \((s)_{15-d}/(N)_{15-d}\le(s/N)^{15-d}\)，这里括号指下降阶乘。按 (9)，以 \(Ns^5\) 为单位，每个划分至多贡献
\[
                            l^{10-d} N^{-r+2d/5}.
\]
除整侧全同外，含重复顶点且贡献可能大于 \(O(u^2)\) 的只有前述十个秩一划分和二十个秩三划分。因为 \(r=2\) 时 \(d\le4\)，\(r=4\) 的其余项 \(d\le9\)，\(r\ge5\) 时用 \(d\le6+r\) 即可。固定图只有常数个划分，故
\[
              \mathbb E\,Y/(Ns^5)\le 2+10l^8u+20l^3u+O(u^2).
\]
合并 (8) 即得 (2)。在 \(l=a+\gamma u+O(u^2)\) 处，\(l^{10}=2+10a^9\gamma u+O(u^2)\)。与 (2) 的次项比较，临界 \(\gamma\) 为 \(2a^{-6}+a^{-1}=b\)。故任何严格大于 \(b\) 的次项都无法只靠 \(Y\) 普遍保证，即使把 \(s\) 取整也一样。

## 5. 原题等价于趋近临界常数的单一大小检验

令 \(\rho_N\) 如定理三。事实上可以将 (3) 上的要求放宽为
\[
                            X/(Ns^5)\ge 2+\rho_N.                            \tag{10}
\]
若原题成立，\(X/(Ns^5)\ge l^{10}\ge(a+\rho_N)^{10}\ge2+10a^9\rho_N\)，所以逐项原题和 (10) 都成立。

反设有一个 \(n\) 阶群 \(B\) 中的非空集合 \(A_0\) 反例，令 \(\alpha_0=|A_0|/n\)，
\(z=X(A_0)/(n^{10}\alpha_0^{15})<1\)。显然 \(n>1\)。取
\[
 G=B^{100h},\quad N=n^{100h},\qquad
 D=A_0^h\times B^{99h},\quad \beta=|D|/N=\alpha_0^h\ge N^{-1/100}.
\]
独立坐标给 \(X(D)=N^{10}\beta^{15}z^h\)。从 \(D\) 中均匀无放回地取 (3) 的 \(s\) 个点组成 \(A\)。因 \(|D|\ge N^{99/100}\)，充分大时总能这样取。分三部分估计 \(X(A)\)。

* 至少有一整侧全同的贡献对每个 \(A\) 都恰为 \(2Ns^5-Ns\)。
* 边和互异时，只需考虑全部和都在 \(D\) 内的赋值。每个赋值的包含概率至多 \((s/|D|)^{15}\)，故这部分期望至多 \(Ns^5 l^{10}z^h\)。
* 剩下的赋值至少有两条边的和相同，且没有整侧全同。这包括行列各自互异但边和有重复的情况。对每个精确划分仍用 (9)，相应的抽样概率至多 \((s/|D|)^{15-d}\)。相较第 4 节，代价因子至多 \(\beta^{-15}\le N^{15/100}\)。此时 \(r\ge1\)，由秩表和秩四的分类一律有 \(5r-2d\ge1\)，包括特征二额外的秩一模式。因此总期望除以 \(Ns^5\) 后至多 \(O(N^{-1/20})\)。

于是
\[
 \mathbb E\frac{X(A)}{Ns^5}\le 2+l^{10}z^h+O(N^{-1/20})
                              =2+o(\rho_N).
\]
这里 \(z^h\) 对 \(N\) 以固定负幂衰减，幂次允许依赖反例。对所有充分大的 \(h\) 均存在一个集合不通过 (10)，这也排除了限制到任意指定无穷子序列时的 (10)。定理三得证。

**结论的边界。** 这个证明没有给出 (10)。它说明把可保证的 \(s/N^{3/5}\) 从 \(a+O(N^{-1/5})\) 提到例如 \(a+\exp(-\sqrt{\log N})\) 就足以证明一般原题。第 4 节同时表明，单计有重复顶点的赋值不能完成这一步。下一步需要控制两侧各自互异的赋值，或者证明这部分很小会迫使 \(Y\) 远大于其最小值。

## 6. 有限重放

程序用有理数检查第 3 节的区间证书和整数检验。另在一至八阶循环群和四、八阶异或群的全部 772 个非空集合上，固定行零，枚举其余四行。用列标签注入计数扣去两侧都互异的赋值，直接得到 \(Y/N\)。另行计算新放置、平方和、(5) 和截断下界。最后验证小割和第 4 节的秩表。程序中的求秩方法与固定常数归约稿同为逐层行消元，本次覆盖七种特征。渐近存在性和归约依赖上述解析证明。

~~~python
from math import comb
from fractions import Fraction as Q
from itertools import product

# A polynomial in u with coefficients in Q[a], a^10=2.
def mul(P,R):
    out={}
    for (i,j),v in P.items():
        for (k,l),w in R.items():
            h,m=divmod(j+l,10)
            t=(i+k,m)
            out[t]=out.get(t,0)+v*w*2**h
    return out
one={(0,0):Q(1)}
L={(0,1):Q(1),(1,4):Q(1),(1,9):Q(1,2),(2,0):Q(-8)}
powers=[one]
for j in range(10):powers.append(mul(powers[-1],L))
poly={}
for c,d,j in [(2,0,0),(20,1,3),(-10,2,1),(-40,3,0),(-46,6,0),(-80,4,2),(10,1,8),(-65,2,6),(-100,4,7),(-45,3,9),(-1,0,10)]:
    for (k,m),v in powers[j].items():
        key=(k+d,m)
        poly[key]=poly.get(key,0)+c*v
assert all(v==0 for (k,m),v in poly.items() if k<2)
lo=Q(107177346253629,10**14)
hi=lo+Q(1,10**14)
assert lo**10<2<hi**10
w=Q(1,5)
assert 1/lo<(8-Q(13,4))*w
assert hi+(hi**4+1/lo)**2/32<Q(5,4)
assert 10*(1-w**3)>45*Q(5,4)**6*w**2
assert 680**2<4*1950*90
assert 1+30*w-75*w**2-85*w**3-180*w**4-46*w**6>0
low=[]
for i in range(19):
    b=[Q(0)]*10
    for (k,m),v in poly.items():
        if 2<=k<=i+2:
            b[m]+=v*w**(k-2)*Q(comb(i,k-2),comb(18,k-2))
    low.append(sum(v*(lo if v>=0 else hi)**m for m,v in enumerate(b)))
assert min(low)>0
print('Bernstein lower bound times 1000, rounded down',int(min(low)*1000))

def integer_sizes():
    used=0
    for n in range(1106,1224):
        for s in range(1,(n-1)//13+1):
            if s**5<=n**3:continue
            k=s*(s-1)
            h,r=divmod(k,n-1)
            r2=(n-1-r)*h**2+r*(h+1)**2
            r3=(n-1-r)*h**3+r*(h+1)**3
            base=2*s**5+10*(s*s-s)*r3+10*r2**2-10*s*s*r2-40*s**4-46*s**3
            assert 2*r2>=s*s
            if base*n**6>=s**15:continue
            m=Q(k,n-1)
            assert m>=2
            K=(3*m-2)**2/(4*(m-1))
            P=k*(s-2)
            a=P*m*(m-1)-K*(P+r3-3*r2+2*k)
            assert 2*K*max(0,a)<=s*(n-s)*k
            lb=base+10*max(0,a)**2/(s*(n-s))
            if lb*n**6<s**15:return used,n,s
            used+=1
assert integer_sizes()==(265,1223,94)
print('size checks',265,'first inconclusive pair',1223,94)
from functools import lru_cache

def test_group(n,xor):
    G=range(n)
    def plus(i,j):return i^j if xor else (i+j)%n
    def minus(i,j):return i^j if xor else (i-j)%n
    pop=[bin(i).count('1') for i in range(1<<n)]
    @lru_cache(maxsize=8192)
    def inj(sets):
        if not sets:return 1
        if not sets[0]:return 0
        t=sets[0]
        ret=0
        while t:
            a=t&-t
            ret+=inj(tuple(b&~a for b in sets[1:]))
            t-=a
        return ret
    used=0
    for mask in range(1,1<<n):
        used+=1
        s=pop[mask]
        good=[sum(1<<v for v in G if (mask>>plus(v,t))&1) for t in G]
        r=[pop[j&mask] for j in good]
        r2=sum(v*v for v in r[1:])
        r3=sum(v**3 for v in r[1:])
        P=s*(s-1)*(s-2)
        B=2*s**5+10*s*(s-1)*r3+10*r2*r2-10*s*s*r2-40*s**4-46*s**3
        Y=added=0
        for b,c,d,e in product(G,repeat=4):
            v0,v1,v2,v3,v4=good[b],good[c],good[d],good[e],mask
            y0=v3&v4&v0
            y1=v4&v0&v1
            y2=v0&v1&v2
            y3=v1&v2&v3
            y4=v2&v3&v4
            cnt=pop[y0]*pop[y1]*pop[y2]*pop[y3]*pop[y4]
            if not cnt:continue
            if len({0,b,c,d,e})==5:cnt-=inj(tuple(sorted([y0,y1,y2,y3,y4])))
            Y+=cnt
            if b==0 and c and d and e and c!=d and d!=e:
                for t in G:
                    if y1>>t&1:
                        added+=pop[y0&~(1<<t)]*pop[y2&~(1<<t)]*pop[y3&~mask]*pop[y4]
        assert Y>=B+10*added
        Wsum=Wsq=check0=H=0
        for c in range(1,n):
            row=[]
            for b in range(1,n):
                if b==c:continue
                h=pop[mask&good[b]&good[c]]
                H+=h*h
                check0+=h*(r[b]-1)*(r[minus(b,c)]-h)
                row.append((b,h*(r[b]-1)))
            for z in G:
                if (mask>>z)&1 or not ((good[c]>>z)&1):continue
                w=sum(k for b,k in row if (good[b]>>z)&1)
                Wsum+=w
                Wsq+=w*w
        assert H==P+r3-3*r2+2*s*(s-1)
        assert Wsum==check0 and added>=Wsq and Wsq*s*(n-s)>=Wsum**2
        if 2<=s<n:
            m=Q(s*(s-1),n-1)
            if m>=2:
                K=(3*m-2)**2/(4*(m-1))
                assert Wsum>=P*m*(m-1)-K*H
    return used

tested=sum(test_group(n,False) for n in range(1,9))+sum(test_group(n,True) for n in (4,8))
print('finite sets',tested)
assert tested==772

from itertools import combinations

edges=[(i,5+(i+j)%5) for i in range(5) for j in (-1,0,1)]
def small_cuts():
    for size in range(1,6):
        for cut in combinations(range(10),size):
            b=sum((i in cut)!=(j in cut) for i,j in edges)
            assert b>=3 and (b>3 or size==1)
small_cuts()

def rank_check(p):
    points=[tuple(int(j in edge) for j in range(10)) for edge in edges]
    def reduce_mod(v,base):
        for a,w in base:
            if v[a]:
                scale=v[a]
                v=tuple((x-scale*y)%p for x,y in zip(v,w))
        return v
    def normal(v):
        for i,a in enumerate(v):
            if a:
                inv=pow(a,p-2,p)
                return i,tuple(x*inv%p for x in v)
        return None
    differences={normal(tuple((a-b)%p for a,b in zip(x,y)))[1]
                 for x,y in combinations(points,2)}
    level={()}
    data=[]
    for r in range(1,4):
        after=set()
        for basis in level:
            for w in differences:
                line=normal(reduce_mod(w,basis))
                if line is None:continue
                old=[(j,reduce_mod(v,[line])) for j,v in basis]
                after.add(tuple(sorted(old+[line])))
        level=after
        best=cnt=pure=0
        for basis in level:
            b=15-len({reduce_mod(x,basis) for x in points})
            if b>best:best,cnt,pure=b,0,0
            if b==best:
                cnt+=1
                if r==1 and sum(a!=0 for a in basis[0][1])==2:pure+=1
        data.append((len(level),best,cnt))
        if r==1:assert pure==10
    assert [e[1] for e in data]==[2,4,7]
    assert [e[2] for e in data]==([15,120,20] if p==2 else [10,60,20])
    return data
for p in (2,3,5,7,11,13,101):
    print('rank',p,rank_check(p),flush=True)
~~~
