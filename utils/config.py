"""
utils/config.py
所有配置、常量和matplotlib设置集中管理
"""

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 数据配置
# ============================================================
RANDOM_SEED = 7
TEST_SIZE = 0.25
VAL_SIZE = 0.10  # 新增验证集比例
TRUNCATION_FRACTION = 0.70
DATA_FILENAME = "dedx_sample_ecal_flatpT_pikpde_28_100000.txt"

# ============================================================
# 模型配置
# ============================================================
MLP_CONFIG = {
    'hidden_layer_sizes': (64, 64),
    'activation': 'tanh',
    'solver': 'adam',
    'alpha': 1e-4,
    'batch_size': 512,
    'learning_rate_init': 1e-3,
    'max_iter': 500,
    'early_stopping': True,
    'validation_fraction': 0.15,
    'n_iter_no_change': 20,
    'random_state': RANDOM_SEED
}

# ============================================================
# 物理常量
# ============================================================
MASS_TO_PARTICLE = {
    0.0005: "electron (e)",
    0.1390: "pion (pi)",
    0.4940: "kaon (K)",
    0.9370: "proton (p)",
    1.8740: "deuteron (d)",
}

PARTICLE_TO_MASS = {v: k for k, v in MASS_TO_PARTICLE.items()}

PARTICLE_NAMES = {
    0: "pion",
    1: "kaon", 
    2: "proton",
    3: "electron",
    4: "muon"
}

PARTICLE_COLORS = {
    0: "#1f77b4",  # blue
    1: "#ff7f0e",  # orange
    2: "#2ca02c",  # green
    3: "#d62728",  # red
    4: "#9467bd"   # purple
}

# ============================================================
# Matplotlib 全局设置
# ============================================================
def setup_plotting():
    """初始化matplotlib设置，在main或notebook开头调用一次"""
    plt.rcParams.update({
        "figure.figsize": (10, 6),
        "axes.grid": True,
        "grid.alpha": 0.25,
        "font.size": 11,
    })