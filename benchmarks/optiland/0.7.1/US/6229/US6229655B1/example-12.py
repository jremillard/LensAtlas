"""Zoom lens, 7 elements, 5.4 to 12 mm, f/2.55 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (15.531, 1.0, 2.038403),
    2: (7.207, 3.334, 2.043049),
    3: (1.5, 6.995, 1.99964),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00017978, -3.0828e-07, 7.1904e-08),
    12: (0.0, -0.0018066, -5.4257e-05, -7.6508e-06),
    15: (0.0, 0.00029756, -6.2953e-06, -7.7785e-08),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (64.355, 0.65, 1.48749),  # 1
        (9.616, 1.136, None),
        (15.072, 1.4, 1.5251),
        (6.352, 1.939, None),
        (8.584, 2.06, 1.84877),  # 5
        (12.547, d6, None),
        (INF, 1.5, None),
        (5.666, 3.346, 1.7545),
        (-8.847, 0.1, None),
        (-7.39, 0.6, 1.5834),  # 10
        (4.818, 0.4, None),
        (6.048, 2.459, 1.5251),
        (9.906, d13, None),
        (11.941, 1.979, 1.5251),
        (-29.235, 0.5, None),  # 15
        (INF, 3.4, 1.54426),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-12")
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
