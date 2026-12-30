"""Zoom lens, 7 elements, 1.6 to 4.6 mm, f/2.44 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.08  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (2.923, 7.717, 0.897, 1.207061),
    2: (4.841, 2.047, 4.648, 1.20984),
    3: (3.019, 1.0, 7.518, 1.21126),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0019149, 0.0014015, -0.00037347, 3.101e-05),
    4: (0.0, -0.0067645, -6.0143e-05, -0.00046412, 0.0),
    11: (0.0, 0.0037565, 0.00066871, -8.0434e-05, 0.0),
    13: (0.0, 0.0052954, -0.0007558, 0.00015734, 0.0),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (7.967, 0.8, 1.7545),  # 1
        (3.205, d2, None),
        (14.015, 1.0, 1.5251),
        (2.338, 2.084, None),
        (5.334, 3.47, 1.84666),  # 5
        (8.028, d6, None),
        (INF, 0.6, None),
        (4.296, 3.644, 1.7605),
        (-4.2, 0.01, 1.514),
        (-4.2, 0.75, 1.84666),  # 10
        (-159.225, d11, None),
        (-8.166, 2.207, 1.5251),
        (-3.963, 0.5, None),
        (INF, 3.4, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721106B2/example-8")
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
