"""
evaluation/plots.py
评估画图
"""

import numpy as np
import matplotlib.pyplot as plt
from utils.config import PARTICLE_NAMES, PARTICLE_COLORS, setup_plotting

# 确保matplotlib设置已应用1
setup_plotting()

def plot_prediction_vs_true(y_true, y_pred, title=None, save_path=None):
    """
    预测值 vs 真实值散点图
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    
    low = min(y_true.min(), y_pred.min())
    high = max(y_true.max(), y_pred.max())
    
    ax.scatter(y_true, y_pred, s=8, alpha=0.3, color="tab:blue", rasterized=True)
    ax.plot([low, high], [low, high], "k--", linewidth=2, label="Ideal")
    
    ax.set_xlabel("Measured dE/dx")
    ax.set_ylabel("Predicted dE/dx")
    ax.set_title(title or "Prediction vs True")
    ax.legend()
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()
    return fig, ax

def plot_residuals(y_true, y_pred, X_test=None, title=None, save_path=None):
    """
    残差图
    """
    residuals = y_pred - y_true
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if X_test is not None and "p" in X_test.columns:
        ax.scatter(X_test["p"], residuals, s=8, alpha=0.3, color="tab:orange", rasterized=True)
        ax.set_xlabel("Momentum p (GeV/c)")
    else:
        ax.hist(residuals, bins=80, color="tab:orange", alpha=0.8)
        ax.set_xlabel("Residual (pred - measured)")
        ax.axvline(0, color="black", linestyle="--", linewidth=2)
    
    ax.set_ylabel("Count" if X_test is None else "Residual")
    ax.set_title(title or f"Residuals\nmean={residuals.mean():.4f}, std={residuals.std():.3f}")
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()
    return fig, ax

def plot_dedx_vs_p_by_class(feature_frame, dedx_col="dedx_truncated_mean", save_path=None):
    """
    按粒子类型画dE/dx vs p
    """
    fig, ax = plt.subplots(figsize=(12, 7))
    
    colors = list(PARTICLE_COLORS.values())
    species = feature_frame["particle"].unique()
    
    for i, (label, color) in enumerate(zip(species, colors)):
        group = feature_frame[feature_frame["particle"] == label]
        ax.scatter(
            group["p"], group[dedx_col],
            s=8, alpha=0.30, color=color, label=label, rasterized=True
        )
    
    ax.set_xlabel("Momentum p [GeV/c]")
    ax.set_ylabel(f"{dedx_col} [data units]")
    ax.set_title("dE/dx vs Momentum by Particle Type")
    ax.legend(markerscale=2, ncol=2)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()
    return fig, ax