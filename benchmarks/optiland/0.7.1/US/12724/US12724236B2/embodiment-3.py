"""US12724236B2/embodiment-3: miniature camera lens, 8 elements, 8.023 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.023 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.111, 1.122, (1.5441, 56.115)),  # 1
    (14.054, 0.29, None),
    (INF, -0.24, None),  # 3: stop
    (5.453, 0.355, (1.68061, 18.453)),
    (3.643, 0.659, None),  # 5
    (-27.602, 0.355, (1.5343, 55.656)),
    (-25.474, 0.124, None),
    (21.668, 0.431, (1.68061, 18.453)),
    (16.022, 0.098, None),
    (46.424, 0.483, (1.5343, 55.656)),  # 10
    (-38.417, 0.345, None),
    (4.549, 0.521, (1.588, 28.269)),
    (4.463, 0.89, None),
    (47.124, 1.474, (1.5441, 56.115)),
    (-2.917, 0.363, None),  # 15
    (-5.336, 0.86, (1.5343, 55.656)),
    (3.099, 0.511, None),
    (INF, 0.21, (1.5231, 54.49)),
    (INF, 0.787, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.00303832, -3.1606e-04, 1.42e-03, -2.25586e-03, 1.99268e-03, -1.09945e-03, 3.76e-04, -7.79e-05, 8.94e-06, -4.36e-07),
    2: (1.482888491, -2.147925e-02, 2.9274455e-02, -2.702107e-02, 1.7335299e-02, -7.7094e-03, 2.299347e-03, -4.38e-04, 4.8e-05, -2.31e-06),
    4: (-0.04137198, -2.441421e-02, 2.7440957e-02, -2.191988e-02, 1.264962e-02, -4.84544e-03, 1.159556e-03, -1.55e-04, 8.64e-06, 2.07e-08),
    5: (0.919010216, -8.35002e-03, 3.384833e-03, 4.05256e-03, -8.32e-03, 7.747357e-03, -4.09318e-03, 1.26e-03, -2.09e-04, 1.45e-05),
    6: (135.5202694, 8.71681e-04, -1.99023e-03, 4.06561e-04, 1.439125e-03, -1.92471e-03, 1.26e-03, -4.6e-04, 8.91e-05, -7.14e-06),
    7: (-0.87604207, 2.43877e-03, -7.41e-04, -7.00361e-03, 1.0742233e-02, -8.58023e-03, 4.22e-03, -1.26e-03, 2.08e-04, -1.47e-05),
    8: (0.0, -1.303242e-02, 1.0631297e-02, -1.999695e-02, 2.040677e-02, -1.318652e-02, 5.45e-03, -1.4e-03, 2.01e-04, -1.25e-05),
    9: (0.0, -1.996794e-02, 1.456514e-02, -1.722457e-02, 1.1502915e-02, -4.73446e-03, 1.234391e-03, -2.02e-04, 1.91e-05, -8.1e-07),
    10: (0.0, -2.392e-04, 9.389634e-03, -1.32e-02, 8.2035e-03, -2.82769e-03, 5.71e-04, -6.64e-05, 4.01e-06, -9.06e-08),
    11: (0.0, -1.65867e-03, 3.328348e-03, -1.97025e-03, 7.09e-05, 3.35741e-04, -1.4633e-04, 2.84e-05, -2.72e-06, 0.0),
    12: (-0.71852803, -2.750763e-02, 6.143587e-03, -1.2614e-03, -7.16e-05, 1.1507e-04, -3.31e-05, 5.02e-06, -4.23e-07, 1.53e-08),
    13: (-1.2252157, -2.183491e-02, 3.041769e-03, 9.17e-05, -2.7879e-04, 8.62e-05, -1.34e-05, 1.16e-06, -5.41e-08, 1.06e-09),
    14: (-34.9239803, 1.356409e-03, -1.41775e-03, 3.32e-05, 1.04452e-04, -3.49e-05, 5.3e-06, -4.3e-07, 1.8e-08, -3.07e-10),
    15: (-1.08641773, 3.5308299e-02, -1.113041e-02, 2.2695e-03, -2.8935e-04, 2.37e-05, -1.26e-06, 4.32e-08, -8.81e-10, 8.53e-12),
    16: (-1.71984748, 6.74142e-04, -4.67364e-03, 1.100325e-03, -1.1811e-04, 7.44e-06, -2.95e-07, 7.32e-09, -1.05e-10, 6.66e-13),
    17: (-9.31229541, -1.21997e-02, 1.952112e-03, -2.6561e-04, 2.57e-05, -1.66e-06, 6.81e-08, -1.7e-09, 2.33e-11, -1.36e-13),
    18: (0.0, -1.303242e-02, 1.0631297e-02, -1.999695e-02, 2.040677e-02, -1.318652e-02, 5.45e-03, -1.4e-03, 2.01e-04, -1.25e-05),
    19: (0.0, -1.996794e-02, 1.456514e-02, -1.722457e-02, 1.1502915e-02, -4.73446e-03, 1.234391e-03, -2.02e-04, 1.91e-05, -8.1e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724236B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
