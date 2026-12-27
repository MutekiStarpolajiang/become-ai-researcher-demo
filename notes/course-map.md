# Vuk 课程地图：zero-to-ai-researcher

来源：[vukrosic/zero-to-ai-researcher](https://github.com/vukrosic/zero-to-ai-researcher)。一个仓库里装了三部分：`_course/` 课程讲义、`experiments/` 三组实验、论文草稿。

## 课程 12 个模块

| 模块 | 主题 | 内容 | 链接 |
|---|---|---|---|
| 00 | 开始 | 课程介绍与学习理念 | [00_start_here](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/00_start_here) |
| 01 | Python 基础 | 9 课：变量、控制流、数据结构、文件、异常、OOP、高级特性、NumPy/Pandas、最佳实践 | [01_python_beginner_lessons](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/01_python_beginner_lessons) |
| 02 | 数学不吓人 | 函数、导数、梯度、向量、矩阵 | [02_math_not_scary](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/02_math_not_scary) |
| 03 | PyTorch 基础 | 张量创建、加法、矩阵乘、转置、变形、索引、拼接、特殊张量、分词与嵌入 | [03_pytorch_fundamentals](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/03_pytorch_fundamentals) |
| 04 | 从零实现神经元 | 神经元、线性步骤、激活、Python 实现、预测、损失、学习 | [04_neuron_from_scratch](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/04_neuron_from_scratch) |
| 05 | 激活函数 | ReLU、Sigmoid、Tanh、SiLU、SwiGLU、Softmax | [05_activation_functions](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/05_activation_functions) |
| 06 | 从零实现神经网络 | 网络结构、层、实现、链式法则、梯度、反向传播 | [06_neural_network_from_scratch](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/06_neural_network_from_scratch) |
| 07 | 注意力机制 | 注意力概念、自注意力、QKV 打分、加权、多头、代码实现 | [07_attention_mechanism](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/07_attention_mechanism) |
| 08 | Transformer 前馈层 | FFN、MoE、专家、门控、组合、Transformer 里的 MoE、DeepSeek MLP | [08_transformer_feedforward](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/08_transformer_feedforward) |
| 09 | 搭建 Transformer | 整体架构、RoPE、Transformer block、最终线性层、完整代码、训练 | [09_building_a_transformer](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/09_building_a_transformer) |
| 10 | DeepSeek 潜在注意力 | 什么是潜在注意力、DeepSeek 注意力架构、代码实现 | [10_deepseek_latent_attention](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/10_deepseek_latent_attention) |
| 11 | GLM-4 MoE | 重访 MoE、GLM-4 MoE 架构、代码实现 | [11_glm4_moe](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/_course/11_glm4_moe) |

## 三组实验（课程学完后的实战）

| 目录 | 做什么 | 产出 |
|---|---|---|
| [exp1_simplified_ablation_study](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/experiments/exp1_simplified_ablation_study) | 简化消融研究：对比不同模型组件 | 1500 步训练结果 JSON、损失曲线图、LaTeX 表 |
| [exp2_deepseek_attn_mlp_lr_search](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/experiments/exp2_deepseek_attn_mlp_lr_search) | DeepSeek 注意力 + MLP 的学习率搜索 | 4 个学习率的结果、推荐配置、HellaSwag 基准 |
| [exp3_deepseek_attn_glm4_moe_lr_expert_search](https://github.com/vukrosic/zero-to-ai-researcher/tree/main/experiments/exp3_deepseek_attn_glm4_moe_lr_expert_search) | DeepSeek 注意力 + GLM-4 MoE 的学习率与专家数联合搜索 | 最优配置、训练曲线、完整报告 |

## 论文与核心代码

| 文件 | 内容 |
|---|---|
| [ai_research_paper.md](https://github.com/vukrosic/zero-to-ai-researcher/blob/main/ai_research_paper.md) | 论文草稿（Markdown） |
| [experiments/ai_research_paper.tex](https://github.com/vukrosic/zero-to-ai-researcher/blob/main/experiments/ai_research_paper.tex) | 论文 LaTeX 源文件 |
| [train_moe.py](https://github.com/vukrosic/zero-to-ai-researcher/blob/main/train_moe.py) | 训练入口 |
| [models/moe_llm.py](https://github.com/vukrosic/zero-to-ai-researcher/blob/main/models/moe_llm.py) | MoE 语言模型 |
| [optimizers/muon.py](https://github.com/vukrosic/zero-to-ai-researcher/blob/main/optimizers/muon.py) | Muon 优化器实现 |

## 建议的学习顺序

1. **打底（模块 01–03）**：Python、数学、PyTorch，跳过已经会的部分
2. **从零实现（模块 04–06）**：神经元 → 激活函数 → 神经网络与反向传播
3. **Transformer（模块 07–09）**：注意力 → 前馈与 MoE → 完整 Transformer
4. **前沿架构（模块 10–11）**：DeepSeek 潜在注意力、GLM-4 MoE
5. **做实验（exp1 → exp2 → exp3）**：先复现，再改配置、看结果、写报告
6. **写论文**：对照 `ai_research_paper.tex` 的章节结构

## 怎么在 GitHub 上跟这个项目

- **Fork**：把仓库复制到自己名下，在自己的副本里改课程笔记和实验
- **Issue**：每学完一章或发现一个错误，开一个 Issue 记录
- **分支**：做自己的实验时开 `exp/my-lr-search` 这样的分支
- **Pull Request**：改动整理好后合回自己的 `main`
