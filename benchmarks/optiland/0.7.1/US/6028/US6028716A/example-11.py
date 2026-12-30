"""Zoom lens, 11 elements, 28.84 to 101.06 mm, f/4.33 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d11, d16, d20
    1: (1.28, 12.25, 1.5, 12.88, 8.689379),
    2: (2.1, 7.33, 3.84, 5.14, 31.141484),
    3: (3.02, 0.79, 6.59, 0.8, 64.703022),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (4.465, -2.734e-05, -1.812e-07, 2.051e-09),
}  # fmt: skip


def rows(d2, d6, d11, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (89.26, 3.3, 1.51633),  # 1
        (-73.65, d2, None),
        (-43.75, 1.2, 1.804),
        (18.2, 1.66, None),
        (21.94, 3.0, 1.84665),  # 5
        (101.94, d6, None),
        (16.54, 0.9, 1.84665),
        (11.47, 4.8, 1.48749),
        (-22.49, 1.1, 1.84665),
        (-25.48, 0.8, None),  # 10
        (INF, d11, None),
        (-24.98, 1.6, 1.80518),
        (-47.12, 1.6, None),
        (-35.21, 1.9, 1.65159),
        (-88.13, 3.5, 1.77249),  # 15
        (-15.9, d16, None),
        (-28.58, 2.1, 1.84665),
        (-19.52, 3.33, None),
        (-17.07, 1.8, 1.804),
        (93.48, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/example-11")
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
