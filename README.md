# Green12 · Green 第 12 题

**有限阿贝尔群中的十点 Möbius 梯图计数**  
Counting the ten-vertex Möbius ladder in finite abelian groups

[中文主稿](papers/Green12-zh.pdf) · [English manuscript](papers/Green12-en.pdf) · [19 组论文与源码](PAPERS.md) · [复现说明](REPRODUCE.md) · [分卷索引](ARCHIVE.md) · [Release](https://github.com/yiyuxi123/Green12/releases/tag/v2026.12.27)

> **2026-12-27 研究快照。** 本项目给出若干部分结果，尚未得到一般证明或反例。文稿待独立审阅。  
> **Research snapshot, 27 December 2026.** The manuscripts present partial results. The project has no proof or counterexample in full generality. Independent review is pending.

## 问题 · The question

设 $G$ 为 $N$ 阶有限阿贝尔群，$A$ 为其子集，密度为 $\alpha=|A|/N$。对每个 $i\in\mathbb Z/5\mathbb Z$，要求 $x_i+y_i, x_i+y_{i+1}, x_i+y_{i+2}$ 同时落在 $A$ 中。令 $X$ 为所有合法有序十元组的个数，允许重复。[Ben Green 的第 12 题](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=9)询问下式是否对所有 $G,A$ 成立。

For a subset $A$ of density $\alpha$ in a finite abelian group of order $N$, count ordered ten-tuples satisfying all fifteen sum conditions above, with repetitions allowed. Does one always have

$$
X \geq N^{10}\alpha^{15}\,?
$$

## 主要结果 · Main results

| 范围 · Scope | 稿件中的结论 · Result in the manuscripts | 依据 · Read |
|---|---|---|
| 稠密端 · Dense sets | $\alpha\ge 1/14$ 时达到目标 · Target holds | [主稿](papers/Green12-zh.pdf) · [Proof notes](notes/dense.md) |
| 群阶 · Group order | $N\le 2338$ 时所有密度 · Every density | [补篇](papers/Green12-order-zh.pdf) · [EN](papers/Green12-order-en.pdf) |
| 全密度 · All densities | $X\ge N^{10}\alpha^{77/5}$，指数仍高于目标 $15$ · Weaker exponent | [证明](notes/entropy.md) · [EN](papers/Green12-entropy-en.pdf) |
| 临界规模 · Critical size | 可归约到略高于 $2^{1/10}N^{3/5}$ 的一个指定大小 · Equivalent single-size test | [定理三及第 5 节](notes/critical.md) · [EN, §6](papers/Green12-en.pdf) |
| 高能量 · High energy | $T^{11}V^8\ge y^{67}$ | [中文](papers/Green12-pair-zh.pdf) · [EN](papers/Green12-pair-en.pdf) |
| 低能量 · Low energy | $\alpha\to 0$ 且 $y-1=o(\alpha^{50/49})$ 时最终达到目标 · Eventual bound | [中文](papers/Green12-local-zh.pdf) · [EN](papers/Green12-local-en.pdf) |

非空集合的计数比、密度倒数和归一化加法能量分别记为

$$
T=\frac{X}{N^{10}\alpha^{15}},\qquad V=\frac{1}{\alpha},\qquad
y=\frac{N}{|A|^4}\sum_{h\in G}|A\cap(A-h)|^2.
$$

The last two rows use the count ratio, reciprocal density and normalized additive energy defined above for nonempty sets. The empty case is immediate.

## 尚缺什么 · Remaining gap

临界规模的归约仍要求对每个充分大的群中**所有**指定大小的集合给出定量下界。仅靠行、列重复的构型已能给出主项，但不能保证归约要求的额外贡献。新的[平移重合估计](notes/profile.md)和[共同起点估计](notes/origin.md)分别处理了带有额外分布条件的情形。

The critical-size test still requires a quantitative lower bound for **every** set of the prescribed size. Repeated rows and columns recover the leading term, but that contribution alone cannot supply the necessary margin. See the latest [overlap](papers/Green12-profile-en.pdf) and [common-origin](papers/Green12-origin-en.pdf) manuscripts for conditional improvements.

## 如何使用 · How to use this archive

1. [论文目录](PAPERS.md)按计数下界、能量与平移、归约与模型分组。主稿之后的结果以对应补篇为准。旧能量推导的符号勘误见[修正记录](notes/energy.md)。
2. [复现说明](REPRODUCE.md)列出 Python 核验方法。[重放记录](CHECKS.json)覆盖 19 组论文的有限检查。数学推理和计算归约仍需独立审查。
3. [研究档案](ARCHIVE.md)收录分卷文件、校验值和检索方法。历史笔记保留失败尝试、反例、被修正的论证和撰写时的文献判断。外部核查范围见[2026-12-27 记录第 4 节](notes/order.md)。本项目不主张首证。

Start with the [paper guide](PAPERS.md), then [run the checks](REPRODUCE.md). The [archive guide](ARCHIVE.md) explains the historical volumes. Earlier attempts include counterexamples to auxiliary claims and arguments superseded by later corrections. Literature notes are dated observations. No priority claim is made.

本项目使用了 OpenAI Codex 辅助研究、计算核验和文稿整理。  
OpenAI Codex assisted with research, computational checks and manuscript preparation.
