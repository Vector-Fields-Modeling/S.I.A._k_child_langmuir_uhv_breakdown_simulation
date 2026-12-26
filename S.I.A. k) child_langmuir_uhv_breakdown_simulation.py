import numpy as np 
import matplotlib.pyplot as plt 

# =============================================================================
# 1. UNIFIED OPERATIONAL PARAMETERS (MILLIMETRIC SCALE)
# =============================================================================
V0 = 50000.0          # Initial voltage (50 kV) 
d = 0.0016315         # Real interelectrode gap distance (1.6315 mm) 
tau = 383e-9          # Transit time (383 ns)
c_exp = d / tau       # Adiabatic expansion velocity (~4,252 m/s) 

# Child-Langmuir constants (Tungsten, z = 1) 
epsilon_0 = 8.8542e-12 
q = 1.6022e-19 
m_W = 183.84 * 1.6605e-27 

# Plasma and energy storage parameters 
A = 3.5e-4            # Torch cross-sectional area (3.5 cm²) 
C_filter = 100e-12    # Leyden jars capacitance (100 pF)

# =============================================================================
# 2. TEMPORAL EVALUATION OF NON-LINEAR EQUATIONS
# =============================================================================
t = np.linspace(0, tau * 0.997, 1000) 
t_ns = t * 1e9 

velocity_factor = np.sqrt((2.0 * q) / m_W) 
geometric_term = (c_exp * t) / (d * (d - c_exp * t)) 
circuit_factor = (2.0 / 9.0) * ((A * epsilon_0) / (C_filter * c_exp)) * velocity_factor 

denominator = (1.0 / np.sqrt(V0)) + (circuit_factor * geometric_term) 
V_t = 1.0 / (denominator ** 2) 
V_kv = V_t / 1000.0 

I_arc = A * (4.0 / 9.0) * epsilon_0 * velocity_factor * (V_t ** 1.5) / ((d - c_exp * t) ** 2) 

# =============================================================================
# 3. INDEPENDENT GRAPHICAL RENDERING (SIDE-BY-SIDE)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=100) 

# --- LEFT PANEL: Interelectrode Voltage V(t) --- 
color_v = '#d32f2f' 
ax1.grid(True, linestyle=':', alpha=0.5) 
ax1.plot(t_ns, V_kv, color=color_v, linewidth=2.5, label=r'Theoretical $V(t)$') 
ax1.axvline(x=383.0, color='#1976d2', linestyle='--', linewidth=1.5, label=r'Transit $\tau = 383$ ns') 
ax1.set_title('A) Dielectric Voltage Drop Profile', fontsize=11, fontweight='bold', pad=10) 
ax1.set_xlabel('Elapsed Time, $t$ [ns]', fontsize=10) 
ax1.set_ylabel('Interelectrode Potential, $V(t)$ [kV]', fontsize=10) 
ax1.set_xlim(0, 400) 
ax1.set_ylim(0, 55) 
ax1.legend(loc='lower left', frameon=True, fontsize=9) 

# --- RIGHT PANEL: Arc Current I_arc(t) --- 
color_i = '#1b5e20' 
ax2.grid(True, linestyle=':', alpha=0.5) 
ax2.plot(t_ns, I_arc, color=color_i, linewidth=2.5, linestyle='-.', label=r'Theoretical $I_{arc}(t)$') 
ax2.axvline(x=383.0, color='#1976d2', linestyle='--', linewidth=1.5, label=r'Transit $\tau = 383$ ns') 
ax2.set_title('B) Ionic Current Injection Profile', fontsize=11, fontweight='bold', pad=10) 
ax2.set_xlabel('Elapsed Time, $t$ [ns]', fontsize=10) 
ax2.set_ylabel('Arc Current, $I_{arc}(t)$ [A]', fontsize=10) 
ax2.set_xlim(0, 400) 
ax2.set_ylim(0, 25)  # Optimized viewport limit
ax2.legend(loc='upper left', frameon=True, fontsize=9) 

# --- Global Figure Title ---
fig.suptitle('Decoupled Temporal Analysis of Breakdown Variables in Ultra-High Vacuum (UHV)', 
             fontsize=13, fontweight='bold', y=0.98) 

plt.tight_layout() 
plt.show() 
