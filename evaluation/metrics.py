"""
evaluation/metrics.py
评估指标计算
"""

import numpy as np
from sklearn.metrics import (
    mean_squared_error, 
    mean_absolute_error, 
    r2_score,
    accuracy_score,
    f1_score,
    confusion_matrix,
    precision_score,
    recall_score
)

def regression_metrics(y_true, y_pred):
    """
    回归指标：RMSE, MAE, R²
    """
    return {
        'rmse': np.sqrt(mean_squared_error(y_true, y_pred)),
        'mae': mean_absolute_error(y_true, y_pred),
        'r2': r2_score(y_true, y_pred),
        'residual_mean': np.mean(y_pred - y_true),
        'residual_std': np.std(y_pred - y_true),
    }

def regression_metrics_by_class(y_true, y_pred, y_class, class_names):
    """
    按类别分别计算RMSE
    """
    results = {}
    for name in class_names:
        mask = y_class == name
        if np.sum(mask) > 0:
            rmse = np.sqrt(mean_squared_error(y_true[mask], y_pred[mask]))
            results[name] = rmse
    return results

def classification_metrics(y_true, y_pred, labels=None):
    """
    分类指标：Accuracy, Macro F1, Confusion Matrix, Precision/Recall
    """
    if labels is None:
        labels = np.unique(np.concatenate([y_true, y_pred]))
    
    return {
        'accuracy': accuracy_score(y_true, y_pred),
        'f1_macro': f1_score(y_true, y_pred, average='macro'),
        'f1_weighted': f1_score(y_true, y_pred, average='weighted'),
        'confusion_matrix': confusion_matrix(y_true, y_pred, labels=labels),
        'precision_per_class': precision_score(y_true, y_pred, average=None, labels=labels),
        'recall_per_class': recall_score(y_true, y_pred, average=None, labels=labels),
    }

def print_metrics(metrics, title="Evaluation Metrics"):
    """打印评估结果"""
    print("=" * 60)
    print(title)
    print("=" * 60)
    for key, value in metrics.items():
        if isinstance(value, np.ndarray):
            print(f"{key}: {value}")
        elif isinstance(value, float):
            print(f"{key}: {value:.4f}")
        else:
            print(f"{key}: {value}")