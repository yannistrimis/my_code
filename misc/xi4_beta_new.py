import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root_scalar

def f(x, b0, b1):
    return (10*b0/x)**(-b1/(2*b0**2)) * np.exp(-x/(20*b0))

def invw0(x, c0, c2, d2, b0, b1):
    fx = f(x,b0,b1)
    return c0*fx*(1+c2*(10/x)*fx**2)/(1+d2*(10/x)*fx**2)

def xi0(x, u2, u4, v2, xi_target):
    return xi_target*(1 + (10/x) * ( u2 + u4*(10/x) )/( 1 + v2*(10/x) ) )

def equation(x, c0, c2, d2, b0, b1, invw0_target):
    return invw0(x,c0,c2,d2,b0,b1) - invw0_target

# CONSTANTS

N_boot = 1000

w0_phys = 0.17355

Nc = 3
b0 = 11*Nc / (48*np.pi**2)
b1 = 34*Nc**2 / (768*np.pi**4)

c0 = 43.13
dc0 = 0.75

c2 = 2539
dc2 = 255

d2 = 792
dd2 = 108

u2 = -0.039
du2 = 0.019

u4 = 0.013
du4 = 0.018

v2 = -0.562
dv2 = 0.047

# READ TARGET LATTICE SPACING AND ANISOTROPY

a_target = float(input())
xi_target = float(input())

w0_target = w0_phys/a_target
invw0_target = 1.0/w0_target

beta_vals = np.zeros(N_boot)
xi0_vals = np.zeros(N_boot)

curves = np.zeros((N_boot,500))
curves_xi0 = np.zeros((N_boot,500))

# GRID FOR THE PLOT
beta_grid = np.linspace(6.9,9.0,500)

for i_boot in range(N_boot):

    c0_inst = np.random.normal(c0,0.001*dc0)
    c2_inst = np.random.normal(c2,0.001*dc2)
    d2_inst = np.random.normal(d2,0.001*dd2)

    sol = root_scalar(
        equation,
        args=(c0_inst, c2_inst, d2_inst, b0, b1, invw0_target),
        bracket=[5.0,10.0],
        method='brentq'
    )

    beta_vals[i_boot] = sol.root
    curves[i_boot,:] = invw0(
        beta_grid, c0_inst, c2_inst, d2_inst, b0, b1
    )

    u2_inst = np.random.normal(u2,0.001*du2)
    u4_inst = np.random.normal(u4,0.001*du4)
    v2_inst = np.random.normal(v2,0.001*dv2)

    xi0_vals[i_boot] = xi0(
        beta_vals[i_boot], u2_inst, u4_inst, v2_inst, xi_target
    )
    curves_xi0[i_boot,:] = xi0(
        beta_grid, u2_inst, u4_inst, v2_inst, xi_target
    )

beta_avg = np.mean(beta_vals)
beta_sdv = np.std(beta_vals, ddof=1)

xi0_avg = np.mean(xi0_vals)
xi0_sdv = np.std(xi0_vals, ddof=1)

# Central curve for invw0
curve_avg = np.mean(curves,axis=0)

# Bootstrap error band for invw0
curve_low = curve_avg - np.std(curves,ddof=1,axis=0)
curve_high = curve_avg + np.std(curves,ddof=1,axis=0)

# Central curve for xi0
xi0_curve_avg = np.mean(curves_xi0,axis=0)

# Bootstrap error band for xi0
xi0_curve_low  = xi0_curve_avg - np.std(curves_xi0, ddof=1,axis=0)
xi0_curve_high = xi0_curve_avg + np.std(curves_xi0, ddof=1,axis=0)

print("target beta =", beta_avg, "+/-", beta_sdv)
print("target xi0 =", xi0_avg, "+/-", xi0_sdv)

# First plot: 1/w0(beta)
plt.figure(figsize=(8,5))

plt.plot(beta_grid,curve_avg,label='Central curve')

plt.fill_between(
    beta_grid,curve_low,curve_high,
    alpha=0.25,label='Bootstrap uncertainty'
)

plt.axhline(invw0_target,linestyle='--',color='black',
            label=r'$1/w_0^{\mathrm{target}}$')

plt.errorbar(
    beta_avg,invw0_target,
    xerr=beta_sdv,
    fmt='o',color='red',capsize=4,
    label=r'$\beta_{\mathrm{target}}$'
)

plt.xlabel(r'$\beta$')
plt.ylabel(r'$1/w_0$')
plt.legend()
plt.tight_layout()
#plt.show()

# Second plot: xi0(beta)

plt.figure(figsize=(8,5))
plt.plot(beta_grid, xi0_curve_avg, label='Central curve')
plt.fill_between(
    beta_grid, xi0_curve_low, xi0_curve_high,
    alpha=0.25, label='Bootstrap uncertainty'
)

# Horizontal band for xi0_avg

plt.axhspan(
    xi0_avg - xi0_sdv, xi0_avg + xi0_sdv,
    alpha=0.2, color='red',
    label=r'$\xi_0^{\mathrm{target}}$'
)


# Vertical band for beta_avg

plt.axvspan(
    beta_avg - beta_sdv, beta_avg + beta_sdv,
    alpha=0.2, color='green',
    label=r'$\beta_{\mathrm{target}}$'
)

plt.xlabel(r'$\beta$')
plt.ylabel(r'$\xi_0$')
plt.legend()
plt.tight_layout()
plt.show()

