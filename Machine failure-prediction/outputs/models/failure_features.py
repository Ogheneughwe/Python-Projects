"""Engineered features for the machine failure model (same-row only, no future information)."""
import numpy as np


def add_features(X):
    X = X.copy()
    X["temp_diff_K"] = X["Process temperature [K]"] - X["Air temperature [K]"]
    X["power_W"] = X["Torque [Nm]"] * X["Rotational speed [rpm]"] * 2 * np.pi / 60
    X["strain_minNm"] = X["Tool wear [min]"] * X["Torque [Nm]"]
    return X
