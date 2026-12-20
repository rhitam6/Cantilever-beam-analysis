# Cantilever Beam Analysis

A small Python project that analyses a cantilever beam with a point load at its free end. It calculates the maximum bending stress, tip deflection, and factor of safety, then plots how deflection, bending moment, and stress vary along the beam.

This is an analytical model based on standard beam formulas — not a finite element (FEA) simulation.

## What it does

- Takes beam length, width, height, tip load, and material as user inputs
- Supports two materials: **steel** and **aluminium**
- Calculates:
  - Moment of inertia
  - Maximum bending stress
  - Tip deflection
  - Factor of safety against yielding
- Saves four graphs:
  - `Deflection.png` — deflection curve
  - `BMD.png` — bending moment diagram
  - `Bending stress.png` — outer-fibre bending stress distribution
  - `Steel vs aluminium deflection.png` — steel vs aluminium deflection

## Formulas used

For a rectangular cross-section:

- Moment of inertia: `I = b * h^3 / 12`
- Maximum bending stress: `sigma_max = 6 * P * L / (b * h^2)`
- Tip deflection: `delta_max = P * L^3 / (3 * E * I)`
- Factor of safety: `yield_strength / sigma_max`

Where `L` is beam length, `b` is width, `h` is height, `P` is the tip load, and `E` is Young's modulus.

## Material properties used

| Material | Young's modulus | Yield strength |
| --- | ---: | ---: |
| Steel | 200 GPa | 250 MPa |
| Aluminium | 70 GPa | 276 MPa |

These are typical textbook values used for learning.

## Example result

For a beam with length `1 m`, width `50 mm`, height `100 mm`, and a tip load of `5000 N`:

| Material | Max stress | Tip deflection | Factor of safety |
| --- | ---: | ---: | ---: |
| Steel | 60.00 MPa | 2.00 mm | 4.17 |
| Aluminium | 60.00 MPa | 5.71 mm | 4.60 |

The stress is the same for both materials because Young's modulus does not appear in the stress formula. Aluminium deflects more because it is less stiff than steel.

## How to run

Install the required libraries:

```bash
pip install numpy matplotlib
```

Then run:

```bash
python cantilever.py
```

Enter the beam dimensions, load, and material when prompted. The results are printed in the terminal and the four graph images are saved in the same folder.

## Graphs

![Deflection curve](Deflection.png)

![Bending moment diagram](BMD.png)

![Stress distribution](Bending%20stress.png)

![Steel vs aluminium deflection](Steel%20vs%20aluminium%20deflection.png)

## Assumptions

- Rectangular cross-section
- Point load at the free end
- Linear elastic material behaviour
- Small deflections
- Beam self-weight is neglected

## Built with

- Python
- NumPy
- Matplotlib
