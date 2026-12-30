"""Zoom lens, 12 elements, 1 to 9.75 mm, f/1.85 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.14, 2.79, 1.73, 0.4489019),
    2: (2.17, 0.76, 1.09, 1.092259),
    3: (2.74, 0.19, 1.94, 0.2621259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-6.606, 0.02935, -0.009942, 0.003892, -0.0021),
    14: (-0.3167, -0.01124, -0.004208, 0.002283, 0.0),
    18: (-2.585, 0.01786, -0.01134, 0.01482, -0.002606),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.123, 0.18, 1.84666),  # 1
        (4.332, 1.21, 1.71299),
        (-15.563, 0.04, None),
        (3.205, 0.6, 1.77249),
        (6.25, d5, None),  # 5
        (4.973, 0.14, 1.88299),
        (1.098, 0.53, None),
        (-1.293, 0.12, 1.717),
        (1.554, 0.44, 1.84666),
        (-7.532, d10, None),  # 10
        (INF, 0.31, None),
        (2.768, 0.33, 1.6691),
        (4.909, 0.24, None),
        (1.673, 0.45, 1.58312),
        (-17.228, 0.02, None),  # 15
        (2.003, 0.14, 1.84666),
        (1.29, d17, None),
        (2.427, 0.64, 1.58312),
        (-1.533, 0.12, 1.84666),
        (-3.22, 0.71, None),  # 20
        (INF, 0.88, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-5")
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
