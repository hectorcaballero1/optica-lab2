import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Datos experimentales
di = np.array([31, 30, 28, 28, 27, 26])
hi = np.array([-2.0, -1.8, -1.6, -1.5, -1.3, -1.3])
h0 = 2.5
M = hi / h0

# Ajuste lineal
slope, intercept, r_value, _, _ = stats.linregress(di, M)
R2 = r_value**2

# Rango para las rectas
di_range = np.linspace(24, 33, 100)
M_ajuste = slope * di_range + intercept
M_teorica = (-1/20) * di_range + 1

# Gráfico
plt.figure(figsize=(9, 6))
plt.scatter(di, M, color='#2563eb', s=100, zorder=5, edgecolors='black', linewidth=0.8, label='Datos experimentales')
plt.plot(di_range, M_ajuste, color='#dc2626', linewidth=2, linestyle='--', label='Recta de ajuste')
plt.plot(di_range, M_teorica, color='#16a34a', linewidth=2, linestyle=':', label='Recta teórica')

plt.xlabel('dᵢ (cm)', fontsize=13)
plt.ylabel('M', fontsize=13)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('M_vs_di.png', dpi=200)

# Resultados
print(f"Pendiente: {slope:.4f}")
print(f"Intercepto: {intercept:.4f}")
print(f"R² = {R2:.4f}")
print(f"f computada = {-1/slope:.2f} cm")
print(f"R computado = {2*(-1/slope):.2f} cm")
print(f"Error porcentual = {abs(-1/slope - 20)/20 * 100:.2f}%")