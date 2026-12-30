"""Lithography lens for 248 nm, NA 0.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    25: (-0.453906, 5.21714e-13, 1.28283e-17, -4.842e-22),
    35: (14.248763, -1.68187e-12, 1.58318e-17, -8.2974e-22),
    39: (5.450839, -2.81775e-11, -1.20797e-14, -2.57094e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.5, 1.508379),  # 1
    (275.7235, 11.259232, None),
    (884.46683, 22.057588, 1.508379),
    (-298.8222, 0.5, None),
    (387.03159, 22.911789, 1.508379),  # 5
    (-525.73388, 0.5, None),
    (263.75815, 29.355164, 1.508379),
    (-320.49696, 0.5, None),
    (192.21338, 34.362235, 1.508379),
    (93.42915, 22.114026, None),  # 10
    (-253.40304, 12.5, 1.508379),
    (114.31808, 23.743688, None),
    (-117.7597, 12.5, 1.508379),
    (366.01025, 54.935541, None),
    (INF, 37.536384, 1.508379),  # 15
    (-158.67617, 0.5, None),
    (429.33088, 33.933808, 1.508379),
    (-367.97582, 0.5, None),
    (207.00263, 32.519968, 1.508379),
    (INF, 0.5, None),  # 20
    (129.90781, 43.643055, 1.508379),
    (91.35068, 32.846197, None),
    (-260.87373, 12.5, 1.508379),
    (142.2791, 29.387391, None),
    (-113.6008, 12.5, 1.508379),  # 25
    (530.599, 24.515711, None),
    (1935.66547, 31.747563, 1.508379),
    (-173.17583, 16.5, None),
    (INF, 38.98659, None),
    (421.00067, 36.649347, 1.508379),  # 30
    (-327.26147, 18.608238, None),
    (235.06004, 32.331992, 1.508379),
    (INF, 0.587552, None),
    (132.55016, 43.010191, 1.508379),
    (619.58547, 11.961767, None),  # 35
    (-835.98582, 18.268121, 1.508379),
    (490.79983, 54.097869, None),
    (69.29137, 38.064994, 1.508379),
    (143.88553, 4.814053, None),
    (-2878.82771, 18.750127, 1.508379),  # 40
    (INF, 15.0, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5990926A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
