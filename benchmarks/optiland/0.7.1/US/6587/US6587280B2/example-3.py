"""Zoom lens for a video camera, 11 elements, 1 to 9.66 mm, f/1.65 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d13, d15, d18, d22
    1: (0.13, 1.24, 0.53, 0.81, 0.34, 0.6943),
    2: (1.17, 0.47, 0.79, 0.61, 0.54, 0.6922),
    3: (2.93, 0.1, 0.16, 0.95, 0.2, 0.7392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.18947, -0.0127818, -0.117842, 1.01956, -4.29624, 6.68912),
    14: (-0.499445, -0.026321, 0.0224463, -0.00813702, 0.0, 0.0),
    15: (-2037.61, -0.000932678, 0.0340787, -0.0194903, 0.00295735, 0.0),
    18: (-31.3859, -0.0696114, 0.226976, -0.241488, 0.0986735, 0.0434007),
}  # fmt: skip


def rows(d5, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.691, 0.17, 1.84666),  # 1
        (3.562, 0.83, 1.772499),
        (-21.876, 0.04, None),
        (3.046, 0.41, 1.804),
        (5.919, d5, None),  # 5
        (2.599, 0.12, 1.882997),
        (0.782, 0.34, None),
        (-1.158, 0.12, 1.882997),
        (2.45, 0.02, None),
        (1.83, 0.35, 1.84666),  # 10
        (-1.706, 0.12, 1.834807),
        (-6.229, d12, None),
        (INF, d13, None),
        (1.52, 0.65, 1.58313),
        (-28.125, d15, None),  # 15
        (1.768, 0.12, 1.92286),
        (1.073, 0.77, 1.622977),
        (-2.936, d18, None),
        (-6.186, 0.12, 1.882997),
        (8.143, 0.18, None),  # 20
        (INF, 0.9, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587280B2/example-3")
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
