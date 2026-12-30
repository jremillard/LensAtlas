"""Zoom lens, 10 elements, 6 to 34.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16
    1: (0.615, 12.62, 2.527, 4.136),
    2: (12.29, 0.945, 5.289, 1.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.0, 0.00017233, 9.2891e-07, 1.7204e-08, -5.058e-10),
    16: (1.0, 0.00035979, 9.7801e-06, -1.0941e-06, -1.2485e-08),
}  # fmt: skip


def rows(d5, d10, d13, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (35.805, 1.024, 1.847),  # 1
        (18.205, 3.278, 1.697),
        (310.629, 0.102, None),
        (15.877, 2.356, 1.697),
        (44.835, d5, None),  # 5
        (18.086, 0.922, 1.773),
        (5.747, 2.151, None),
        (-8.786, 0.922, 1.773),
        (19.928, 1.742, 1.847),
        (-33.548, d10, None),  # 10
        (INF, 1.024, None),
        (9.493, 2.254, 1.623),
        (32.689, d13, None),
        (10.403, 0.922, 1.847),
        (5.421, 4.098, 1.623),  # 15
        (-13.543, d16, None),
        (-5.522, 1.024, 1.878),
        (-5.888, 5.107, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8212898B2/table-6")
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
print(json.dumps(out))
