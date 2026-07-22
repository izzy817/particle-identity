"""
data/loader.py
数据加载和解析
"""

import numpy as np
import pandas as pd
from pathlib import Path
from utils.config import *
from utils.helpers import *


def load_particle_records(path, keep_fraction=0.70):
    """Parse one header + n_samples dE/dx lines into one particle row."""
    records = []
    with Path(path).open("r", encoding="utf-8") as handle:
        particle_id = 0
        while True:
            header = handle.readline()
            if not header:
                break

            fields = header.strip().split(";")
            if len(fields) != 5:
                raise ValueError(f"Malformed header for particle {particle_id}: {header!r}")

            n_samples = int(fields[0])
            samples = np.fromiter(
                (float(handle.readline()) for _ in range(n_samples)),
                dtype=float,
                count=n_samples,
            )
            if samples.size != n_samples or not np.isfinite(samples).all():
                raise ValueError(f"Invalid dE/dx samples for particle {particle_id}")

            records.append({
                "particle_id": particle_id,
                "n_samples": n_samples,
                "p": float(fields[1]),
                "auxiliary_variable": float(fields[2]),
                "mass": float(fields[3]),
                "flag": int(fields[4]),
                "dedx_mean": samples.mean(),
                "dedx_truncated_mean": truncated_mean(samples, keep_fraction),
                "dedx_std": samples.std(ddof=1),
            })
            particle_id += 1

    return pd.DataFrame.from_records(records)



