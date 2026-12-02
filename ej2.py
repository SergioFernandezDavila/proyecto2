import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('trafico_resultados.csv', skiprows=6)
df = df.rename(columns={
    'num_coches': 'coches',
    'p_frenado': 'p',
    'velocidad_promedio': 'vel',
    'flujo_vehicular': 'flujo'
})

# Densidad = coches / 100 celdas
df['densidad'] = df['coches'] / 100.0

stats = df.groupby(['p', 'densidad']).agg(
    vel_mean=('vel', 'mean'),
    vel_std=('vel', 'std'),
    flujo_mean=('flujo', 'mean'),
    flujo_std=('flujo', 'std')
).reset_index()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

for p_val, label, color in [(0.0, 'Conductores Ideales (p=0.0)', 'blue'),
                            (0.3, 'Conductores Reales (p=0.3)', 'crimson')]:
    sub = stats[stats['p'] == p_val]
    ax1.errorbar(sub['densidad'], sub['vel_mean'], yerr=sub['vel_std'],
                 fmt='-o', capsize=4, label=label, color=color)
    ax2.errorbar(sub['densidad'], sub['flujo_mean'], yerr=sub['flujo_std'],
                 fmt='-s', capsize=4, label=label, color=color)

ax1.set_title('Densidad vs. Velocidad Promedio')
ax1.set_xlabel('Densidad Vehicular (coches/celda)')
ax1.set_ylabel('Velocidad Promedio (celdas/tick)')
ax1.grid(True, alpha=0.3)
ax1.legend()

ax2.set_title('Diagrama Fundamental del Tráfico (Densidad vs. Flujo)')
ax2.set_xlabel('Densidad Vehicular (coches/celda)')
ax2.set_ylabel('Flujo Vehicular (coches/tick)')
ax2.grid(True, alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.savefig('graficas_trafico.png', dpi=300)
plt.show()