[论文目录 · Papers](../PAPERS.md) / [历史卷 05 · Archive](../ARCHIVE.md)

> 工作记录，保留撰写时的阶段性结论。卷 05 收录原文件名下的脱敏副本。下文的历史状态只适用于文中日期。

# Green 第 12 题的局部三角形与低能量界

2026-12-27 上海。[中文论文](../papers/Green12-local-zh.pdf) · [English manuscript](../papers/Green12-local-en.pdf) · [独立 LaTeX 源码与核验](../papers/Green12-local-sources.zip)。两版各 22 页，内部研究稿，未署名、未投稿，解析证明尚待独立审查。

## 1. 原题、外部状态与路线选择

[Ben Green 题单第 9 页](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9) Problem 12，形式名 Green12.green_12。对所有有限阿贝尔群 \(G\) 及密度为 \(\alpha\) 的任意子集 \(A\)，计有序十元组满足 \(x_i+y_j\in A\) 对 \(j=i,i+1,i+2\bmod 5\) 同时成立，允许重复。目标 \(|G|^{10}\alpha^{15}\)。非空时计数比记为 \(T(A)\)，空集平凡。平移列号后图为十点 Möbius ladder，\(H=K_{5,5}\setminus C_{10}\)。一般非负权的十五边乘积平均记作 \(\mathcal T\)。

