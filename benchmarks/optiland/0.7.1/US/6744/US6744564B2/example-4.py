"""Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.5. Optiland 0.7.1.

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
    1: (2.7, 0.42, 0.81, -0.01668822),
    2: (1.28, 1.76, 0.46, -0.02992625),
    3: (0.29, 3.27, 0.31, -0.04646212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0385367, 0.0114007, -0.00068867, 0.00590038),
    8: (0.0, -0.0672801, -0.0458387, -0.074105, -2.20526e-18),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (8.732, 0.14, 1.79952),  # 1
        (1.591, 0.14, None),
        (2.927, 0.22, 1.8061),
        (1.218, 0.23, None),
        (1.615, 0.38, 1.84666),  # 5
        (4.774, d6, None),
        (INF, 0.14, None),
        (0.932, 0.48, 1.8061),
        (7.556, 0.14, 1.84666),
        (0.824, 0.18, None),  # 10
        (3.445, 0.24, 1.72916),
        (-2.68, d12, None),
        (5.006, 0.31, 1.58913),
        (-7.258, d14, None),
        (INF, 0.25, 1.54771),  # 15
        (INF, 0.14, None),
        (INF, 0.14, 1.51633),
        (INF, 0.17, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-4")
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
