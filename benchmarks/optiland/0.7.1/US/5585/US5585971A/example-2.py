"""Zoom lens, 6 elements, 29.01 to 54.35 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.89, 8.499486),
    2: (4.99, 17.97757),
    3: (1.13, 35.54829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.000182161, 3.32441e-06, -8.47425e-08, 3.25524e-09),
    10: (0.0, -4.4453e-05, -1.01111e-07, -2.26853e-09, -3.98911e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (21.577, 1.8, 1.58313),  # 1
        (30.93, 1.2, None),
        (45.831, 1.3, 1.65844),
        (14.709, 1.82, None),
        (INF, 2.0, None),  # 5
        (35.155, 1.0, 1.84666),
        (18.928, 3.88, 1.60311),
        (-11.289, d8, None),
        (-40.105, 2.58, 1.64769),
        (-20.879, 4.43, None),  # 10
        (-10.617, 1.2, 1.713),
        (-156.476, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585971A/example-2")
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
