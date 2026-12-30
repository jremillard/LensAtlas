"""Projection lens for a television tube, 85.24 mm, F/1.0906. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.686839, 2.01735e-06, -2.86241e-09, 9.37862e-13, -1.05142e-16, 4.27249e-21, 7.95821e-25, -3.80606e-28, 1.33889e-32, -5.74167e-36),
    2: (-0.787194, -8.60441e-07, -1.28347e-09, 4.84851e-13, 1.08827e-18, -5.26979e-21, -1.88949e-24, 1.81954e-29, 9.08326e-31, 3.16534e-35),
    3: (-0.833697, -1.26013e-07, 6.0529e-10, -2.75671e-13, -7.79131e-17, 2.97542e-20, 1.63383e-23, 4.14328e-27, -9.19002e-31, -1.68818e-33),
    4: (1.6864, -4.19796e-07, 3.65537e-10, -3.20485e-13, 4.59626e-18, 4.77953e-20, 1.87205e-23, -1.87262e-27, -4.30929e-30, -5.84924e-34),
    5: (10.755186, -2.96247e-07, -3.06275e-11, 3.72121e-14, 3.08526e-17, 8.84039e-20, -4.61502e-23, 3.05043e-28, 7.23419e-31, -2.64989e-33),
    6: (-11.49611, 8.10129e-07, 3.02094e-10, 6.64596e-14, -1.85409e-17, -1.50415e-19, 1.3765e-22, 3.98938e-26, -2.96067e-31, -2.75205e-32),
    7: (-10.392329, 5.42234e-07, 7.88177e-11, 1.85804e-15, 1.38971e-17, -1.79738e-19, 9.63029e-23, 2.38885e-27, -3.54632e-30, 1.34452e-33),
    8: (-0.032941, -1.503e-07, 1.34846e-10, -1.16231e-13, -2.17359e-17, 4.1557e-20, -4.2968e-23, -1.86933e-26, 4.1233e-30, 3.93701e-33),
    9: (-0.39, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.59, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.649, 6.2733, 1.492),  # 1
    (62.757, 25.5832, None),
    (69.517, 23.2048, 1.589),
    (-168.687, 3.4086, None),
    (-186.096, 5.5, 1.722),  # 5
    (84.438, 2.1929, None),
    (77.691, 19.7612, 1.639),
    (-91.92, 46.8604, None),
    (-44.257, 4.1368, 1.492),
    (-45.935, 8.8365, 1.492),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452132A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
