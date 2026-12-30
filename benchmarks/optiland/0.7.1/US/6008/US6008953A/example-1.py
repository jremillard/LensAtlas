"""Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (11.12, 7.808078),
    2: (3.56, 36.753714),
    3: (1.45, 58.551667),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.394, 0.0001876, 1.895e-06, -6.44e-09, 6.828e-10),
    10: (66.95, 8.199e-05, 1.02e-06, -1.057e-08, 1.944e-10),
    11: (0.0, 6.831e-06, 6.229e-07, -1.408e-08, 1.871e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-23.54, 1.5, 1.72874),  # 1
        (145.49, 0.28, None),
        (65.99, 5.48, 1.51633),
        (-13.37, 0.24, None),
        (-11.02, 1.0, 1.84665),  # 5
        (-13.51, 0.54, None),
        (-109.76, 2.8, 1.48749),
        (-11.25, 0.5, None),
        (INF, d9, None),
        (-75.2, 2.8, 1.73077),  # 10
        (-41.06, 4.92, None),
        (-10.17, 1.5, 1.77249),
        (-41.89, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-1")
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
