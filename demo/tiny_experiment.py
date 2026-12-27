#!/usr/bin/env python3
"""5 秒 CPU 小实验：tiny MLP 回归任务上的激活函数对比。

思路来自 Vuk Rosić 的 "5-10 second experiments"：先用极小的实验把现象看清楚，
再决定要不要花算力跑大规模训练。

用法:
    python demo/tiny_experiment.py
    python demo/tiny_experiment.py --activation relu gelu tanh --seeds 3 --steps 600
"""
import argparse
import time

import numpy as np


def make_data(n=256, seed=0):
    """玩具回归任务：y = sin(x1) + 0.5 * x2^2，x 在 [-2, 2] 均匀采样。"""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-2.0, 2.0, size=(n, 2))
    y = np.sin(x[:, :1]) + 0.5 * x[:, 1:2] ** 2
    return x, y


def act(name, z):
    """返回 (激活值, 对 z 的导数)。"""
    if name == "relu":
        return np.maximum(z, 0.0), (z > 0).astype(float)
    if name == "gelu":
        # tanh 近似版 GELU
        c = np.sqrt(2.0 / np.pi)
        t = np.tanh(c * (z + 0.044715 * z ** 3))
        out = 0.5 * z * (1.0 + t)
        grad = 0.5 * (1.0 + t) + 0.5 * z * (1.0 - t ** 2) * c * (1.0 + 3 * 0.044715 * z ** 2)
        return out, grad
    if name == "tanh":
        t = np.tanh(z)
        return t, 1.0 - t ** 2
    raise ValueError(f"未知激活函数: {name}")


def train(activation, seed=0, steps=600, hidden=32, lr=0.05):
    """2 层 MLP，全批量 Adam，手写反向传播。返回最终 MSE。"""
    x, y = make_data(seed=seed)
    rng = np.random.default_rng(seed)
    w1 = rng.normal(0.0, np.sqrt(2.0 / 2), size=(2, hidden))
    b1 = np.zeros((1, hidden))
    w2 = rng.normal(0.0, np.sqrt(2.0 / hidden), size=(hidden, 1))
    b2 = np.zeros((1, 1))
    params = [w1, b1, w2, b2]
    m = [np.zeros_like(p) for p in params]
    v = [np.zeros_like(p) for p in params]
    beta1, beta2, eps = 0.9, 0.999, 1e-8
    n = x.shape[0]
    loss = float("nan")
    for t in range(1, steps + 1):
        z1 = x @ w1 + b1
        h, dh_dz = act(activation, z1)
        yhat = h @ w2 + b2
        err = yhat - y
        loss = float(np.mean(err ** 2))
        dy = 2.0 * err / n
        grads = [
            x.T @ (dy @ w2.T * dh_dz),
            (dy @ w2.T * dh_dz).sum(axis=0, keepdims=True),
            h.T @ dy,
            dy.sum(axis=0, keepdims=True),
        ]
        for i, (p, g) in enumerate(zip(params, grads)):
            m[i] = beta1 * m[i] + (1 - beta1) * g
            v[i] = beta2 * v[i] + (1 - beta2) * g ** 2
            mhat = m[i] / (1 - beta1 ** t)
            vhat = v[i] / (1 - beta2 ** t)
            p -= lr * mhat / (np.sqrt(vhat) + eps)
    return loss


def main():
    ap = argparse.ArgumentParser(description="tiny MLP 激活函数对比小实验")
    ap.add_argument("--activation", nargs="+", default=["relu", "gelu", "tanh"])
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--steps", type=int, default=600)
    ap.add_argument("--hidden", type=int, default=32)
    args = ap.parse_args()

    t0 = time.time()
    print(f"任务: y = sin(x1) + 0.5 * x2^2 | 隐藏层 {args.hidden} | 步数 {args.steps} | 种子数 {args.seeds}\n")
    print("| 激活函数 | 最终 MSE (mean ± std) | 用时 |")
    print("|---|---|---|")
    for name in args.activation:
        t1 = time.time()
        losses = [train(name, seed=s, steps=args.steps, hidden=args.hidden) for s in range(args.seeds)]
        print(f"| {name} | {np.mean(losses):.4f} ± {np.std(losses):.4f} | {time.time() - t1:.1f}s |")
    print(f"\n总用时 {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
