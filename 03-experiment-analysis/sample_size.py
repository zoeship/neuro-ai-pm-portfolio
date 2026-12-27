"""两组比例检验的样本量估算。

用法:
    python sample_size.py --baseline 0.11 --absolute 0.03

baseline  : 对照组的指标值（例如修改字数占比 0.11）
absolute : 希望能检测到的绝对提升（例如 0.03）
"""

import argparse
from statistics import NormalDist


def sample_size(baseline: float, absolute: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """返回每组所需样本量（双尾、两组相等）。"""
    if not 0 < baseline < 1:
        raise ValueError("baseline 必须在 0 和 1 之间")
    if absolute <= 0:
        raise ValueError("absolute 必须为正数")
    treated = baseline + absolute
    if treated >= 1:
        raise ValueError("baseline + absolute 必须小于 1")

    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_beta = NormalDist().inv_cdf(power)
    variance = baseline * (1 - baseline) + treated * (1 - treated)
    return int((z_alpha + z_beta) ** 2 * variance / absolute**2) + 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", type=float, required=True)
    parser.add_argument("--absolute", type=float, required=True)
    parser.add_argument("--alpha", type=float, default=0.05)
    parser.add_argument("--power", type=float, default=0.8)
    args = parser.parse_args()

    n = sample_size(args.baseline, args.absolute, args.alpha, args.power)
    print(f"每组需要 {n} 个样本，两组共 {2 * n} 个")
