#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_square.py

用一个小正方形，核对「彻底解决 JEPA」论文里的两处硬伤：
  1. 表征坍缩指标 f(H) 的平移反例：没坍缩 -> 平移 -> 被判坍缩
  2. Fexc 上界取等条件的反例：非零特征值相等，等号却不成立

不是官方代码，也不构成「JEPA 已解决」的证明。只复现代数运算。
运行：python verify_square.py
"""

import math


def collapse_metric(points):
    """f(H) = sum ||h_i - mu||^2 / sum ||h_i||^2"""
    n = len(points)
    d = len(points[0])
    mu = [sum(p[j] for p in points) / n for j in range(d)]
    num = sum(sum((p[j] - mu[j]) ** 2 for j in range(d)) for p in points)
    den = sum(sum(x * x for x in p) for p in points)
    return num / den


def fexc_lhs(lambdas, gamma, d, m, e):
    return sum(math.log(1.0 + gamma * lam / e) for lam in lambdas if lam > 0) / (
        m * math.log(1.0 + gamma * d / m)
    )


def fexc_rhs(gamma, d, m, f):
    return math.log(1.0 + gamma * d * f / m) / math.log(1.0 + gamma * d / m)


def main():
    square = [(-1.0, -1.0), (-1.0, 1.0), (1.0, -1.0), (1.0, 1.0)]
    shifted = [(x + 10.0, y + 10.0) for x, y in square]
    flat = [(-1.5, 0.0), (-0.5, 0.0), (0.5, 0.0), (1.5, 0.0)]

    f_square = collapse_metric(square)
    f_shift = collapse_metric(shifted)
    f_flat = collapse_metric(flat)

    print("1) collapse metric  f(H) = sum||h_i - mu||^2 / sum||h_i||^2")
    print(f"   square at origin          f = {f_square:.6f}  ({f_square * 100:.2f}%)  -> not collapsed")
    print(
        f"   square shifted by (10,10) f = {f_shift:.6f}  ({f_shift * 100:.2f}%)  -> judged COLLAPSED (<5%)"
    )
    print(
        f"   flattened line (mean 0)   f = {f_flat:.6f}  ({f_flat * 100:.2f}%)  -> judged NOT collapsed (dimension lost)"
    )
    print()

    gamma, d, m, e, f = 9.0, 3, 3, 8.0 / (4 * 3), 1.0
    lambdas = [1.0, 1.0, 0.0]
    lhs = fexc_lhs(lambdas, gamma, d, m, e)
    rhs = fexc_rhs(gamma, d, m, f)
    print("2) Fexc upper bound: the equality claim fails")
    print(f"   lambdas = {lambdas}, gamma = {gamma}, d = {d}, m = {m}, e = {e:.4f}, f = {f}")
    print(f"   lhs = {lhs:.6f}")
    print(f"   rhs = {rhs:.6f}")
    print(f"   difference = {rhs - lhs:.6f}  (claimed equal, actually not)")
    print()

    assert abs(f_square - 1.0) < 1e-12
    assert f_shift < 0.05
    assert abs(f_flat - 1.0) < 1e-12
    assert abs(lhs - 0.774245) < 1e-4
    assert abs(rhs - 1.0) < 1e-12
    print("All assertions passed.")


if __name__ == "__main__":
    main()
