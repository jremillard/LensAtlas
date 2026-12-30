"""Zoom lens, 12 elements, 28.85 to 101 mm, f/3.3 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d10, d16, d22
    1: (1.23, 8.73, 0.79, 10.75, 7.295796),
    2: (2.21, 4.75, 4.84, 4.72, 25.875035),
    3: (5.15, 0.81, 8.26, 0.85, 55.335138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (4.963, -6.074e-05, -3.607e-07, -3.331e-09),
    16: (-2.664, -0.0001127, 1.634e-07, -1.376e-09),
}  # fmt: skip


def rows(d2, d6, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (424.11, 2.4, 1.51633),  # 1
        (-60.06, d2, None),
        (-38.54, 1.2, 1.804),
        (19.56, 1.35, None),
        (21.49, 2.9, 1.84665),  # 5
        (176.01, d6, None),
        (15.65, 0.9, 1.84665),
        (11.27, 4.5, 1.48749),
        (-21.44, 0.9, 1.84665),
        (-29.88, d10, None),  # 10
        (INF, 3.0, None),
        (-24.67, 2.55, 1.80518),
        (-47.29, 0.5, None),
        (-36.54, 1.0, 1.65159),
        (155.75, 5.8, 1.77249),  # 15
        (-14.23, d16, None),
        (-28.76, 2.3, 1.84665),
        (-20.2, 0.3, None),
        (-25.76, 1.3, 1.69679),
        (-80.69, 3.51, None),  # 20
        (-18.83, 1.5, 1.77249),
        (431.9, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236517B1/example-3")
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
