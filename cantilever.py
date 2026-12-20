import numpy as np
import matplotlib.pyplot as plt


L = float(input("Beam length (m): "))
b = float(input("Beam width (mm): ")) / 1000
h = float(input("Beam height (mm): ")) / 1000
P = float(input("Tip load (N): "))
material = input("Material (steel/aluminium): ").strip().lower()

if material == "aluminium":
    E = 70e9
    yield_strength = 276e6
else:
    E = 200e9
    yield_strength = 250e6


I = b * h**3 / 12
sigma_max = 6 * P * L / (b * h**2)
delta_max = P * L**3 / (3 * E * I)
factor_of_safety = yield_strength / sigma_max

# print(f"\nMoment of inertia I = {I:.3e} m^4")
# print(f"Maximum stress = {sigma_max / 1e6:.2f} MPa")
# print(f"Tip deflection = {delta_max * 1000:.2f} mm")
# print(f"Factor of safety = {factor_of_safety:.2f}")


x = np.linspace(0, L, 101)
deflection = -P * x**2 * (3 * L - x) / (6 * E * I)
moment = -P * (L - x)
stress = np.abs(moment) * (h / 2) / I

# deflection curve
plt.figure()
plt.plot(x, np.zeros_like(x), color="gray", linestyle="--", label="Undeformed")
plt.plot(x, deflection * 1000, color="blue", linewidth=2, label="Deflected")
plt.xlabel("Position along beam (m)")
plt.ylabel("Deflection (mm)")
plt.title("Cantilever beam deflection")
plt.legend()
plt.grid(True)
plt.tight_layout()


# bending moment diagram
plt.figure()
plt.plot(x, moment, color="orange", linewidth=2)
plt.xlabel("Position along beam (m)")
plt.ylabel("Bending moment (N·m)")
plt.title("Bending moment diagram")
plt.grid(True)
plt.tight_layout()


# stress distribution
plt.figure()
plt.plot(x, stress / 1e6, color="red", linewidth=2)
plt.xlabel("Position along beam (m)")
plt.ylabel("Stress (MPa)")
plt.title("Outer-fibre bending stress")
plt.grid(True)
plt.tight_layout()


# steel vs aluminium comparison
materials = [("Steel", 200e9), ("Aluminium", 70e9)]

plt.figure()
for name, E_mat in materials:
    deflection_mat = -P * x**2 * (3 * L - x) / (6 * E_mat * I)
    plt.plot(x, deflection_mat * 1000, linewidth=2, label=name)

plt.xlabel("Position along beam (m)")
plt.ylabel("Deflection (mm)")
plt.title("Steel vs aluminium deflection")
plt.legend()
plt.grid(True)
plt.tight_layout()


plt.show()