"""Projection zoom lens, 11 elements, 15.83 to 25.4 mm, f/1.56 to 1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.78  # no value depends on it

POSITIONS = {  # d2, d8, d10, d13, d20
    1: (5.45, 21.58, 11.7, 1.97, 1.1),
    2: (7.38, 7.66, 11.42, 2.87, 12.03),
    3: (4.8, 1.0, 10.65, 4.0, 20.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.3379, -1.1365e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.6397e-05, -1.4618e-08, 2.6093e-12, -3.63e-14, -2.91e-17),
    8: (-5.6842, 2.4757e-06, 1.2638e-09, 1.4347e-11, 0.0, 0.0),
    18: (0.0, 2.9735e-05, 1.4967e-08, 4.2471e-11, -6.3983e-13, 0.0),
}  # fmt: skip


def rows(d2, d8, d10, d13, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (80.275, 2.0, 1.65844),  # 1
        (23.14, d2, None),
        (36.69, 3.0, 1.53116),
        (22.058, 17.17, None),
        (-25.566, 2.0, 1.6968),  # 5
        (-42.483, 0.1, None),
        (185.266, 3.5, 1.60737),
        (-98.247, d8, None),
        (28.585, 5.0, 1.65844),
        (-376.982, d10, None),  # 10
        (INF, 0.0, None),
        (27.92, 3.8, 1.72342),
        (111.207, d13, None),
        (-72.062, 1.5, 1.80518),
        (36.401, 3.58, None),  # 15
        (-17.819, 2.0, 1.64769),
        (24.528, 4.8, 1.58642),
        (-78.564, 0.1, None),
        (83.865, 6.4, 1.58913),
        (-20.946, d20, None),  # 20
        (37.168, 5.2, 1.51633),
        (-135.89, 5.75, None),
        (INF, 25.75, 1.51633),
        (INF, 3.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110277B2/example-7")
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
