# GitHub 使用导览：以 zero-to-ai-researcher 为案例

这份文档用 Vuk Rosić 的课程配套项目 [zero-to-ai-researcher](https://github.com/vukrosic/zero-to-ai-researcher) 做例子，把 GitHub 的主要使用方式讲一遍。读完你应该能回答：一个研究项目在 GitHub 上是怎么组织、怎么推进、怎么留下记录的。

## 0. 为什么研究者用 GitHub

- **版本管理**：每次修改都有记录，改错了可以回退，能看清“哪一步改了什么”。
- **公开协作**：Issue 记任务，Pull Request 做评审，Release 给版本存档。
- **可复现**：代码、课程、实验脚本、论文放在同一个仓库里，别人 clone 下来就能跑。
- **展示**：简历、申请材料、个人主页里放仓库链接，比口头说“我做过”有说服力。

## 1. Repository（仓库）

**是什么**：一个项目文件夹，加上这个文件夹的完整修改历史。GitHub 上每个仓库有一个名字、一个默认分支（通常叫 `main`）、一个 README。

**在 Vuk 项目里**：`zero-to-ai-researcher` 一个仓库同时装了三样东西：

| 路径 | 内容 |
|---|---|
| `_course/` | 12 个模块的课程（Markdown 讲义），从 Python 基础到 GLM-4 MoE |
| `experiments/exp1_...`、`exp2_...`、`exp3_...` | 三组实验：消融研究、学习率搜索、专家数搜索，每组都有脚本、结果 JSON 和曲线图 |
| `ai_research_paper.md`、`experiments/ai_research_paper.tex` | 论文草稿（Markdown + LaTeX） |
| `train_moe.py`、`models/`、`optimizers/muon.py` | 训练入口、模型和优化器实现 |

**你可以怎么用**：自己的研究项目一个仓库就够，建议目录：

```
my-paper/
├── README.md          # 项目说明
├── src/ 或 model.py   # 代码
├── experiments/       # 每个实验一个子文件夹，放脚本 + 结果
├── paper/             # LaTeX 论文
└── notes/             # 想法、会议记录
```

## 2. README（项目门面）

**是什么**：仓库首页自动展示的说明文件。别人打开你的仓库，第一眼看到的就是它。

**在 Vuk 项目里**：README 顶部是徽章和一句话定位，接着是“What You'll Learn”要点列表，然后是完整课程目录，每一章都是可点击的链接。

**你可以怎么用**：README 写清四件事——这是什么、怎么跑、结果长什么样、文件在哪。做研究项目时，把主结果表或主图直接放进 README 很加分。

## 3. Commit（提交）

**是什么**：一次保存点，记录“改了哪些文件 + 一句说明”。仓库的历史就是一串 commit。

**在 Vuk 项目里**：课程每加一章、实验每更新一次结果，都是一次 commit。

**本仓库实例**：看 [提交历史](../../commits/main)，前 5 次提交分别只做一件事：初始化、加导览、加实验脚本、加 CI 模板、加课程地图；之后是 PR #2 带来的 tanh 提交和合并提交，以及一次文档编号修正。

**习惯建议**：
- 一次提交只做一件事（改代码和改论文分开）
- 说明写“做了什么”，例如 `feat: 增加 tanh 激活对比`，别写 `update`
- 大文件（数据集、模型权重）不要进仓库，用 `.gitignore` 排除

## 4. Branch（分支）

**是什么**：从主线分出来的一条独立开发线。在分支上随便改，不影响 `main`；改好了再合并回去。

**在 Vuk 项目里**：做新实验时开一个分支，比如 `exp2-lr-search`，实验稳定后再合回主线。

**本仓库实例**：PR #2 来自分支 `feature/add-tanh`，在分支上加了 tanh 激活，合并后删除分支。

## 5. Pull Request（PR，拉取请求）

**是什么**：请求把你的分支合并回主线。合并前可以在 PR 页面逐行看改动、留评论、要求修改。

**在 Vuk 项目里**：论文或代码的重要改动走 PR，相当于一次“合并前的评审”。

**本仓库实例**：看 [PR #2](../../pull/2)。它的描述里写了 `Closes #1`，所以合并后 Issue #1 自动关闭。这是 GitHub 最常用的联动写法。

## 6. Issue（议题）

**是什么**：任务、问题、bug 的追踪卡片。可以加标签（label）、指派负责人（assignee）、关联里程碑（milestone），在 PR 里写 `Closes #1` 就能自动关闭。

**在 Vuk 项目里**：可以把“复现 exp2 的学习率搜索”“给 exp3 加一组专家数”这样的任务各开一个 Issue，做完关掉，项目进度一目了然。

**本仓库实例**：[Issue #1](../../issues/1)，内容是“给小实验增加 tanh 激活对比”，由 PR #2 关闭。

## 7. Fork / Star / Watch

| 操作 | 含义 | 什么时候用 |
|---|---|---|
| **Fork** | 把别人的仓库复制一份到自己名下 | 想改别人的项目、基于它做自己的实验 |
| **Star** | 收藏 / 点赞 | 标记“这个项目有用”，也相当于给作者投票 |
| **Watch** | 订阅通知 | 关注某个仓库的更新和 Issue 动态 |

**在 Vuk 项目里**：想跟着课程做练习，先 Fork `zero-to-ai-researcher`，在自己的副本里改，不会动到原仓库。

## 8. Release 与 Tag（版本）

**是什么**：给某个提交打上版本号标签（tag），再发布一个 Release，附上更新说明和下载链接。

**在 Vuk 项目里**：论文投出去或实验冻结时，打个 `v1.0` 的 tag，审稿人、合作者看到的永远是同一份代码。

**本仓库实例**：[v0.1.0](../../releases/tag/v0.1.0)。

## 9. GitHub Actions（自动化 / CI）

**是什么**：放在 `.github/workflows/*.yml` 里的自动化脚本。每次 push 或 PR 时自动运行，比如跑测试、跑实验脚本、生成图表。

**在 Vuk 项目里**：可以用它每次提交后自动跑一遍小实验，确认代码没坏。

**本仓库实例**：`ci/ci.yml` 是工作流模板（push / PR 时自动运行 `demo/tiny_experiment.py`）。因为演示授权没有 `workflow` 权限，模板没有直接放进 `.github/workflows/`；在网页上新建同名文件即可启用。

## 10. GitHub Pages（静态网站）

**是什么**：把仓库里的 `docs/` 目录（或专门分支）变成一个公开网站，适合做项目主页、论文主页。

**在 Vuk 项目里**：他的研究索引页就是用类似方式发布的。

**本仓库实例**：`docs/` 目录可以直接设为 Pages 源。

## 11. .gitignore 与 LICENSE

- **`.gitignore`**：列出不该进仓库的文件（缓存、数据、密钥）。**千万别把 API key、密码提交上去**，一旦提交到公开仓库就等于公开了。
- **LICENSE**：开源许可证。Vuk 的仓库用 MIT，意味着别人可以自由使用和修改，保留版权声明即可。

## 12. Projects / Wiki / Discussions（了解即可）

- **Projects**：看板，把 Issue 按“待做 / 进行中 / 已完成”排成列。
- **Wiki**：仓库的补充文档。
- **Discussions**：论坛式讨论区。

## 把 Vuk 的四步流程放进 GitHub

Vuk 在《Writing an ICML Paper Together》里的四步流程，和 GitHub 功能一一对应：

| Vuk 的步骤 | 产出 | GitHub 里怎么放 |
|---|---|---|
| 1. 文献调研与想法 | 想法笔记 | 每个想法开一个 Issue；笔记放 `notes/` |
| 2. 搭基线与基准 | 基线代码 | `experiments/exp1_baseline/` |
| 3. 搜索一个发现 | 实验脚本 + 结果 | `experiments/exp2_.../`，每次运行一份 JSON + 图 |
| 4. 写论文 | LaTeX / Markdown | `paper/` 或 `ai_research_paper.tex`，改动用 PR 评审 |
| 投稿前冻结 | 版本快照 | tag + Release |

对照 `zero-to-ai-researcher`：`_course/` 对应学习，`experiments/exp1~3/` 对应第 2–3 步，`ai_research_paper.tex` 对应第 4 步，整个仓库就是一份可复现的研究记录。

## 术语速查表

| 英文 | 中文 | 一句话 |
|---|---|---|
| repository | 仓库 | 项目文件夹 + 历史 |
| README | 说明文件 | 仓库首页 |
| commit | 提交 | 一次保存点 |
| branch | 分支 | 独立开发线 |
| merge | 合并 | 把分支并回主线 |
| pull request | 拉取请求 | 请求合并，附带评审 |
| issue | 议题 | 任务 / 问题卡片 |
| fork | 复刻 | 复制别人的仓库到自己名下 |
| clone | 克隆 | 把仓库下载到本地 |
| push / pull | 推送 / 拉取 | 本地与远程同步 |
| release / tag | 发布 / 标签 | 版本快照 |
| workflow | 工作流 | Actions 的自动化脚本 |
| Pages | 页面 | 仓库变网站 |
| license | 许可证 | 别人能怎么用你的代码 |
