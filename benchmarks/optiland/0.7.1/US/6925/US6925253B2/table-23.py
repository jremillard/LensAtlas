"""Zoom lens for a digital still camera, 5.298-15.932 mm, f/2.66-4.7, table 23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (18.418, 3.959, 0.985, 2.534689),
    2: (7.232, 8.99, 0.985, 2.534139),
    3: (0.8, 17.69, 0.985, 2.532707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.277751, -0.00030324, -6.90554e-06, 1.54388e-07, -6.46978e-09),
    8: (-0.159505, -7.09646e-05, 2.70978e-06, -4.13914e-07, 1.78588e-08),
    13: (0.0, -0.000317391, -1.28932e-05, 4.70645e-08, -1.08728e-09),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.499, 1.27, 1.7725),  # 1
        (6.218, 2.503, None),
        (30.438, 1.15, 1.60602),
        (9.764, 2.69, None),
        (14.544, 2.146, 1.74077),  # 5
        (49.311, d6, None),
        (INF, 1.5, None),
        (9.532, 2.24, 1.66549),
        (-683.506, 1.475, None),
        (8.561, 2.2, 1.6968),  # 10
        (79.56, 0.98, 1.80518),
        (5.817, 1.016, None),
        (40.428, 2.0, 1.60602),
        (-37.348, d14, None),
        (29.084, 0.6, 1.69895),  # 15
        (14.481, 1.9, 1.6968),
        (-38.926, d17, None),
        (INF, 2.22, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-23")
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
