"""Zoom lens, 9 elements, 1 to 3 mm, f/2.51 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (2.96, 0.4, 0.91, -0.009294275),
    2: (1.36, 1.81, 0.58, -0.001438233),
    3: (0.31, 3.54, 0.34, -0.003565095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0293055, -0.00319778, 0.0021198, -5.70506e-05),
    8: (0.0, -0.0625564, -0.02684, -0.065082, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (14.219, 0.24, 1.7432),  # 1
        (6.139, 0.22, None),
        (-26.932, 0.15, 1.7725),
        (1.259, 0.37, None),
        (1.956, 0.39, 1.84666),  # 5
        (5.308, d6, None),
        (INF, 0.15, None),
        (0.963, 0.42, 1.8061),
        (7.612, 0.15, 1.84666),
        (0.873, 0.25, None),  # 10
        (4.528, 0.27, 1.6968),
        (-2.502, d12, None),
        (3.409, 0.3, 1.58913),
        (-34.71, d14, None),
        (INF, 0.27, 1.54771),  # 15
        (INF, 0.15, None),
        (INF, 0.15, 1.51633),
        (INF, 0.19, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-3")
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
