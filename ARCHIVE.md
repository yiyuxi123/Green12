# 历史分卷 · Research archive

[Home](README.md) · [Papers](PAPERS.md) · [Reproduction](REPRODUCE.md) · [GitHub Release](https://github.com/yiyuxi123/Green12/releases/tag/v2026.12.27)

本版分为 18 个独立归档，合计 210,571 个文件条目，约 1.63 GB，展开后约 14.62 GB。相同内容在不同数学构造中可能有多个路径。先读近期研究，可只下载 **05**。早期手稿配套的程序集中在 **03**，其数值输入和证据另存于下表后 13 卷。

The 18 standalone archives hold 210,571 paths. Compressed size is 1.63 GB and file contents total 14.62 GB before filesystem overhead. These are path counts. Some entries share content. For the recent research start with **05**. Download only the volumes needed for a specific investigation.

- [NOTES.tsv](NOTES.tsv) 收录 5,971 个 Markdown 路径与标题 · searchable list of Markdown notes.
- [CONTENTS.tsv.gz](CONTENTS.tsv.gz) 是完整分卷索引 · volume, exported SHA-256, byte count and original relative path for each member.
- [ASSETS.sha256](ASSETS.sha256) 给出 18 卷 SHA-256 · checksums for the standalone downloads.

## 下载 · Downloads

| 分卷 · Volume | 条目 · Files | MB | 内容 · Contents |
|---|---:|---:|---|
| [01-frontier](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-01-frontier.tar.xz) | 41 | 4.01 | 早期问题整理、专题校验及嵌套档案 · Early handoff and nested packages |
| [02-notes](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-02-notes.tar.xz) | 4,241 | 6.79 | 历史证明、失败尝试与阶段记录 · Historical mathematical notes |
| [03-programs](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-03-programs.tar.xz) | 9,719 | 10.27 | 研究程序与表格 · Python, C++ and small tables |
| [04-g1004-1039](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-04-g1004-1039.tar.xz) | 396 | 45.96 | G1004–G1039 证明、程序和记录 · Proofs and checks |
| [05-late-notes](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-05-late-notes.tar.xz) | 1,678 | 7.53 | 11–12 月工作稿及四份关联清单 · Later notes and four scoped manifests |
| [arrays-01](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-arrays-01.tar.xz) | 67 | 148.12 | 数组与压缩数值输入 · Arrays and compressed numerical inputs |
| [arrays-02](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-arrays-02.tar.xz) | 1 | 52.68 | 数组与压缩数值输入 · Arrays and compressed numerical inputs |
| [arrays-03](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-arrays-03.tar.xz) | 1,684 | 246.73 | 数组与压缩数值输入 · Arrays and compressed numerical inputs |
| [arrays-04](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-arrays-04.tar.xz) | 1,195 | 82.01 | 数组与压缩数值输入 · Arrays and compressed numerical inputs |
| [counts-01](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-counts-01.tar.xz) | 43,898 | 172.36 | 计数表、分布与分区数据 · Counts and sectors |
| [counts-02](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-counts-02.tar.xz) | 29,722 | 134.42 | 计数表、分布与分区数据 · Counts and sectors |
| [counts-03](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-counts-03.tar.xz) | 76,221 | 137.63 | 计数表、分布与分区数据 · Counts and sectors |
| [counts-04](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-counts-04.tar.xz) | 373 | 0.56 | 计数表、分布与分区数据 · Counts and sectors |
| [evidence-01](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-evidence-01.tar.xz) | 8,444 | 115.87 | 计算证据、检查结果与诊断 · Certificates and diagnostic data |
| [evidence-02](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-evidence-02.tar.xz) | 8,682 | 96.59 | 计算证据、检查结果与诊断 · Certificates and diagnostic data |
| [evidence-03](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-evidence-03.tar.xz) | 4,484 | 126.34 | 计算证据、检查结果与诊断 · Certificates and diagnostic data |
| [evidence-04](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-evidence-04.tar.xz) | 2,679 | 124.32 | 计算证据、检查结果与诊断 · Certificates and diagnostic data |
| [evidence-05](https://github.com/yiyuxi123/Green12/releases/download/v2026.12.27/Green12-evidence-05.tar.xz) | 17,046 | 117.76 | 计算证据、检查结果与诊断 · Certificates and diagnostic data |

## 检索和解压 · Find a file

例如要查找单一密度归约的工作稿，可用以下命令。第一条命令搜索笔记，第二条搜索全部路径。第三条只解压该主题所在的第 05 卷。建议在新建的空目录下操作。

```sh
grep -i 'SHRINKING_DENSITY_TEST' NOTES.tsv
gzip -cd CONTENTS.tsv.gz | grep -i 'SHRINKING_DENSITY_TEST'
mkdir -p history
tar -xJf volumes/Green12-05-late-notes.tar.xz -C history
```

For all the data, allow at least 20 GB free. Put the 18 downloads in `volumes/`, check them with `python3 -B verify.py --assets volumes`, then extract the desired volumes into the same fresh directory. Retain their relative paths. The repository uses `papers/` for convenient browsing. See [the reproduction guide](REPRODUCE.md) for the older PDF paths.

## 范围与边界 · Scope

研究快照截至 2026-12-27。历史稿包括辅助图族、旧界、失败路线和被后稿修正的论证。文中写作当时的外界状态只作历史记录。请以对应论文、勘误和原始文献核对引用。检查通过不表示一般问题已解决。

保留数学正文、源码、有限检查、反例记录和相关数据。发布副本替换本机路径及私人会话标识，剔除跨项目状态、机器管理脚本、个人配置、缓存、编译产物与第三方文献原件。早期嵌套包重新封装。部分旧哈希和脚本路径指向本地原件。此版本覆盖筛选出的研究档案，未验证全部早期环境的完整恢复。

This snapshot preserves mathematical work, failed approaches, examples and evidence. It excludes unrelated projects, private context, local administration and third-party paper files. Local paths and conversation identifiers were removed or replaced. Early nested packages were repacked. Earlier paths and checksums inside the records can refer to the original versions. Use the supplied indexes for the exported files. A complete replay of every historical environment has not been established.

**请先阅读再运行历史程序。** 部分历史脚本会创建或修改文件。优先使用论文包内的有限检查。Review old programs before running them in an isolated working directory.
