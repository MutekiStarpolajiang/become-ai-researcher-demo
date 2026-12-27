# Become AI Researcher · GitHub 演示仓库

以 Vuk Rosić（武克）的课程配套项目 [zero-to-ai-researcher](https://github.com/vukrosic/zero-to-ai-researcher) 为案例，演示 **GitHub 怎么承载一个完整的研究项目**：课程、代码、实验、论文都放在一个仓库里完成。

这个仓库本身也是演示材料：它的提交历史、Issue、Pull Request、Release 都是真实操作出来的，可以对照着看。

## 这个仓库演示了什么

| GitHub 功能 | 在本仓库里的实例 |
|---|---|
| Repository（仓库） | 你正在看的这个页面 |
| README（项目门面） | 本文件 |
| Commit（提交） | [提交历史](../../commits/main) 里的 6 次提交，每次只做一件事 |
| Issue（任务 / 问题） | [#1 给小实验增加 tanh 激活对比](../../issues/1) |
| Branch + Pull Request | [PR #2](../../pull/2)：从 `feature/add-tanh` 分支合并到 `main` |
| Release（版本） | [v0.1.0](../../releases/tag/v0.1.0) |
| GitHub Actions（CI） | 模板见 [`ci/ci.yml`](ci/ci.yml)，启用方法见下文 |
| GitHub Pages（网站） | `docs/` 目录可直接作为 Pages 源 |

## GitHub 的六个核心概念（先记这六个）

| 概念 | 一句话 | 在 Vuk 仓库里的对应物 |
|---|---|---|
| Repository 仓库 | 项目文件夹 + 完整修改历史 | `zero-to-ai-researcher` 整个项目 |
| Commit 提交 | 一次带说明的保存点 | 每次改课程 / 代码 / 论文的提交 |
| Branch 分支 | 一条独立的开发线 | 准备新实验时开的分支 |
| Pull Request | 请求把分支合并回主线，附带评审 | 论文 / 代码改动合并前的检查 |
| Issue 议题 | 任务、问题、bug 的追踪卡片 | “复现 exp2 的 lr 搜索”这类任务 |
| Fork / Star | 复制别人的仓库 / 收藏 | 把 Vuk 的仓库 Fork 到自己名下再改 |

更详细的导览见 [`docs/01-github-tour.md`](docs/01-github-tour.md)，一次完整的协作流程实录见 [`docs/02-workflow.md`](docs/02-workflow.md)。

## 仓库结构

```
become-ai-researcher-demo/
├── README.md              # 项目门面（本文件）
├── docs/
│   ├── 01-github-tour.md  # GitHub 主要使用方式导览（以 zero-to-ai-researcher 为案例）
│   └── 02-workflow.md     # 一次完整协作流程实录：Issue → 分支 → PR → 合并 → Release
├── notes/
│   └── course-map.md      # Vuk 课程 12 个模块 + 3 个实验的中文地图
├── demo/
│   └── tiny_experiment.py # 5 秒 CPU 小实验：tiny MLP 上的激活函数对比
├── ci/
│   └── ci.yml             # GitHub Actions 工作流模板
├── LICENSE                # MIT 许可证
└── .gitignore
```

## 跑一下小实验

```bash
python demo/tiny_experiment.py
# 自定义激活函数、种子数、步数
python demo/tiny_experiment.py --activation relu gelu tanh --seeds 3 --steps 600
```

只依赖 `numpy`，CPU 几秒跑完。输出是一张 Markdown 表格：

| 激活函数 | 最终 MSE (mean ± std) | 用时 |
|---|---|---|
| relu | 见运行结果 | — |
| gelu | 见运行结果 | — |
| tanh | 见运行结果 | — |

## 启用 GitHub Actions（可选）

本仓库的 `ci/ci.yml` 是一份工作流模板。想让它真正跑起来：

1. 在 GitHub 网页上点 **Add file → Create new file**
2. 文件名填 `.github/workflows/ci.yml`，内容粘贴 `ci/ci.yml`
3. 提交后到 **Actions** 标签页看运行结果

## 来源与致谢

- 案例项目：[vukrosic/zero-to-ai-researcher](https://github.com/vukrosic/zero-to-ai-researcher)（课程 + 实验 + 论文）
- 科研流程：[vukrosic/research-with-ai](https://github.com/vukrosic/research-with-ai)（从空文件夹到 ICML 论文的提示词）
- 社区主页：[vukrosic/become-ai-researcher](https://github.com/vukrosic/become-ai-researcher)
