[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# 交换两列、全图计数与二十三个相对密度检验

2026-12-26 上海。[中文论文](../papers/Green12-exchange-zh.pdf) · [English](../papers/Green12-exchange-en.pdf) · [源码和程序](../papers/Green12-exchange-sources.zip)。论文用集合证明有限界。本记录另列不同边权的解析推广。内部稿，未署名、未投稿，待独立复核。

## 1. 方向和结论

[Ben Green 第 12 题，第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9)，形式名 Green12.green_12。任意阶 \(N\) 的有限阿贝尔群 \(G\)，任意密度 \(\alpha>0\) 的集合 \(A\)，对 \(i\bmod 5\)，要求 \(j=i,i+1,i+2\) 的所有和 \(x_i+y_j\) 落在 \(A\)。允许重复。令 \(T\) 为有序十元组计数除以 \(N^{10}\alpha^{15}\)，原题问 \(T\ge1\) 是否普遍成立。空集平凡。列号平移后 \(j=i,i\pm1\)，图为十点 Möbius ladder \(K_{5,5}\setminus C_{10}\)。

[上轮](cosets.md)的 404 份输入已按清单复核，程序通过，源包重建的两份 PDF 与保留件逐字节相同。[随机陪集论文](../papers/Green12-cosets-zh.pdf)定理 8.1 把一般原题归约到相对密度 \(2^{-j}\) 的一系列检验。证明需要控制对数损失随 \(j\) 的增长。[指数稿](entropy.md)第 6 节表明，仅在有额外三点见证的赋值上优化抽样，统一指数可能达到极限。本轮因此直接使用全部合法赋值，比较一个四点分布与交换两列后的分布。此处的交换即使在没有额外三点见证时也有意义。

置 \(H(p)=-p\log p-(1-p)\log((1-p)/2)+2p\log2\)。论文给出显式的有限界，特别有
\[
 T\ge(5\cdot2^{1/5}-o(1))\alpha^{2/5}\quad(\alpha\to0),\qquad
 T\ge(\exp H(10/13)-o(1))N^{-2/13}\quad(N\to\infty).
\]
相较指数稿的两个乘法常数分别增加了因子 \(2^{8/5},2^{20/13}\)。这些改进用于全图。指数稿中仅计见证事件的界仍按原式。由论文第 7 节，等价检验中已通过 \(1\le j\le23\)，第 23 层比较的对数余量在 \(0.00066504\) 与 \(0.00066505\) 之间。第 24 层代入得负值，尚不能判定。以上不改变[主稿](../papers/Green12-zh.pdf)的无条件精确密度界 \(1/14\) 和全密度群阶 2268。

**核查状态。** 同日的作者原题及版本、预印本与 Zenodo、GitHub 未合并 PR 和议题、形式化与独立核验范围见上轮核查记录第 1 节和主稿第 1.2 节。本轮再查形式名、图名、一般结果和指数。[Davis 等汇集页](https://itsdavis.com/solved-conjectures/results/green-12-abelian-mobius-ladder/)有四分之一与谱、矩条件的部分结论，并指向 [Bimrose 的 1/7 源码](https://github.com/MBimrose/formal-results/blob/0577eab82fab7e6120d87198b859469364e73a97/results/green-12-density-one-seventh/Solution.lean#L5311-L5340)。对 [Peng–Wu](https://zenodo.org/records/25032663) 及外部 Lean 代码不扩大既有核查范围。未确认一般外部证明或反例，状态待核。未作优先权主张。

## 2. 不同边权的附加结果

对任意和分布 \(\mu\)，令 \(L_\mu=\log N-\mathsf H(\mu)\)，令 \(D_H(\mu)\) 为在每条边的和边缘均为 \(\mu\) 时，十点联合律相对均匀乘积的最小相对熵。记 \(n=\log N,\ b_*=13/5\)。沿 \(N\to\infty\) 有
\[
 \begin{split}
 D_H(\mu)&\le 15L_\mu+\frac{2n}{13}-H(10/13)+o(1),\\
 \sup_{\mu\ne U_G}\frac{D_H(\mu)}{L_\mu}
 &\le\frac{77}{5}-\frac{b_* H(4/5)}{n-(\log2)/5}+O(n^{-3}).
 \end{split}                                                     \tag{A}
\]
误差统一。这里改进的是一个上界，尚未求得真实最优系数。

使用指数稿 §§2–5 的记号和前置引理。给十五个和以正权 \(W_e\)，令 \(15\le r\le77/5,\ \sigma=77/5-r,\ f=(\prod_e W_e)^{1/r}\)，按常数归一使 \(\int f=1\)。记 \(k_{xy}=f(x+y)\)，令 \(Z\) 为十五权的乘积平均。按指数稿 §3 的旋转反射和算术几何平均，可假定按五对角与其余十边分两类
\[
 W_D=f^{r/15}\exp\xi,\qquad W_O=f^{r/15}\exp(-\xi/2).
\]
下文 \(u\) 是论文中的列，取代指数稿的 \(w'\)。混合参数 \(p\in[3/4,4/5]\)。其他符号 \(L=D(k),\,U,V,B,\delta,w,R,P,J,S,M,K,e\) 同论文第 2 节，只把 \(G_*\) 改为十五权乘积除以 \(Z\)。置 \(a_*=w-2L/5\)。由指数稿 (8)，
\[
 \log Z+\sigma L=(4-5p)a_*+p(4\delta+2J)+H(p)-2p\log2-e+K.             \tag{B}
\]
将证明，只要 \(L\to\infty,\ \log Z+\sigma L\le B_0\)（固定常数），就有
\[
 \log Z+\sigma L\ge(4-5p)a_*+H(p)-O(\exp(-cL)),\qquad c>0 .          \tag{C}
\]
该范围内 \(a_*,\delta,J,K,e=O(1)\)，由单分支变分式及 (B) 得出。

## 3. 两个臂及其权重

按论文 §3，用 \(k_{xt}k_{bt}/U(x,b)\) 在辅助律 \(R(i,u,x,b,y,z)\) 上另抽 \(t\)。五点边缘及参照次概率为
\[
 \widetilde P=P(x,b,y,z) k_{xt} k_{bt}/U(x,b),\qquad
 Q_0=k_{xt}k_{bt}k_{by}/V(t,y).
\]
令 \(\pi=P/k_{by}\)，
\[
 D'=\log(\widetilde P/Q_0)=\log\pi+\log V(t,y)-\log U(x,b).
\]
由 \(\widetilde P_{xtby}=k_{xt}k_{bt}k_{by}\)，有 \(\mathbb E_{\widetilde P}D'=J\)。
取固定小数 \(\eta_0>0\)，设
\[
 F=\{D'>\eta_0L\},\quad H_1=\mathbb E_{\widetilde P}1_F D',\qquad
 D_1=K+e+\delta+H_1.
\]
\(H_1=O(1)\)，因为 \(D'\) 负尾至多指数衰减。

**尾部约定。** 下述误差超过预先给定小常数乘 \(L\) 的概率为
\[
                     O(D_1/L)+O(\exp(-cL)).                              \tag{D}
\]
仅用有限次并界。先固定最终容差，再按各处有界系数把容差有限次缩小，最后取 \(\eta_0\) 小于所需的所有正容差的十分之一。这样 (D) 允许常数依赖 \(\eta_0\)。

写 \(\ell=\log f\)。由指数稿 (10)–(12) 的证明，\(\ell-L\) 在每条边的边缘下、\(\log B-w\) 在 \(B\) 下、\(\log(\prod W_e/S)-\log Z-\log p\) 在 \(S\) 下都是误差。由熵的正尾和概率密度的负尾估计，\(\log V,\log U\) 在各自密度下也是误差。例如 \(\int(V\log V-V+1)=\delta\)。在 \(P\) 下，\(\log\pi\) 的负尾由参照密度 \(k_{by}\) 控制，正尾由 \(D'\) 分解、\(\Pr(F)\le H_1/(\eta_0L)\) 及两个二点尾界控制。

令 \(\xi_{xy}=\xi(x+y)\)，\(C_\xi=\sum_D \xi_{xy}-\frac12\sum_O\xi_{xy}\)。按 \(S\) 的定义
\[
 \log S=\sum_e \ell_e+\log B(t,y,z)
  -\sum_{(j,k)\in\{(t,y),(t,z),(u,y),(s,z)\}}\log V(j,k)
  -\log\pi(x,b,y,z)-\log\pi(x,c,z,y).
\]
每项都有前述边缘，且
\((r-15)L-w=-\sigma L-a_*=\log Z+O(1)\)。这里 \(\log Z+\sigma L\ge0\) 由 (B) 用 \(p=4/5\) 得到。所以 \(C_\xi\) 在 \(S\) 下满足 (D)。

**用同一对顶点代替两个臂。** 在 \(S\) 的初始六点抽样中保留生成 \(B(t,y,z)\) 的潜在行 \(i\)。给定 \((x,b,y,z)\)，\((a,u)\) 与 \((i,t)\) 是同一后验的两个条件独立样本。故只在 \(C_\xi\) 的左臂中用 \((i,t)\) 代替 \((a,u)\) 所产生的差满足 (D)。确实，只重新独立抽取左臂时两个完整的 \(C_\xi\) 有相同的律，变化只取决于左臂和该四点。同理替换右臂 \((d,s)\)。两臂间没有边，两个变化可以相加，使用同一 \((i,t)\) 不要求变化相互独立。替换后
\[
     2C_\xi^{\rm new}=Q(i,b;t,y)+Q(i,c;t,z),\qquad
 Q(i,b;t,y)=\xi_{bt}+\xi_{iy}-\xi_{it}-\xi_{by}.
\]
给定 \(i,t\) 之后两项独立同分布。再抽第三份，以
\(2Q_1=(Q_1+Q_2)+(Q_1+Q_3)-(Q_2+Q_3)\)
可知 \(Q_1\) 本身满足 (D)。它的四点律为 \(k_{it}k_{iy}k_{bt}k_{by}/V(t,y)\)。对每个列对 \(t,y\)，以 \(h(t,y)\) 表示在后验 \(k_{bt}k_{by}/V(t,y)\) 下 \(\xi_{bt}-\xi_{by}\) 的中位数。由两份独立样本的差控制中位数两侧尾概率，得
\[
              \xi_{bt}-\xi_{by}-h(t,y)
\]
在 \(k_{bt}k_{by}\) 下满足 (D)。由 \(k,\xi\) 对称，行列交换的二星结论也成立。

## 4. 两臂同时成功与信息下界

取 \(\lambda=L/100\)。在固定 \((x,b,y,z)\) 时以
\[
 k_{xu}k_{bu}k_{au}k_{ay}k_{az}
\]
为权积分 \(a,u\)，只保留五条边各自 \(|\ell_e-L|\le\lambda\) 且以下三量的绝对值都不超过 \(\lambda\) 的部分，记所得为 \(U_g(x,b,y,z)\)。
\[
 Q(a,b;u,y),\qquad
 \xi_{bu}-\xi_{xu}-h(b,x),\qquad
 \xi_{ay}-\xi_{az}-h(y,z).
\]
由 §3，\(R\) 下删除概率满足 (D)。这里在 \(R\) 下四圈 \((a,b;u,y)\) 是两个后验样本，\((x,b,u),(a,y,z)\) 均为二星。又 \(U_g=\pi\cdot\mathbb E_R[V(u,y)1_{\rm 保留}\mid x,b,y,z]\)。在 \(\pi\ge\exp(-\lambda/3)\) 且条件下保留并满足 \(V(u,y)\ge\exp(-\lambda/3)\) 的概率至少一半时，\(U_g\ge\exp(-\lambda)\)。由 Markov 和负尾界，\(P\) 下其失败率满足 (D)。

定义五点事件 \(E\) 为 \(U_g\ge\exp(-\lambda)\)、\(V(t,y)\ge\exp(-\lambda)\)，并要求
\[
 \left|\xi_{bt}-\xi_{xt}-h(b,x)\right|\le\lambda,\qquad
 |\ell_{xt}-L|,|\ell_{bt}-L|,|\ell_{by}-L|\le\lambda .
\]
于是 \(\widetilde P(E^c)\) 满足 (D)。右臂 \(E^*\) 以 \(b,y,z\) 换成 \(c,z,y\)。在五条边形成的树律
\(Q'=k_{xt}k_{bt}k_{by}k_{ct}k_{cz}\)
下同时发生 \(E,E^*\) 时，补上两个保留臂。\(2C_\xi\) 等于五个相邻四圈各自对角和减非对角和之和。两个臂内四圈各付 \(\lambda\)，\(b,x\) 和 \(x,c\) 的四圈、\(y,z\) 的四圈各由两次二星比较付 \(2\lambda\)。故 \(|C_\xi|\le4\lambda\)，有
\[
 \prod W_e\ge\Big(\prod k_e\Big)\exp\big((r-15)L-4.4\lambda\big),\qquad
 Q'(E\cap E^*)\le Z\exp\big(-(r-15)L+6.4\lambda\big).
\]
最后一个式子用两个 \(U_g\) 的下界。由 \(\sigma+r-15=2/5\)，右边指数小。

在固定 \(x,t,y,z\) 时，令 \(A\) 是按 \(k_{bt}k_{by}/V(t,y)\) 抽 \(b\) 命中 \(E\) 的概率，分母零时置零。交换 \(y,z\) 得 \(A^*\)。由于 \(A+A^*\le1+AA^*\)，
\[
 2Q_0(E)\le1+\mathbb E k_{xt}AA^*
      \le1+\exp(2\lambda)Q'(E\cap E^*)=1+O(\exp(-cL)).
\]
第二步利用两侧事件内 \(V\) 的下界。令 \(d_0=\widetilde P(E^c)\)，\(d_1=\widetilde P(F)\)。在 \(F\) 保留 \(H_1\)，在 \(E\setminus F\) 与 \(E^c\setminus F\) 各用对数和不等式，得
\[
 J\ge H_1+\log 2-O(d_0+d_1)-\varepsilon L d_0-O_\varepsilon(\exp(-c_\varepsilon L)).
\]
确实第一块若质量为 \(m\)，贡献至少 \(m\log(m/Q_0(E))\)；第二块质量为 \(v\) 时，贡献至少 \(v\log v\ge-\varepsilon L v-\exp(-1-\varepsilon L)\)。由 (D) 及 \(d_1\) 的估计，先定阈值，再取 \(\varepsilon\) 小，可对每个固定 \(\tau>0\) 得
\[
          J\ge\log2+H_1-\tau D_1-O_\tau(\exp(-c_\tau L)).
\]
指数稿 §3.2 的识别估计给 \(e\le(K+\delta)/2+O(\exp(-cL))\)。因此在 (B) 中 \(K-e+4p\delta+2pH_1\) 足够吸收 \(2p\tau D_1\)，得到 (C)。

## 5. 推回熵系数及核验范围

沿用指数稿 (13) 的凸对偶。对 \(r=15\)，若 \(\log Z\le-2n/13+H(10/13)\)，则由 \(\log Z\ge\max(-2L/5,10L-4n)\) 得 \(L=5n/13+O(1)\)。以 \(p=10/13\) 代入 (C) 并用 \(w-2L/5\ge b_*L-n\) 得 (A) 首行。对于第二行，沿用该稿 §5 排除 \(Z<1\) 且 \(L\) 有界的子列。取 \(\sigma\asymp1/n\)，必要时 \(L\asymp n\)。选择
\(p_\sigma=(4-\sigma/b_*)/5\)，(C) 给出
\(\log Z\ge H(p_\sigma)-\sigma n/b_*-O(\exp(-cn))\)。
令 \(\sigma\) 取等式 \(H(p_\sigma)=\sigma n/b_*\) 的小正根再减 \(n^{-4}\)，即可排除 \(Z<1\)。因 \(H'(4/5)=-\log 2\)，展开得 (A) 第二行。

**已修正的草算。** 早期尝试把列中心分支的 \(x,z\) 联合律当成与 \(S\) 下 \(x,y\) 相同的三步路径。实际上给定中心 \(y\) 后，\(z\) 是依据三行后验重新抽取的，不能直接套用 \(V(y,z)\)。在二元权重 \((2,1)\) 模型上，前者给 \((0,0)\) 的概率为 \(199/729\)，后者给 \(7/27\)。程序也更正了概率质量与归一化密度的因子。论文只对两个中心共同命中的 \(xy\) 使用二元检验，再以行列的二点重合数区分两个中心，不使用错误等式。原先的第 23 层余量作废，以正文区间为准。

**核验和剩余工作。** 运行源包 verify.py，并与 expected.txt 比较。四个小模型用有理数核验十五条边、重抽、后验、全图展开及上述区别，熵恒等式用浮点数检查。对数和指数的端点使用有理区间。不同权的尾部估计属于解析推导，有限模型不验证这些极限论证。中英文 PDF 使用 build.py --cached 重建。

上述结果保留 \(77/5\) 的密度指数。单独改进二元分类的常数有上限。要使等价检验覆盖任意大的 \(j\)，需要把 \((2\log2/5)j\) 的损失减为 \(o(j)\)，或构造真正反例。值得优先核查的是在 \(J\) 小而两臂几乎从不同方向补全时，五个四圈的条件分布能否同时实现这种方向性。目前未证明这一步。
