"""Zoom lens, 12 elements, 1 to 7.6 mm, f/2.05 to 2.75. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d22
    1: (0.2, 2.25, 1.71, 1.919493),
    2: (2.5, 1.13, 1.5, 2.132968),
    3: (4.04, 0.39, 2.15, 1.482403),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.028641, -0.007529, 0.0025511),
}  # fmt: skip


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.329, 0.207, 1.80518),  # 1
        (4.462, 0.905, 1.51633),
        (-19.331, 0.037, None),
        (4.131, 0.641, 1.65844),
        (18.94, d5, None),  # 5
        (7.189, 0.132, 1.8061),
        (0.905, 0.38, None),
        (-1.352, 0.132, 1.51742),
        (1.352, 0.396, 1.80518),
        (-6.198, d10, None),  # 10
        (INF, 0.283, None),
        (1.5581, 0.377, 1.58313),
        (1.851, d13, None),
        (5.722, 0.132, 1.84666),
        (2.771, 0.13, None),  # 15
        (18.607, 0.396, 1.51633),
        (-3.162, 0.028, None),
        (2.6, 0.773, 1.60311),
        (-2.015, 0.132, 1.84666),
        (-3.283, 0.566, None),  # 20
        (INF, 0.754, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341243A/example-5")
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
