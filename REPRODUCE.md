# 核验与复现 · Verification and reproduction

[Home](README.md) · [Papers](PAPERS.md) · [Archive](ARCHIVE.md)

## 1. 校验文件 · Verify files

在仓库根目录运行。使用 Python 3.9 或更新版本的标准库，启用断言。若只校验仓库，不需要下载历史卷。

Run from the repository root with Python 3.9+ and assertions enabled. The standard library is sufficient. The first command checks repository payloads without executing bundled research programs.

```sh
python3 -B verify.py
python3 -B verify.py --papers
```

第二条命令逐包检查 ZIP，在临时目录中解压并运行每包的 `verify.py`。主稿核对四份脚本和 `expected.json` 中的输出，其他包与各自的 `expected.txt` 逐字节比对。核验前可先审阅包内源代码。不要加 `-O`，也不要设置 `PYTHONOPTIMIZE`。不需要联网。个别数值检查依赖浮点计算，平台差异可能影响输出。

The second command runs the 19 verification programs in separate temporary directories. Review the scripts first. The main package checks four scripts and their recorded outputs. The supplements compare standard output against the bundled text files. Leave `PYTHONOPTIMIZE` unset. Some numerical comparisons use floating-point tolerances.

成功时最后一行应为 `All 19 packages passed their finite checks.` [CHECKS.json](CHECKS.json) 记录本次在 macOS、Python 3.9.6 下重放得到的源码包和标准输出摘要。可写入一个新文件进行对照。

```sh
python3 -B verify.py --papers --report local-checks.json
diff -u CHECKS.json local-checks.json
```

These checks cover the finite computations in the manuscripts. They do not certify the analytic steps, establish priority, or replay all historical experiments.

## 2. 单篇与排版 · One paper and its typesetting

以群阶补篇为例。建议在新目录中解压。其余论文可在[目录](PAPERS.md)中选择对应 ZIP。

```sh
unzip papers/Green12-order-sources.zip -d example
cd example/Green12-order
python3 -B verify.py > local-output.txt
diff -u expected.txt local-output.txt
python3 -B build.py --cached
```

最后一步另需 Tectonic、相应的 TeX 缓存和字体。原环境采用 Tectonic 0.17.0。参阅每包 README 中的工具版本与构建选项。缺少缓存时按包内说明准备所需资源。排版环境变化可能影响 PDF 的分页和字节内容。

The last step is optional and requires Tectonic, fonts and a populated TeX cache. See the individual README files for build details. The archived PDF files are the reference copies. The archive check below also runs from the repository root.

## 3. 历史数据 · Historical data

从 [Release](https://github.com/yiyuxi123/Green12/releases/tag/v2026.12.27) 下载全部 18 个分卷到同一个目录，如 `volumes/`。各卷可独立解压。完整核验用

```sh
python3 -B verify.py --assets volumes
```

若只需要部分卷，可以在 [ASSETS.sha256](ASSETS.sha256) 中查阅对应的 SHA-256。若要还原晚期笔记中指向论文的旧相对路径，解压后从仓库根目录运行

```sh
python3 -B - <<'PY'
from pathlib import Path
import shutil
day26 = {"Green12", "Green12-cosets", "Green12-entropy", "Green12-exchange"}
for path in Path("papers").iterdir():
    stem = path.name.rsplit("-", 1)[0]
    day = "20261226" if stem in day26 else "20261227"
    target = Path("history/output/pdf/Green12-" + day) / path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        shutil.copyfile(path, target)
PY
```

Historical scripts assume different environments, including NumPy, C++ toolchains and local paths. Some create or replace files. Read them before use and run only the chosen checks in a disposable directory. Sanitized snapshots can refer to original hashes or paths that deliberately remain local. The current manuscript packages are the recommended reproducibility entry point.
