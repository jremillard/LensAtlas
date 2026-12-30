"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.1 to 4.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.72, 11.01, 2.77, 2.83),
    2: (5.21, 3.94, 8.18, 3.0),
    3: (13.32, 0.73, 10.05, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000201152, -5.53549e-06, 1.09307e-07, -9.22389e-10),
    6: (0.0, 0.000124289, 2.52204e-05, -1.55015e-06, 3.87174e-08),
    9: (15.88, -0.000256363, 3.83459e-07, -1.74921e-07, 0.0),
    11: (0.0, -0.000956239, -9.52999e-06, -3.92591e-07, 1.39818e-07),
    12: (0.0, 0.000488481, -6.29539e-06, 4.03797e-07, 1.15552e-07),
    16: (0.0, 3.7425e-05, 1.03247e-05, -3.4363e-07, 5.32503e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.173, 0.8, 1.92286),  # 1
        (16.537, 0.2, None),
        (18.252, 3.06, 1.883),
        (-4161.584, d4, None),
        (-44.093, 0.8, 1.83481),  # 5
        (6.129, 2.67, None),
        (-897.611, 1.86, 1.92286),
        (-16.194, 0.68, 1.83481),
        (-75.584, d9, None),
        (INF, 0.1, None),  # 10
        (5.515, 2.7, 1.58913),
        (-10.975, 0.1, None),
        (5.494, 1.36, 1.59201),
        (12.85, 0.8, 2.00069),
        (3.429, d15, None),  # 15
        (19.614, 2.07, 1.7433),
        (-27.158, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.36, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-5")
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
print(json.dumps(out))
