"""Zoom lens, 11 elements, 5.13 to 24.367 mm, f/3.99 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.26  # no value depends on it

POSITIONS = {  # d7, d12, d13, d21, d23
    1: (1.05, 8.13, 9.29, 2.37, 3.1),
    2: (2.58, 6.6, 7.76, 4.12, 2.88),
    3: (5.31, 3.87, 6.34, 5.17, 3.24),
    4: (7.19, 1.99, 3.81, 7.91, 3.04),
    5: (8.23, 0.95, 0.95, 10.15, 3.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.65625e-05, 1.30172e-08, -5.35337e-08, 3.11741e-10),
    6: (0.0, 0.000132054, -4.27951e-07, -3.41025e-08, 1.56271e-10),
    8: (0.0, -0.000129445, -7.10191e-06, 1.17172e-06, -5.62911e-08),
    9: (0.0, -0.000320686, 3.28251e-06, 6.14341e-07, -6.44199e-08),
    16: (0.0, -0.000600887, -2.21356e-05, -3.68538e-07, -4.2228e-08),
    18: (0.0, 0.000268063, -3.23828e-05, -1.50099e-07, 2.7261e-09),
    22: (0.0, -0.000143533, 1.54852e-05, -4.32164e-06, 1.72972e-07),
    23: (0.0, -6.53028e-05, -2.30742e-06, -3.14689e-06, 1.36412e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (56.014, 0.7, 2.00069),  # 1
        (10.323, 2.53, None),
        (INF, 8.17, 1.84666),
        (INF, 0.2, None),
        (17.542, 2.63, 1.693),  # 5
        (-12.531, -0.5, None),
        (INF, d7, None),
        (-16.351, 0.7, 1.74283),
        (33.515, 0.68, None),
        (-20.071, 1.76, 1.92286),  # 10
        (-7.259, 0.5, 1.883),
        (199.895, d12, None),
        (INF, d13, None),
        (7.7, 3.08, 1.4965),
        (-27.933, 0.2, None),  # 15
        (7.345, 3.02, 1.53071),
        (-11.012, 0.5, 1.63387),
        (-15.402, 0.59, None),
        (-278.085, 0.5, 1.90366),
        (4.12, 1.98, 1.48749),  # 20
        (5.127, d21, None),
        (20.731, 2.14, 1.53071),
        (-24.244, d23, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199412B2/example-9")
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
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
