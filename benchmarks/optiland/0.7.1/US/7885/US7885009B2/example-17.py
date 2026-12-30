"""Projection lens, 6 elements, 6.5 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.009555, 0.00019658, 0.00142, -8.2732e-05, -1.0599e-06, -4.2375e-05, -4.0825e-06, 4.5691e-06, 3.3941e-07, -1.1158e-07, -7.4452e-08, 1.4226e-08, 1.563e-11, -3.6142e-32, -1.5165e-24, 6.3674e-27, -3.9099e-28, -3.9099e-30),
    4: (-1.0, 0.011073, -0.0061848, 0.0069221, -0.001269, -0.00044392, 0.00019501, 9.985e-06, -1.2028e-05, -3.5231e-06, 2.0149e-06, -2.3425e-07, 9.3573e-09, 1.3191e-10, -1.4126e-23, 6.3697e-25, -4.446e-26, -3.9099e-28, -3.9099e-30),
    12: (-1.0, 0.00036383, -0.0011092, 0.00015984, -1.0931e-05, 4.0357e-07, -9.5456e-07, 2.9388e-07, -5.5147e-09, -7.4846e-10, -2.6624e-09, 3.202e-11, 5.879e-11, 6.7488e-12, -1.2403e-12, 4.8921e-33, 1.3561e-36, -2.9587e-40, 5.9245e-30),
    13: (-1.0, -0.00019563, -0.00026369, -0.00010179, 6.8166e-06, 3.0449e-06, 4.1543e-07, -8.2617e-08, -1.8699e-08, -2.3562e-09, 2.3755e-10, 9.71e-11, 5.4163e-12, -1.755e-12, -7.1336e-15, 3.8715e-15, 1.0866e-36, -2.0163e-39, -3.4922e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.062, 1.0, 1.5891),  # 1
    (5.362, 1.417, None),
    (-10.686, 1.147, 1.8061),
    (45.051, 2.926, None),
    (11.61, 3.247, 1.6477),  # 5
    (-9.299, 0.854, None),
    (INF, 1.1, None),
    (INF, 4.198, None),
    (-118.837, 1.002, 1.8467),
    (7.361, 4.951, 1.497),  # 10
    (-8.903, 1.771, None),
    (50.613, 3.457, 1.7432),
    (-15.145, 2.499, None),
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5168),  # 15
    (INF, -0.003267866, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-17")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
