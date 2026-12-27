[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# Green 第 12 题的全密度指数 77/5 与额外三点见证的极限

## 1. 结论和范围，2026-12-26（上海）

[Ben Green 第 12 题，第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9)，形式名 Green12.green_12。给任意阶为 \(N\) 的有限阿贝尔群 \(G\) 及任意密度 \(\alpha\) 的集合 \(A\)，问是否至少有 \(N^{10}\alpha^{15}\) 个有序十元组使 \(x_i+y_j\in A\) 对全部 \(i\bmod5,\ j=i,i+1,i+2\bmod5\) 同时成立。允许重复。列号平移一格后取 \(j=i,i\pm1\)，图 \(H=K_{5,5}\setminus C_{10}\) 为十点 Möbius ladder。

记 \(X\) 为合格数。空集平凡，以下集合结论用 \(\alpha>0\)。置
\[
 T=X/(N^{10}\alpha^{15}),\qquad
 h(p)=-p\log p-(1-p)\log((1-p)/2),\quad h_0=h(4/5),\quad b_*=13/5 .
\]
对数均为自然对数。下列不含其他条件。
\[
 \boxed{\quad X\ \ge\ N^{10}\alpha^{77/5},\qquad
           T\ \ge\ N^{-2/13} .\quad}                                      \tag{1}
\]
还有统一的渐近加强
\[
 \begin{split}
 T&\ge(e^{h_0}-o(1))\alpha^{2/5} &&(\alpha\to0),\\
 T&\ge(e^{h(10/13)}-o(1))N^{-2/13} &&(N\to\infty).
 \end{split}                                                              \tag{2}
\]
(1) 第一条对任意有限概率空间之间均值为 \(\alpha\) 的核 \(0\le F\le1\) 也成立，即 \(t_H(F)\ge\alpha^{77/5}\)。这里 \(t_H\) 是以各侧独立顶点的原概率计算的十五个核值的乘积平均。

对任意给定的和分布 \(\mu\)，记 \(L_\mu=\log N-\mathsf H(\mu)\)，\(D_H(\mu)\) 是使每条边和的边缘都是 \(\mu\) 的十点联合律相对于均匀乘积律的最小相对熵。则
\[
 \begin{split}
 D_H(\mu)&\le\min\{(77/5)L_\mu,\,15L_\mu+(2/13)\log N\},\\
 D_H(\mu)&\le15L_\mu+(2/13)\log N-h(10/13)+o(1),\\
 \rho(G):=\sup_{\mu\ne U_G}\frac{D_H(\mu)}{L_\mu}
   &\le \frac{77}{5}-\frac{b_*h_0}{\log N-(\log8)/5}
                                  +O((\log N)^{-3}) .                      \tag{3}
 \end{split}
\]
后两行令 \(N\to\infty\)，误差统一。对非负均值一的函数 \(f\)，取 \(\mu=fU_G\)，有 \(\log T_H(f)\ge15L_\mu-D_H(\mu)\)，这是在指定边缘的联合律上用对数 Jensen 不等式。对集合用 \(f=1_A/\alpha\)。原题要求 \(T\ge1\)，本稿仍存在指数损失。

**方向判断。** [上稿](../ARCHIVE.md) (`ASYMMETRIC_THREE_NEIGHBOUR_LAWS_AND_TWO_COLUMN_CLASSES_FOR_GREEN_12.md`) 的非对称三邻点律可迫使特定列分组。其 399 份输入均按清单校验，两份补篇由源包逐字节复现。要判断能否靠选择更好的联合律推进一般问题，本稿先问所有这类抽样共同强制了哪些事件。对一个合格赋值，若某三个列位置不是任何原行的邻集，却存在某个群元素能同时连到这三列，或行列交换后出现同样情况，称有**额外三点见证**，事件记为 \(\mathcal W\)。这个元素可与已有的顶点相同。每侧恰有五组三元组可选。记 \(T_{\mathcal W}\) 为只计此事件的归一化计数。

(1)、(2) 中的集合下界对 \(T_{\mathcal W}\) 本身都成立。第 6 节却给出一族 \(T\to1\) 的集合，其中 \(T_{\mathcal W}\sim12 N^{-2/13}\)，同时 \(\alpha\sim N^{-5/13}\)。故在只计这个事件的前提下，(1) 的两个指数均已最优。这里没有证明原图的指数最优。第 7 节在相同模型上构造精确边缘，证实无需付出上述幂次代价。

**与前稿的关系。** 第 2 节将[四行熵稿](../ARCHIVE.md) (`A_FOUR_ROW_ENTROPY_PATH_THE_81_OVER_5_DENSITY_BOUND_AND_TWO_LARGE_SHIFTS.md`)式 (1) 中的 \(4d_3-2L\) 和[原图复制稿](../ARCHIVE.md) (`TWO_CONDITIONAL_COPIES_ON_THE_FIFTEEN_EDGES_AND_THE_31_OVER_2_DENSITY_BOUND.md`)式 (2) 合用。原图复制稿通过补一条边得到 \(31/2\)。[固定一行稿](../ARCHIVE.md) (`ONE_FIXED_ROW_TWO_DIAGONALS_AND_THE_SECOND_TERM_IN_THE_ENTROPY_EXPONENT.md`)式 (1) 中的群阶损失为 \(4/21\)。本稿用中心点的两个额外邻居代替单条补边，并通过条件重抽识别中心点在哪一侧。没有改变[双语主稿](../papers/Green12-zh.pdf)中仅要求密度至少 \(1/14\) 或群阶至多 2268 就精确成立的范围。

**内外核查。** 本稿为内部解析推导，待独立审阅和形式化。上海同日对作者原题及修订、预印本和 Zenodo、GitHub 未合并 PR 及议题、形式化与独立核验的记录见上稿及主稿第 1.2 节。另查 Green12.green_12、图名、Sidorenko 指数和 77/5。[Davis 等汇集页](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/)列有四分之一及带谱、矩条件的结果。其他来源包括 [Peng–Wu](https://zenodo.org/records/25032663) 与 [Bimrose 七分之一的源码](https://github.com/MBimrose/formal-results/blob/0577eab82fab7e6120d87198b859469364e73a97/results/green-12-density-one-seventh/Solution.lean#L5311-L5340)，对外部 Lean 代码沿用同日核验范围。外界一般解答待核，未作优先权判断。

## 2. 一份中心抽样和四份原图抽样

先给定有限行列空间上的二元概率，取其自身边缘作行列基准，联合密度为 \(k\)，各行列积分均为一。下文 \(D\) 是相对于相应基准乘积律的相对熵，\(L=D(k)\)。记
\[
 U(x,c)=\int k_{xt}k_{ct}dt,\quad V(t,y)=\int k_{it}k_{iy}di,\quad
 B(t,y,z)=\int k_{it}k_{iy}k_{iz}di,\qquad
 u=D(U),\quad v=D(V),\quad w=D(B).
\]
这里 \(k_{xt}=k(x,t)\)。所有条件律只在正概率处使用。五行按 \(a,b,x,c,d\) 排列，列 \(w',t,s,z,y\) 的邻行分别为 \(abx,bxc,xcd,cda,dab\)。

**中心律 \(R_i\)。** 选定一行 \(i\)，给它抽五个条件独立的邻列。其余四行在给定五列后独立抽取，每行只用自己相邻的三列，按中心行给定这三列时的条件律抽。每条边都有规定的二元律，中心行两条缺边也有。三列是从 \(B\) 抽取的，补一个行的代价为 \(3L-w\)。故
\[
                   D(R_i)=5L+4(3L-w)=17L-4w.                              \tag{4}
\]

**原图律 \(S\)。** 以下重列完整构造。取辅助六点律与四点边缘
\[
 R(i,t,x,b,y,z)=k_{it}k_{iy}k_{iz}k_{xt}
                      \frac{k_{bt}k_{by}}{V(t,y)},\qquad
 P(x,b,y,z)=\int R\,di\,dt,\qquad J=D(P)-L .
\]
给 \(i\) 抽三个邻列 \(t,y,z\)，给 \(t\) 抽 \(x\)，给 \(t,y\) 按共同邻点的条件律抽 \(b\)。故六条边各有规定的二元律，\(D(R)=6L-v\)。边 \(by\) 的代价为 \(L\)，\(P\) 的 \(x,b\) 和 \(y,z\) 边缘分别为 \(U,V\)。前者可积去 \(z,i,y\) 验证。按 \(by,x,z\) 的次序，\(J\ge u+v\)。此外 \(P\) 的 \(x,y\) 联合律相对熵至多 \(J\)。

在原图上先取六点律
\[
 B(t,y,z)k_{xt}\frac{k_{bt}k_{by}}{V(t,y)}
                        \frac{k_{ct}k_{cz}}{V(t,z)} .
\]
先抽三列，给定三列后独立抽三行。其 \(x,b,y,z\) 及 \(x,c,z,y\) 两个边缘都是 \(P\)。对第一组按辅助律中的 \(i,t\) 给定四点时的条件律补 \(a,w'\)，对第二组用同样规则补 \(d,s\)，两次抽取条件独立。每次补五条边且边缘正确。于是
\[
       D(S)=w+5L-2v+2(5L-v-J)=15L+w-4v-2J .                              \tag{5}
\]
\(t,y,z\) 是额外三列，\(B>0\) 就保证有见证。中心律显然也有见证。在上稿补篇中，第一次复制使 \((r,q,z)\) 与 \((r,p,z)\) 同分布，前一组不是原行的邻集。它也必有见证。原图复制稿的补边律同样如此，因为补边端点连到四个位置，其中至少有一个额外三元组。

按 \(1:4\) 混合 (4)、(5)，保留边缘，由凸性得
\[
        D_{\min}\le (77/5)L-(16v+8J)/5.                                  \tag{6}
\]
对原行列基准为 \(\xi,\zeta\) 的一般非负核 \(F\)，取边律 \(F\,d\xi d\zeta/\alpha\)，边缘相对原基准的熵之和记为 \(D_0\)。改回原基准的十点代价增加 \(5D_0\)，每条边的 \(\log F\) 均值为 \(\log\alpha+L+D_0\)。故
\[
 \log t_H(F)\ge15\log\alpha-\tfrac25 L+10D_0+(16v+8J)/5.
\]
若 \(F\le1\) 则 \(L+D_0\le\log(1/\alpha)\)。一般 \(F\) 用 \(t_H(F)\ge\alpha^{77/5}\|F\|_\infty^{-2/5}\)。

从此取 \(k(x,y)=f(x+y)\)，\(f\) 是群上的概率密度，基准为均匀律。令 \(n=\log N\)，\(u=v=\delta\)，\(C(d)=\int f(j)f(j+d)dj\)，故 \(\delta=D(C)\)。三列与中心的互信息 \(3L-w\le n\)，于是
\[
    a_*=w-\tfrac25 L\ge b_* L-n .
\]
按 \(p\) 取 \(S\)，各按 \((1-p)/2\) 取行中心和列中心，暂不计混合的信息增益。所得
\[
  15L-D_{\min}\ge-\tfrac25 L+(4-5p)a_*+p(4\delta+2J).                     \tag{7}
\]
取 \(p=4/5,\ 10/13\) 分别得到 (1) 和 (3) 的第一行。用于集合时所有律均在 \(\mathcal W\) 上。

## 3. 区分三种抽样

为同时处理所有 \(\mu\)，取 \(15\le r\le77/5,\ \sigma=77/5-r\)，给十五条边分别放正函数 \(W_e\)，用常数缩放使
\[
 f=\Big(\prod_e W_e\Big)^{1/r},\quad \int f=1,\qquad
 Z=\int\prod_e W_e(x_i+y_j).
\]
群上均用均匀概率。目标为对全部权的下界。由同时循环平移五行五列并取反射，十个乘积的算术平均至少为几何平均。故可假设对角边上权相同，其他十条边上权相同，保留 \(f\) 不变。每列三个权的乘积为 \(f^{r/5}\)。要给集合的 \(\mathcal W\) 计数下界时也可取每边 \(W_e=1_A/\alpha,\ r=15\)，把 \(Z\) 的积分限在 \(\mathcal W\)，以下所有公式仍适用。只在正概率支撑取对数。

令 \(G_*\) 为积分中权重乘积除以 \(Z\) 的概率律，限事件时含事件指示。将 \(x,b\) 和 \(y,z\) 作为两对观察点。混合三种律 \(S,R_x,R_y^\top\)，权重 \(p,(1-p)/2,(1-p)/2\)，其中 \(R_y^\top\) 是以列 \(y\) 为中心的转置构造。记混合律 \(M\)，消息 \(m\) 指所选分支，给定十点后消息的条件熵为 \(e\)，并置 \(K=D_{\rm KL}(M\Vert G_*)\)。每分支每条边的和分布相同，故对数乘积的平均为 \(rL\)。条件熵链式法则给精确等式
\[
 \log Z+\sigma L=(4-5p)a_*+p(4\delta+2J)+h(p)-e+K .                     \tag{8}
\]
这里 \(p\) 只需在 \([3/4,4/5]\) 中。以下证明，沿 \(L\to\infty,\ \log Z+\sigma L\le B_0\) 的任何序列，存在 \(c>0\) 使
\[
       \log Z+\sigma L\ge(4-5p)a_*+h(p)-O(e^{-cL}).                       \tag{9}
\]
常数可依赖固定 \(B_0\)。所有单分支的变分式给
\[
         4a_*\le B_0,\qquad -a_*+4\delta+2J\le B_0,
\]
故 \(a_*,\delta,J,K\) 均有界。循环旋转上述整个构造保持 \(K,e\) 及全部代价不变。

### 3.1 对数权重的尾部

写 \(D_*=K+e\)。对分支 \(Q_m\) 令 \(R_m'=\log(\prod W_e/Q_m)\)，分母用相对基准的密度。对 \(s\ge 2\) 有
\[
 \mathbb P_{Q_m}(|R_m'-\log Z-\log p_m|>2s)
                      \lesssim D_*/s,\qquad
 \mathbb E_{Q_m}|R_m'-\log Z-\log p_m|=O(1),                              \tag{10}
\]
其中 \(p_m\) 是该分支权重。确实，\(V=\log(M/G_*)\) 在混合律下满足 \(\mathbb E_M(V-1+e^{-V})\le K\)，因为 \(\mathbb E_M e^{-V}\le1\)。括号非负，在 \(|V|\ge2\) 时至少为 \(|V|/2\)。另有
\(R_m'-\log Z-\log p_m=-V-\log\Pr(m\mid\text{十点})\)。
第二项的混合期望是 \(e\)，每分支的概率有正下界，得 (10)。

下面的“误差”表示一阶绝对矩为 \(O(1)\)，且对充分大的常数以上的 \(s\)，绝对值超过 \(s\) 的概率为 \(O(D_*/s)\)。固定有限个误差的有界线性组合仍为误差，只需并界。比较五种行中心时，同用一个均匀行值 \(X_0\) 和五个条件独立列值 \(Y_j\)，于是 \(S_j=X_0+Y_j\) 独立服从 \(fU_G\)。令 \(N_i\) 为行 \(i\) 的三列邻集，写
\[
 \begin{aligned}
 F&=\sum_j\log f(S_j),&F_i&=\sum_{j\in N_i}\log f(S_j),\\
 g_i&=\log B(Y_{N_i}),&
 \theta_i(t)&=\sum_{j\in N_i}\log\frac{W_{ij}(t+Y_j)}{f(t+Y_j)} .
 \end{aligned}
\]
当行 \(i\) 为中心，其他行记作 \(T_j\)。由 (4) 中的抽样密度，
\[
 R_i'=\sum_{k\in N_i}\log W_{ik}(S_k)-F
                       +\sum_{j\ne i}(\theta_j(T_j)+g_j).
\]
仅重抽 \(T_j\) 得到另一份同律的 \(R_i'\)。由 (10)，两次 \(\theta_j\) 的差为误差。只给定 \(Y_{N_j}\) 时，\(X_0,T_j\) 也正是同一后验的独立两份，因此把 \(\theta_j(T_j)\) 换成 \(\theta_j(X_0)\) 仍只差一个误差。置 \(A=\log Z+\log((1-p)/2)\)。合并各列的权，得到
\[
 (r/5-4)F+F_i+\sum_{j\ne i}g_j=A+\text{误差}.
\]
对五式求和再代回，即
\[
              g_i=F_i+(1-r/5)F/4+A/4+\text{误差}.                        \tag{11}
\]
固定 \(i\)，把 \(N_i\) 外一个 \(S_j\) 独立重抽。\(g_i,F_i\) 都不变，故两个独立 \(\log f(S_j)\) 之差为误差。这样一个随机变量减其均值也为误差。因为与任一中位数的两侧尾概率分别至多为独立差相应尾概率的两倍，而均值与中位数相差 \(O(1)\)。于是 \(F_i-3L,F-5L\) 均为误差，取 (11) 的期望可知 \(g_i-w\) 为误差。取例如 \(w=2L/5+O(1)\) 后即得
\[
                 \Pr_B(\log B<L/3)\lesssim D_*/L .                         \tag{12}
\]
这一论证不要求 \(f\) 的峰值受控。

### 3.2 两个重合数的检验

在行中心 \(R_x\) 中，只保留 \(b\) 的三邻列满足 \(B\ge e^{L/3}\) 的部分。此时 \(x,b\) 的次概率密度至多
\[
             e^{-L/3}\Big(\int k_{xt}k_{bt}dt\Big)^3
                           =e^{-L/3} C(x-b)^3 ,
\]
因为给定三列后两行是同一后验的独立两份。连同 (12)，在 \(R_x\) 下 \(C(x-b)\le e^{L/12}\) 的概率为 \(O(D_*/L)+e^{-L/12}\)。另一对 \(y,z\) 在此分支的差密度为 \(C\)。列中心时交换两对，\(S\) 下两对的差密度都是 \(C\)。若差密度为 \(C\)，则由 \(\int(C\log C-C+1)=\delta\)，超过阈值的概率为 \(O(\delta/L)\)。

仅第一对超过阈值就猜行中心，仅第二对超过就猜列中心，其他情形猜 \(S\)。误判率为 \(O((D_*+\delta)/L)+O(e^{-L/12})\)。对该猜测赋予概率 \(1-2e^{-\eta L}\)，另外两类各赋予 \(e^{-\eta L}\)。真实条件熵至多为预测的交叉熵，故
\[
                   e\le C\eta(K+e+\delta)+O(e^{-cL}).
\]
选固定充分小的 \(\eta>0\)，使 \(e\le(K+\delta)/2+O(e^{-cL})\)，代入 (8) 即得 (9)。

## 4. 常数与不同边权

取 \(p=4/5\)。对集合，\(r=15,L=\log(1/\alpha)\)。若 \(\log T_{\mathcal W}+\tfrac25 L\) 已超过 \(h_0\)，第一条 (2) 成立，否则 (9) 适用，得同样结论。再取 \(p=10/13\)。对所有归一化的正权 \(r=15\)，以及集合受限计数，均有
\[
                         \log Z\ge-2n/13+h(10/13)-o(1).
\]
只需考虑反面，即 \(\log Z\le-2n/13+h(10/13)\) 的序列。由 (7) 在 \(p=4/5\) 处的界及单一中心代价得
\[
                 \log Z\ge\max\{-2L/5,\ 10L-4n\}.
\]
故 \(L=5n/13+O(1)\)，可用 (9)，再代 \(a_*\ge b_*L-n\) 即得。这样已经证明 (2)。

为说明对偶所需的方向，设对所有正边权都有
\[
 \log\int\prod_e W_e(x_i+y_j)
        \ge r\log\int(\prod_e W_e)^{1/r}-B_1 .                              \tag{13}
\]
则 \(D_H(\mu)\le rL_\mu+B_1\)。确实，以各边的边缘表为变量的最小相对熵函数是闭凸函数，域外取正无穷。下半连续性来自概率单纯形的紧性。其凸共轭在势 \((\log W_e)_e\) 处是 (13) 左侧，由有限空间的 Gibbs 变分式。取二次共轭，再对右侧对数积分用 \(\mu\) 作变分下界即得，对有零点的边缘同样有效。取 \(r=15\) 即得 (3) 第二行。

## 5. 相对熵系数的第二项

现令 \(r=77/5-\sigma,\ 0<\sigma=o(1)\)，欲证 (13) 在 \(B_1=0\) 成立。先排除任一 \(Z<1\) 且 \(L\) 有界的子列。令 \(A_0=\int\sqrt f,\ q=r/15,\ M_s=\int f^s\)。[固定一行稿](../ARCHIVE.md) (`ONE_FIXED_ROW_TWO_DIAGONALS_AND_THE_SECOND_TERM_IN_THE_ENTROPY_EXPONENT.md`) 式 (3) 给出
\[
       Z\ge M_q^3 M_{q/2}^{12} M_{3q/4}^{8}
             \ge \exp((r-15)L/5) A_0^{8r/5}.
\]
简证如下。固定第一行，置换其余四行，并分别置换邻接三列和另外两列，取乘积的几何平均。第一行相邻三处各得 \(f^q\)，其余四行在这三列和另两列分别得 \(f^{q/2}, f^{3q/4}\)。第一行平移至零，将邻列按 \(f^q/M_q\) 抽取，其余列均匀。四个相同的行积分用 Jensen 取平均的四次方。单行平均中两个自由列给 \(M_{3q/4}^2\)，另外三列给卷积的三次矩，至少为 \(M_{q/2}^3\)。最后用 \(M_q\ge e^{(q-1)L},\ M_s\ge A_0^{2s}\ (s\ge1/2)\)。于是 \(Z<1\) 要求 \(A_0\le e^{-c_0L}\)，其中 \(c_0>0\) 为绝对常数。

只混合行中心 \(R_x\) 和 \(S\)，权重 \(1/5,4/5\)。从缺边 \(xy\) 上观察，两者的二元密度是 \(k\) 和某个 \(D(\nu)\le J\) 的 \(\nu\)。以 \(m=(k+4\nu)/5\) 记混合边缘。消息互信息至少为
\((D_{\rm KL}(k\Vert m)+4D_{\rm KL}(\nu\Vert m))/5\)。
用 \(D_{\rm KL}(P\Vert Q)\ge\|\sqrt P-\sqrt Q\|_2^2\) 及三角不等式，经 \(m,\nu\) 两个中间点，得
\[
           \log Z+\sigma L\ge \tfrac1{15}\|\sqrt k-1\|_2^2
                        =\tfrac2{15}(1-A_0).
\]
这里 \(J\) 用 (7) 的正项支付。故 \(Z<1\) 时 \(L\to\infty\)，而且 \(L\gtrsim1/\sigma\)。

取 \(\sigma\asymp1/n\)，令
\[
          p_\sigma=\frac{4-\sigma/b_*}{5}.
\]
若 \(Z<1\)，则单一中心给 \(0>\log Z\ge(r-5)L-4n\)，故 \(L\asymp n\)。式 (9) 条件成立，取 \(p=p_\sigma\)，用 \(a_*\ge b_*L-n\)，得到
\[
         0>\log Z\ge h(p_\sigma)-\sigma n/b_*-O(e^{-cn}).
\]
令 \(\sigma_*\) 为 \(h(p_\sigma)=\sigma n/b_*\) 在
\([b_*h_0/(2n),2b_*h_0/n]\) 的根。对充分大 \(n\)，两端异号，差函数导数为 \(-n/b_*+O(1)\)，故根唯一。取 \(\sigma=\sigma_*-n^{-4}\) 即有矛盾。再用 \(h'(4/5)=-\log8\)，得到
\[
             \sigma_*=\frac{b_* h_0}{n-(\log8)/5}+O(n^{-3}).
\]
按 (13) 得 (3) 第三行。该界描述的是一个上界的展开，没有断言真实的 \(\rho(G)\) 接近这个数。

## 6. 同一事件上的指数不能再好

令 \(G\) 沿任意有限阿贝尔群序列，独立以概率 \(p_0=cN^{-\gamma}\) 取各元素，\(c>0\) 固定。本节与下节取 \(\gamma=5/13\) 或 \(2/5\)。记样本的真实密度为 \(\alpha\)。以下 \(o(1)\) 对随机量均指依概率，故可同时抽取确定性样本。由二项集中，\(\alpha\sim p_0\)。有
\[
 \begin{array}{c|cc}
 \gamma&T_{\mathcal W}&T\\ \hline
 5/13&(2c^{-10}+10c^3+o(1))N^{-2/13}&1+o(1)\\
 2/5&2c^{-10}+o(1)&1+2c^{-10}+o(1).
 \end{array}                                                              \tag{14}
\]
这里研究的是有无共同邻点，计数时每个赋值只计一次。证明中先按 \(N^{10}p_0^{15}\) 作分母，最后换回真实密度。

**边和碰撞。** 使用[主稿英文版](../papers/Green12-en.pdf) 的 “Rank constraints from equal edge sums” 及[源包](../papers/Green12-sources.zip) 中的 ranks.py。按十五个和的实际等值类分划，令类数为 \(15-d\)，以类内边向量差组成矩阵，\(r'\) 为其在 \(N\) 的各素因子上的最小秩。固定其他坐标后，非零子式在相应素数的主分量上可逆，所以至多 \(N^{10-r'}\) 个赋值。对 \(r'=1,2,3\)，程序分别给 \(d\le2,4,7\)，四阶以内子式绝对值至多 16，覆盖大素数只需再取 101。通常有 \(d\le6+r'\)，因为边向量张成九维。

当 \(r'=4,d=10\)，商空间中的五个类向量线性独立，逐个取对偶函数可知删去任一类都断开图。图的边割至少有三条边，等号只可能孤立一个点。由于共十五条边，五类都是三边星。星心是独立顶点覆盖，连通性使其为完整一侧。各星内和都相等就使对侧顶点全同。上述割性质也由 ranks.py 逐一核查。因此除去整侧全同的赋值后，任一有碰撞的精确分划的归一化期望为 \(O(N^{-r'+\gamma d})\)，两种 \(\gamma\) 下分别为 \(O(N^{-3/13})\)、\(O(N^{-1/5})\)。分划数固定。整侧全同的并集共有 \(2N|A|^5-N|A|\) 个，全都属于 \(\mathcal W\)，归一化为 \((2+o(1))N^{-4}p_0^{-10}\)。

**互异和的赋值。** 先取图 \(H\)，再分别在每个额外三元组上增添一个三边星心，共十种扩图。对每个图 \(J_0\)，记点数 \(a\)、边数 \(b\)。只计全部边和互异，则期望为
\((1+O(1/N))N^a p_0^b\)，因为每对不同边和相等恰有概率 \(1/N\)。相对方差趋零。确实两份赋值无共同边和则独立。若恰有 \(k\ge1\) 个共同和，第二份匹配的边子图森林秩为 \(r'\)，固定第一份和匹配方式后，逐棵树从根出发，至多有 \(N^{a-r'}\) 个选择。相对代价 \(O(N^{-r'}p_0^{-k})=o(1)\)。每个非孤立连通分量有 \(j\) 个点，\(j\le5\) 时边数至多 \(\lfloor j^2/4\rfloor\)，\(j\ge6\) 时由最大度四得至多 \(2j\)。合得 \(k\le(12/5)r'\)。

**从扩图计数退回并集。** 固定互异的原十五个和。若一个新星心的三个新和中有一个在旧清单内，则星心只有常数个候选。未全部命中时还要至少一个新和入选，代价 \(O(p_0)\)。全命中时，对不同的三列 \(y_1,y_2,y_3\)，写要求为
\[
             t+y_j=x_{a_j}+y_{b_j},\qquad j=1,2,3 .
\]
消去 \(t\)。若旧行 \(a_j\) 并非全同，就有系数为单位的非平凡行方程。若全同，三个 \(y_{b_j}-y_j\) 相等。除非 \(b_j=j\) 全成立，至少一条方程有系数 \(\pm1\)。确实，若有一项差为零则直接比较，否则三个非零差向量模二相同就要求同一无序对包含三个不同位置。全为恒等式需要旧行已覆盖所选三元组，这与“额外”矛盾。故全命中的赋值总量多付 \(O(N^{-1})\)。行列可互换。这些误差相对于原图期望为 \(O(p_0+1/N)=o(Np_0^3)\)。

已经有一个十八和互异的扩图时，再加第二个见证，仍只允许它连接原来的位置。若新和全新，代价 \(O(Np_0^3)=o(1)\)。部分命中或全命中的论证同前，此时旧清单包括第一次增加的三条边。全为恒等式只可能重复完全相同的见证，计两种不同选择时排除。所有新星内部的三个值互异，因为原图和互异且原图任意两个同侧点都有共同邻点。由此，过计的期望是第一次扩图期望的 \(o(1)\)。并界、二阶容斥和 Markov 不等式给出互异原赋值中有见证部分为 \((10+o(1))Np_0^3\)。合起来得到 (14)。

特别地，取 \(\gamma=5/13\)，对 \(A\) 上的均匀概率 \(\mu\)，再要求十点律支撑于 \(\mathcal W\)，记相应最小熵代价为 \(D_{H,\mathcal W}(\mu)\)。则
\[
  15L_\mu-D_{H,\mathcal W}(\mu)
    \le\log T_{\mathcal W}=-\tfrac2{13}\log N+O(1).
\]
第 2 节给相同主项的反向界。故受限熵代价与 \(L_\mu\) 之比也可趋于 \(77/5\)。简单地重配 \(\mathcal W\) 内的概率、作自同构混合或要求每个直积坐标均有某种额外见证，都不能使这批输入的指数降到 15。最后一项由逐坐标投影及联合熵次可加性得到。

## 7. 典型集合可在见证条件之外精确调整十五条边

在 (14) 的同一模型下，令 \(\mu\) 为 \(A\) 上的均匀律。可得
\[
 15L_\mu-D_H(\mu)=
  \begin{cases}
     o(1),&\gamma=5/13,\\
     \log(1+2c^{-10})+o(1),&\gamma=2/5 .
  \end{cases}                                                              \tag{15}
\]
这一步需要精确边缘，仅有原图的计数渐近式不足以推出下界。

**固定一条边或两条边。** 选 \(j=1,2\) 条不同边，分别指定 \(j\) 个互异的和，条件于它们已入选。候选赋值要求全部十五个和互异。其合格数 \(Z_j\) 的条件均值至多
\[
                 B_j=N^{10-j}p_0^{15-j},
\]
因为这两条以内的边是森林。单根时均值为 \((1+O(1/N))B_1\)，可对所有行同时平移，每个根值有相同数量的候选。双根只用上界，包括有二挠的情形。

一致地，对所有边和所有在样本中的根值，以趋一概率成立
\[
                 Z_1=(1+O(N^{-1/5}))B_1,\qquad
                 Z_2\le(1+N^{-1/20})B_2.                                 \tag{16}
\]
证明用四十阶中心矩。展开为四十份候选赋值，每份的因子是非根和的入选指示之积减其期望。若有某份与其他各份都没有共同非根和，则期望为零。否则把相交图各分量按生成树次序排列，有至少二十份会命中前面的某个非根和。中心化乘积期望的绝对值至多 \(2^{40}\) 乘 \(p_0\) 的非根并集大小次方，这是把减项展开后逐项比较。若下一份恰有 \(k>0\) 个非根和已出现，连同根边的森林秩为 \(r'\)，则相对于 \(B_j\) 至多付常数乘
\[
                          N^{-(r'-j)}p_0^{-k}.
\]
命中位置和取哪个旧值的选法为绝对常数，根值在各份固定。第 8 节枚举给出 \(r'=1,\ldots,9\) 下的最大总边数分别为 \(1,2,4,5,7,8,10,12,15\)。所以 \(r'-j-2k/5\) 单根时至少 \(3/5\)，双根时至少 \(1/5\)。其余份用常数倍 \(B_j\) 即可。归一化四十阶矩分别是 \(O(N^{-12})\) 和 \(O(N^{-4})\)。

双根在 \(N^{-1/20}\) 处的失败率为 \(O(N^{-2})\)。取并界时两个指定和必须已经入选，故总概率 \(O(p_0^2)=o(1)\)。单根在 \(N^{-1/5}\) 处即使不乘入选概率，\(O(N)\) 个事件的并界也趋零。得 (16)。

**解一个有限线性方程。** 对所有合格且边和互异的赋值取均匀律 \(Q\)。令 \(Y_e\) 是边和，\(\nu_e\) 是其边缘。按单根求和并用 \(|A|/(Np_0)=1+o(1)\)，每个 \(\nu_e\) 相对于 \(\mu\) 的密度一致为 \(1+o(1)\)。对 \(e\ne j\)，任给 \(Y_e\) 后，\(Y_j\) 的每个原子概率至多 \((1+o(1))/|A|\)，这是用双根上界除以单根下界。由于总质量为一，这给出一致的总变差 \(o(1)\)。

在十五个 \(\mu\) 均值为零的实函数组成的直积上，用最大上确界范数。记 \(\Pi g=g-\mathbb E_\mu g\)。考虑算子
\[
        (\mathcal L g)_e=\Pi\left[
         \frac{d\nu_e}{d\mu}\ \mathbb E_Q\left(\sum_j g_j(Y_j)\mid Y_e\right)
                              \right] .
\]
对角部分为恒等加 \(o(1)\) 的算子误差，非对角部分由总变差估计也是 \(o(1)\)。故逆存在且范数有界。解
\(\mathcal L g=(1-d\nu_e/d\mu)_e\)，有 \(\|g\|_\infty=o(1)\)。在 \(Q\) 上乘正权 \(1+\sum_j g_j(Y_j)\)，每个未正规化边缘相对于 \(\mu\) 的密度都成为常数。它们的总质量相同，统一正规化后得到精确边缘，代价较 \(Q\) 仅增加 \(o(1)\)，因为 \(Q\) 在支撑上均匀且密度比一致为 \(1+o(1)\)。

整侧全同的并集上的均匀律也有精确边缘。五行全同、五列全同及两者交集上的均匀律均如此，再用容斥。它与互异部分不交。按各自的赋值数混合，所得相对熵至多为两部分并集相对体积的负对数加 \(o(1)\)。由 (14) 的证明，并集已占 \(1-o(1)\) 比例，且 \(15L_\mu-D_H(\mu)\le\log T\)，故得 (15)。

**下一步的取舍。** 在任意集合上，若单根计数一致接近其平均，双根条件分布一致接近均匀，最后的线性方程仍可用。第 6 节显示仅靠换一个带额外见证的中心律不会给出普遍解。值得优先处理的是单根或双根计数不均、又不能由高能量判据处理的集合。这里未证明任意集合都有随机样本的根计数。

## 8. 核验

下段用精确分数在有限小模型重新构造 \(S,R_x,R_y^\top\)，核验边缘、两组观测、支撑和混合等式，熵取浮点数。另逐个枚举森林秩和额外三元组。第 6 节的低秩压缩表另由主稿源包内 Green12/ranks.py 重放，其 SHA-256 为 d97197e4caf71612ad4414d8a5da5f0d0a5b78fc72964ae492dc38bb2cff454f。程序限于有限核对。

~~~python
from itertools import product,combinations
from collections import defaultdict
from fractions import Fraction as F
from math import log,fsum,exp
assert __debug__
E=[(i,j) for i in range(5) for j in range(5) if (j-i)%5 in [0,1,4]]
Nbs=[[j for a,j in E if a==i] for i in range(5)]
missing=[t for t in combinations(range(5),3) if list(t) not in Nbs]
assert len(missing)==5 and (0,2,4) in missing
assert all(any(set(m).issubset(set(s)) for m in missing)
           for s in combinations(range(5),4))
maximum=[0]*10
for mask in range(1,1<<15):
    ids=list(range(10))
    for e,(i,j) in enumerate(E):
        if mask>>e&1:
            a,b=ids[i],ids[j+5]
            ids=[a if k==b else k for k in ids]
    r=10-len(set(ids))
    maximum[r]=max(maximum[r],bin(mask).count('1'))
print("forest",maximum)
assert maximum==[0,1,2,4,5,7,8,10,12,15]
for j in (1,2):
    assert min(5*(r-j)-2*(maximum[r]-j) for r in range(j+1,10))==[3,1][j-1]
assert min(13*r-5*d for r,d in enumerate([0,2,4,7,9,11,12,13,14,15]) if r)==3
assert min(5*r-2*d for r,d in enumerate([0,2,4,7,9,11,12,13,14,15]) if r)==1

def entropy(d):
    return -fsum(float(p)*log(float(p)) for p in d.values() if p)

def marg(d,inds):
    m=defaultdict(F)
    for a,p in d.items():
        m[tuple(a[i] for i in inds)]+=p
    return dict(m)

def run(wts):
    n=len(wts)
    G=range(n)
    A=[i for i in G if wts[i]]
    def h(x,y):
        return F(wts[(x+y)%n],sum(wts))
    def pair(y,z):
        return sum(h(i,y)*h(i,z) for i in G)/n
    def tri(t,y,z):
        return sum(h(i,t)*h(i,y)*h(i,z) for i in G)/n
    edge={(x,y):h(x,y)/n for x,y in product(G,repeat=2) if h(x,y)}
    two={(i,j):pair(i,j) for i,j in product(G,repeat=2) if pair(i,j)}
    three={(i,j,k):tri(i,j,k) for i,j,k in product(G,repeat=3) if tri(i,j,k)}
    L=2*log(n)-entropy(edge)
    delta=2*log(n)-entropy(two)
    w=3*log(n)-entropy(three)
    # indices a b x c d y w' t s z
    R={}
    for i,t,x,b,y,z in product(G,repeat=6):
        v=h(i,t)*h(i,y)*h(i,z)*h(x,t)*h(b,t)*h(b,y)
        if v:R[i,t,x,b,y,z]=v/(n*n*pair(t,y))
    assert sum(R.values())==1
    P=marg(R,[2,3,4,5])
    J=4*log(n)-entropy(P)-L
    cond=defaultdict(list)
    for (i,t,x,b,y,z),q in R.items():
        cond[x,b,y,z].append((i,t,q/P[x,b,y,z]))
    S={}
    for (t,y,z),v in three.items():
        for x,b,c in product(G,repeat=3):
            u=h(x,t)*h(b,t)*h(b,y)*h(c,t)*h(c,z)
            if not u:continue
            v0=v*u/(n*n*pair(t,y)*pair(t,z))
            for a,r,p in cond[x,b,y,z]:
                for d,s,q in cond[x,c,z,y]:
                    S[a,b,x,c,d,y,r,t,s,z]=v0*p*q
    def center(i):
        ans={}
        for x in G:
            for labels in product(A,repeat=5):
                yy=tuple((a-x)%n for a in labels)
                den=F(1,n)
                for y in yy:den*=h(x,y)
                post=[]
                for j,neigh in enumerate(Nbs):
                    if j==i:
                        post.append([(x,F(1))])
                    else:
                        t,y,z=[yy[k] for k in neigh]
                        pp=[h(a,t)*h(a,y)*h(a,z) for a in G]
                        post.append([(a,p/sum(pp)) for a,p in enumerate(pp) if p])
                for choice in product(*post):
                    q=den
                    for a,p in choice:q*=p
                    ans[tuple(a for a,p in choice)+yy]=q
        return ans
    R1=center(2)
    R2={a[5:]+a[:5]:p for a,p in center(0).items()}
    laws=(S,R1,R2)
    for d in laws:
        assert sum(d.values())==1
        for i,j in E:assert marg(d,[i,5+j])==edge
        for a in d:
            assert any(tuple(a[off+i] for i in tr) in three
                       for off in (0,5) for tr in missing)
    for d,ids in [(S,[2,1]),(S,[5,9]),(R1,[5,9]),(R2,[2,1])]:
        assert marg(d,ids)==two
    assert marg(R1,[2,5])==edge
    assert J>=2*delta-1e-9
    assert abs(10*log(n)-entropy(S)-(15*L+w-4*delta-2*J))<1e-9
    for d in (R1,R2):
        assert abs(10*log(n)-entropy(d)-(17*L-4*w))<1e-9
    for p in (F(4,5),F(10,13)):
        weights=(p,(1-p)/2,(1-p)/2)
        M=defaultdict(F)
        for d,t in zip(laws,weights):
            for key,m in d.items():M[key]+=t*m
        info=fsum(float(t*m)*log(float(m/M[a])) for t,d in zip(weights,laws)
                  for a,m in d.items())
        lhs=15*L-10*log(n)+entropy(M)
        rhs=-.4*L+(4-5*p)*(w-.4*L)+p*(4*delta+2*J)+info
        assert abs(lhs-rhs)<1e-9
        assert lhs>=(-.4*L if p==F(4,5) else -2*log(n)/13)-1e-9
    print("model",wts,"support",*[len(d) for d in laws],"15 edges and mixture passed")

for x in [(2,1),(1,0,2),(0,1,0,1)]:
    run(x)
def h(p):
    return -p*log(p)-(1-p)*log((1-p)/2)
print("constants %.8f %.8f %.8f"%(exp(h(.8)),exp(h(10/13)),2.6*h(.8)))
assert F(4)-5*F(10,13)==F(2,13) and F(2,13)*F(13,5)==F(2,5)
print("all checks passed")
~~~