同日原题版本、作者修订、arXiv、Zenodo、GitHub 未合并 PR 和议题、形式化及独立核验详见[群阶稿第 4 节](order.md)与[单循环稿第 6 节](latin.md)。[Liu 源码](https://github.com/GaryHaoyuLiu/green-12/tree/44746c01779e37bc6073c5ad88e73d5c6dc2fb18)涉及 \(2/19\) 及 640 阶，[Pullagurla v1](https://zenodo.org/records/25652581) 报告 \(4/39\) 及 800 阶，未独立重编、重验。尚未核实一般证明或反例，外界一般状态待核。本轮沿用当日版本与核查记录。平台撤题本身不说明是否已解。内部一般界仍为密度至少 \(1/14\)，以及群阶至多 2338 的全部密度。本文没有改动这两个数值。


[上一稿](pair.md) 的 SHA-256 为 5adb2c24256179e4959f0c8d77c6c694d3299d455ffde1b278c7673ba7b38c9a。它在高能量侧给出 \(T^{11}V^8\ge y^{67}\)，其中 \(V=1/\alpha,\ y=1+x\)。本轮先研究临近 \(8/67\) 时的熵损失，第 4 节得到一个必要条件，尚不足以产生矛盾。因而改用固定行后的四行不等式追踪低能量侧的小标签集。这里可以检验一个具体障碍，即两个相邻位移同时异常时，五个中心因子的乘积是否足够小。

## 2. 低能量结论

群上用均匀概率。设 \(0\le f\le B,\ \int f=1,\ C(t)=\int f(i)f(i+t)di,\ x=\int(C-1)^2\)。令 \(E_*=\{C>2\}\)，以 \(U\) 记第零行的两个邻行与该行之差均在 \(E_*\) 时的十五边积分。存在绝对常数 \(c\)，使
\[
 x\le B^{-50/49}\quad\Longrightarrow\quad
 T_H(f)\ge1+5x+\tfrac12 U-cx\big(B^{50/49}x+x^{1/5001}\big).
\]
常数未定，有限输入不能只靠前提断言 \(T_H(f)\ge1\)。对集合令 \(B=1/\alpha,\ f=B1_A\)。若 \(\alpha\to0\) 且
\[
 x=\frac{|G|}{|A|^4}\sum_t |A\cap(A-t)|^2-1=o(\alpha^{50/49}),
\]
则 \(T(A)\ge1+(5-o(1))x\)。相较[上次低能量界](../ARCHIVE.md) (`RESTRICTING_THE_SHARED_RUNG_AND_THE_97_OVER_94_ENERGY_WINDOW_FOR_GREEN_12.md`)，充分指数降低 \(53/4606\)。论文第 21 节取奇素数幂 \(q\)，整数 \(m\ge6,\ k=49m,\ l=99m+3\)，在 \(\mathbb F_{q^l}\times\mathbb F_q^k\) 上将平方图的第二坐标经任一满射线性映射投影。任意改动至多 \(q^{2l/3}\) 个点，仍有
\[
 B^{50/49}x\le(2+o(1))q^{-3},\qquad
 B^{97/94}x\ge(1-o(1))q^{53m/94-3}.
\]
令 \(q\to\infty\)，新判据适用而旧判据不适用。此处只区分上述两个判据。

## 3. 局部三角形、受限三次迹和更正

证明见论文第 3 至 20 节，前期方法见 [147/142 稿](../ARCHIVE.md) (`PINNING_BOTH_NEIGHBOURS_AND_THE_147_OVER_142_ENERGY_WINDOW_FOR_GREEN_12.md`)、[24/23 稿](../ARCHIVE.md) (`TWO_EXCEPTIONAL_SHIFTS_AND_THE_TWENTY_FOUR_OVER_TWENTY_THREE_ENERGY_WINDOW_FOR_GREEN_12.md`)和 [13/11 稿](../ARCHIVE.md) (`KEEPING_ONE_EXCEPTIONAL_SHIFT_AND_THE_THIRTEEN_OVER_ELEVEN_ENERGY_WINDOW_FOR_GREEN_12.md`)。令 \(d\mu(i)=f(i)di,\ K(i,j)=C(i-j)-1,\ r_t(i)=f(i+t)-1\)。在 \(L^2(\mu)\) 上有 \(K=\int r_t r_t^*dt\)。对 \(0\le g\le f,\ h=\int g,\ c_g(t)=\int g(i)f(i+t)di\)，固定一行给
\[
 \int_{E_*}c_g^3\le (B^2Uh^7)^{1/4}.
\]
在 \(K>1\) 上将各行的 \(4/3\) 次积分递减重排，再对三角形的三条二步路径用 Hölder，得到对任意 \(\mu(D)=h\) 的压缩 \(K_D\) 都有
\[
 \operatorname{tr} K_D^3\lesssim h^3+B^{3/4}x^{3/2}U^{1/8}h^{3/8}.
\]
取 \(B=R^{49},\ x=\rho R^{-50},\ R^{-1/100}\le\rho\le1,\ u=R^{50}U\)。对均匀质量至多固定常数倍 \(R^{-74/3}\) 的位移集 \(F\) 有
\[
 \int_F D_3(t)dt=\int_F\|Kr_t\|_2^2dt
       \lesssim R^{-51-3/10}(1+u^{2/21}).
\]
第 9、10 节在 \(R^{61/2}\) 处分层。低层用行质量及 Schatten 范数，高层用位移集的卷积。不假定截断核正半定。第 15 节在 \(2^j=R^{25/4}\) 附近仍有 \(1/60\) 的幂次余量。第 16 节使用质量 \(R^{-16}m^{-2/3}\) 的共享标签，\(m=2^{j+k}\le R^{21}\)。第 19 节单个秩一因子先分出与标签投影相邻的情形，其余情形利用常向量一端的五次矩。

更正早期尾界推导的一处条件。上述 24/23 稿和 147/142 稿第 3 节中，若只以 \(d_0\ge Bx,\ B^2x\ge1\) 解释 \(d_0^{-2/3}x\lesssim B^{4/3}x^{5/3}\)，条件偏弱。直接的充分条件为 \(B^2d_0x\ge1\)。也可用 \(d_0\ge Bx,\ B^2x^{4/3}\ge1\)，因两项比值至多 \(1/(B^2x^{4/3})\)。旧稿使用的具体尺度满足加强条件，本稿第 8 节明确使用后者，第 6 节给 \(B^2x^{4/3}=\rho^{4/3}R^{94/3}\)。指数结论不变，旧文件保留。

## 4. 高能量侧的补充观察

以下单独沿用[上一稿论文](../papers/Green12-pair-zh.pdf)第 5、7、9、15 节的抽样。设 \(f=V1_A,\ y=\int C^2,\ Y=\log y,\ d\sigma=C^2dt/y,\ L=\int\log C\,d\sigma\)。令 \(w=C/y,\ d(i)=\int f(i+p)w(p)dp,\ d\nu=d\,d\mu,\ D=\int\log d\,d\nu\)。取三点
\[
 d\Lambda(x_0,b,z)=\frac{w(b-x_0)w(z-x_0)}{d(x_0)}d\mu(x_0)d\mu(b)d\mu(z).
\]
记 \(U_0=I_\Lambda(b-x_0;z-x_0)\)，与第 2 节的积分 \(U\) 区分。令 \(\Pi\) 为 \(b-z\) 对均匀测度的相对熵，\(H_3,H_{bz}\) 分别为三点及后两点相对 \(\mu^3,\mu^2\) 的相对熵。按上一稿，
\[
 H_3=2(L-Y)-D,\qquad
 P=\int f(x_0+h)f(b+h)f(z+h)dh,\qquad
 W=E_\Lambda\log P=2L+U_0+D+K_P,\quad K_P\ge0.
\]
给定三点，按 \(P\) 的被积函数除以 \(P\) 抽 \(h\)。记联合律为 \(Q\)，位移边缘为 \(\tau\)，\(\ell=E_\tau\log C\)。所有条件分布仅在正质量支撑上定义。以 \(\mu_h(di)=f(i+h)d\mu(i)/C(h)\) 作比较，密度约去三项后
\[
 D_{\rm KL}(Q\Vert\sigma(dh)\mu_h^{\otimes3})=H_3+Y+\ell-W.
\]
参考分布投到 \(b,z\) 后为 \(C(b-z)d\mu(b)d\mu(z)/y\)。相对熵在投影下不增，且 \(C\) 是相对均匀测度的概率密度，故
\[
 H_3+Y+\ell-W\ge H_{bz}+Y-E_\Lambda\log C(b-z)\ge H_{bz}+Y-\Pi .
\]
整理得 \(\ell\ge2Y+U_0+2D+K_P+H_{bz}-\Pi\)。若 \(T<1,\ V\to\infty,\ (\log V)/Y\to67/8\)，上一稿第 15 节给 \(U_0/Y\to5/4,\ L/Y\to9/4,\ \Pi/Y\to0\)。因而 \(\ell/Y\ge13/4-o(1)\)。将本稿第 3 节的位移集换成全群并取 \(g=f,\ B=V\)，则 \(M_3=\int C^3\) 满足 \(M_3^4\le TV^2\)。用 \(C\) 作相对熵的变分测试，得到
\[
 D_{\rm KL}(\tau\Vert\sigma)\ge\ell+Y-\log M_3\ge(1/16-o(1))Y.
\]
又因 \(C\le V\)，分开 \(C<y^3\) 与其余部分，得到 \(\liminf\tau(C\ge y^3)\ge2/43\)。这要求按三点抽到的位移相对 \(\sigma\) 有相当偏离，尚不能排除该情形。此观察不参与低能量证明。

## 5. 检查与缺口

重验前一模块 445 份必要文件及其核验程序，按字节重建两版上一稿 PDF。新程序检查 228 个循环群输入、1626 个非空标签限制、72 个非空高值层和四个矩阵样例，并核算主要分数指数。两版逐页检查，压缩包内附标准输出与构建脚本。有限检查只用于查错。命令、版本、依赖和校验值见本模块恢复清单。历史项目只部分覆盖。

在 \(\alpha\to0\) 时，零位移已给 \(x\ge(B-1)^2/N\)，故小 \(o\) 判据要求 \(|A|/N^{99/148}\to\infty\)。在 \(|A|\asymp N^{3/5}\) 时必有 \(x\gtrsim\alpha^{1/2}\)，远高于本判据。后续若沿低能量方向推进，值得先查 \(2^j\) 在 \(R^{25/4}\) 附近时，受限三次迹是否能与相邻档的质量同时接近上界。若不能进一步分离这一档，单独改善其余层不会带来同等幅度的指数下降。
