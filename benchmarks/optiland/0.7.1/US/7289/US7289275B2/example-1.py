"""Zoom lens, 7 elements, 5.5 to 17.28 mm, f/2.9 to 5.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (19.11, 4.06, 4.71, 0.496925),
    2: (3.2, 13.91, 4.36, 2.977235),
    3: (3.22, 19.62, 3.92, 0.494323),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.57051, 0.0010004, 2.52797e-06, -2.11744e-07, 5.48035e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (49.729, 1.5, 1.68343),  # 1
        (4.941, 2.8, None),
        (8.81, 1.7, 1.84666),
        (14.324, d4, None),
        (INF, 0.7, None),  # 5
        (14.614, 1.75, 1.696797),
        (-47.546, 0.1, None),
        (6.508, 2.35, 1.603112),
        (-14.435, 1.85, 1.8061),
        (5.344, 1.36, None),  # 10
        (44.265, 1.5, 1.772499),
        (-20.712, d12, None),
        (17.6, 1.5, 1.48749),
        (-37.974, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
