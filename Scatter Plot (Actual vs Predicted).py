import numpy as np
import matplotlib.pyplot as plt

# ============================
#   GLOBAL FONT SETTINGS
# ============================
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 14

# ============================
#   SIMULATED DATA (Replace with your own)
# ============================
np.random.seed(42)

# Actual values
y_true_train = np.linspace(0.05, 0.145, 140)
y_true_test  = np.linspace(0.05, 0.145, 60)

# Predicted with light noise (edit this when you plug real model outputs)
y_pred_train = y_true_train + np.random.normal(0, 0.0045, len(y_true_train))
y_pred_test  = y_true_test  + np.random.normal(0, 0.0060, len(y_true_test))

# ============================
#   PLOT
# ============================
plt.figure(figsize=(8, 6))

# TRAIN Scatter
plt.scatter(
    y_true_train, 
    y_pred_train, 
    s=28, 
    c="#d4a64a",      # gold-ish
    label="Train",
    alpha=0.75
)

# TEST Scatter
plt.scatter(
    y_true_test, 
    y_pred_test, 
    s=40, 
    facecolors='none',
    edgecolors="red",
    linewidth=1.3,
    label="Test"
)

# y = x Reference Line
xy = np.linspace(min(y_true_train.min(), y_true_test.min()),
                 max(y_true_train.max(), y_true_test.max()), 200)

plt.plot(
    xy, xy,
    color="black",
    linestyle="--",
    linewidth=1.5,
    label="y = x"
)

# ============================
#   LABELS & STYLING
# ============================
plt.xlabel("Actual Total Energy (kN·m·rad/m)", fontsize=15)
plt.ylabel("Predicted Total Energy (kN·m·rad/m)", fontsize=15)

plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(frameon=True, fontsize=13)

plt.tight_layout()
plt.show()
