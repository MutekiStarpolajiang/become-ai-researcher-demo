# 一次完整协作流程实录

这份文档记录本仓库实际走完的一次流程：**Issue → 分支 → 提交 → Pull Request → 合并 → Release**。每一步都在 GitHub 上真实发生过，可以点进去看。

## 第 0 步：把仓库弄到本地

```bash
git clone https://github.com/<你的用户名>/become-ai-researcher-demo.git
cd become-ai-researcher-demo
```

第一次使用 git 需要设置身份（写进 `~/.gitconfig`）：

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

## 第 1 步：开 Issue，把任务写下来

在仓库网页点 **Issues → New issue**，标题写清楚要做什么，例如：

> 给小实验增加 tanh 激活对比

正文写背景、验收标准。本仓库的实例：[Issue #1](../../issues/1)。

## 第 2 步：开分支

```bash
git switch -c feature/add-tanh
```

分支名用 `feature/xxx`、`fix/xxx`、`exp/xxx` 这类前缀，一看就知道在做什么。

## 第 3 步：改代码，提交，推送

```bash
# 修改 demo/tiny_experiment.py ...
git status                 # 看改了哪些文件
git add demo/tiny_experiment.py
git commit -m "feat: 支持 tanh 激活并加入对比"
git push -u origin feature/add-tanh
```

`-u` 只在第一次推送分支时需要，之后直接 `git push`。

## 第 4 步：开 Pull Request

推送后 GitHub 会在仓库首页提示 **Compare & pull request**，点进去：

- 标题写清楚改了什么
- 描述里写 `Closes #1`——合并后 Issue #1 会自动关闭
- 右边可以指定 reviewer

本仓库的实例：[PR #2](../../pull/2)。

## 第 5 步：评审与合并

在 PR 的 **Files changed** 页面逐行看改动、留评论。确认没问题后点 **Merge pull request**。三种合并方式：

| 方式 | 效果 |
|---|---|
| Create a merge commit | 保留分支上的每次提交，再加一个合并提交 |
| Squash and merge | 把分支上的多次提交压成一次，历史更干净 |
| Rebase and merge | 把分支提交接到主线上，历史是一条直线 |

合并后可以点 **Delete branch** 删掉已合并的分支。

## 第 6 步：同步本地主线

```bash
git switch main
git pull
```

## 第 7 步：打标签，发 Release

```bash
git tag -a v0.1.0 -m "演示版 v0.1.0"
git push origin v0.1.0
```

然后到网页 **Releases → Draft a new release**，选标签、写更新说明、发布。

本仓库的实例：[v0.1.0](../../releases/tag/v0.1.0)。

## 常用命令速查

| 想做什么 | 命令 |
|---|---|
| 看状态 | `git status` |
| 看改动 | `git diff` |
| 看历史 | `git log --oneline --graph` |
| 加全部改动 | `git add -A` |
| 提交 | `git commit -m "说明"` |
| 开分支 | `git switch -c 分支名` |
| 切分支 | `git switch 分支名` |
| 推送 | `git push` |
| 拉取 | `git pull` |
| 撤销还没提交的修改 | `git restore 文件名` |

## 新手最常见的三个坑

1. **直接在 `main` 上改**：养成“先开分支再动手”的习惯，改坏了随时能丢。
2. **提交了大文件或密钥**：数据集、模型权重、API key 不要进仓库；一旦推到公开仓库，密钥要立刻作废重发。
3. **commit 说明写 `update`**：三个月后自己也看不懂。写清楚“改了什么、为什么”。
