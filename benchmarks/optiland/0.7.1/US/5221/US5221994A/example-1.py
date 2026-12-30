"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (0.13, 3.22, 1.11, 0.82, 0.9089498),
    2: (1.92, 1.44, 0.5, 1.43, 0.9101019),
    3: (3.11, 0.25, 1.15, 0.86, 0.8348774),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01421, 0.006464, -0.002421),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (4.946, 0.163, 1.80518),  # 1
        (3.033, 1.09, 1.58913),
        (-26.51, 0.032, None),
        (2.977, 0.327, 1.60311),
        (4.339, d5, None),  # 5
        (3.442, 0.098, 1.883),
        (1.034, 0.588, None),
        (-1.24, 0.082, 1.48749),
        (1.691, 0.295, 1.84666),
        (11.299, d10, None),  # 10
        (INF, 0.245, None),
        (2.573, 0.59, 1.58313),
        (-2.662, 0.049, None),
        (-2.183, 0.114, 1.7859),
        (-4.267, d15, None),  # 15
        (4.143, 0.114, 1.84666),
        (1.549, 0.639, 1.51742),
        (-2.843, 0.024, None),
        (3.107, 0.278, 1.51633),
        (9.523, d20, None),  # 20
        (INF, 0.819, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221994A/example-1")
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
