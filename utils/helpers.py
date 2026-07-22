"""
utils/helpers.py
通用工具函数，不依赖特定数据
"""

import numpy as np

def truncated_mean(values, keep_fraction=0.70):
    """Mean of the lowest keep_fraction of measurements."""
    values = np.asarray(values, dtype=float)
    keep_count = max(1, int(np.floor(keep_fraction * values.size)))
    return np.sort(values)[:keep_count].mean()



def safe_divide(a, b, eps=1e-12):
    """安全的除法，避免除零"""
    b = np.asarray(b)
    b_clipped = np.clip(b, eps, None)
    return a / b_clipped

def get_mass(particle_name):
    """根据粒子名称获取质量"""
    from .config import PARTICLE_TO_MASS
    return PARTICLE_TO_MASS.get(particle_name, None)