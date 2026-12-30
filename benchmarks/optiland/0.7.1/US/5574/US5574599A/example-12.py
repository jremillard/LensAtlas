"""Zoom lens, 10 elements, 21.42 to 29.48 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (8.6, 6.05, 10.026627),
    2: (4.99, 5.57, 13.155408),
    3: (2.5, 5.08, 16.303713),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.82e-05, -2.14e-07, 7.04e-10),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (462.84, 1.39, 1.834),  # 1
        (16.56, 3.36, None),
        (46.27, 1.26, 1.6968),
        (20.33, 1.88, None),
        (20.44, 4.03, 1.80518),  # 5
        (76.19, d6, None),
        (-2143.42, 3.78, 1.51633),
        (-27.09, 0.25, None),
        (18.3, 5.29, 1.58313),
        (-22.63, 1.13, 1.80518),  # 10
        (-91.98, 2.02, None),
        (INF, 2.9, None),
        (88.01, 1.26, 1.80518),
        (19.53, 1.01, None),
        (84.29, 2.9, 1.6393),  # 15
        (-20.06, d16, None),
        (-47.55, 2.52, 1.64769),
        (-22.68, 3.39, None),
        (-12.03, 1.51, 1.713),
        (-51.94, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-12")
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
