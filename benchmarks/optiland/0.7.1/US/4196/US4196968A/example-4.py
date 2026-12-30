"""Zoom lens, 11 elements, 1 to 1.4 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d22
    1: (0.5273, 1.805955),
    2: (0.2227, 2.024232),
    3: (0.0226, 2.2244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0409896, 0.00593034, -0.0167327, 0.0157683),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (2.5388, 0.2441, 1.48749),  # 1
        (6.5644, 0.0049, None),
        (1.6844, 0.0879, 1.804),
        (0.6835, 0.415, None),
        (-9.7648, 0.0732, 1.804),  # 5
        (1.2853, 0.1992, None),
        (1.3068, 0.1367, 1.80518),
        (3.8921, d8, None),
        (6.6455, 0.2529, 1.834),
        (-2.7428, 0.127, None),  # 10
        (1.6557, 0.1499, 1.834),
        (27.9064, 0.0859, None),
        (-0.9111, 0.1445, 1.84666),
        (-1.662, 0.0327, None),
        (-2.4266, 0.1108, 1.50048),  # 15
        (-1.1002, 0.0273, None),
        (-16.1119, 0.1382, 1.84666),
        (1.4403, 0.0923, None),
        (-5.2884, 0.1465, 1.50048),
        (-0.9789, 0.0049, None),  # 20
        (4.5065, 0.1465, 1.51821),
        (-2.2867, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4196968A/example-4")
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
