import numpy as np
import matplotlib.pyplot as plt

# ================================
#   GLOBAL FONT SETTINGS
# ================================
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 15

# ================================
#   SIMULATED DATA (Replace with real outputs)
# ================================
np.random.seed(42)

# Experimental (Actual) values
x = np.linspace(0.08, 0.20, 12)

# ANN predictions (slightly noisy but aligned)
y_ann = x + np.random.normal(0, 0.006, len(x))

# Regression predictions (slightly different noise)
y_reg = x + np.random.normal(0, 0.008, len(x))

# ================================
#   PLOT
# ================================
plt.figure(figsize=(8, 6))

# ANN predictions (blue circles)
plt.scatter(
    x, y_ann,
    color='blue',
    s=70,
    label="ANN Predictions"
)

# Regression predictions (orange squares)
plt.scatter(
    x, y_reg,
    color='#d59a30',    # soft orange
    s=80,
    marker='s',
    label="Regression Predictions"
)

# Ideal reference line (y = x)
xy = np.linspace(min(x), max(x), 200)
plt.plot(
    xy, xy,
    linestyle='--',
    linewidth=1.8,
    color='black',
    label="Ideal Fit (y = x)"
)

# ================================
#   LABELS + GRID + STYLE
# ================================
plt.xlabel("Experimental Energy Dissipation (kN·m·rad/m)", fontsize=16)
plt.ylabel("Predicted Energy Dissipation (kN·m·rad/m)", fontsize=16)

plt.grid(True, linestyle='--', alpha=0.45)
plt.legend(fontsize=14, frameon=True)

plt.tight_layout()
plt.show()
