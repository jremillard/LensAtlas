"""Zoom lens, 13 elements, 9.55 to 54.07 mm, f/1.48 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.48  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (1.092, 21.125, 0.92, 6.292341),
    2: (11.988, 7.257, 3.892, 6.293885),
    3: (19.252, 3.016, 0.869, 6.310069),
}

ASPHERES = {  # surface: K, A4, A6
    20: (1.8, -3.9948e-05, 1.7405e-09),
}  # fmt: skip


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (78.102, 1.5, 1.805),  # 1
        (30.415, 6.1, 1.603),
        (-78.618, 0.1, None),
        (22.564, 3.6, 1.603),
        (47.473, d5, None),  # 5
        (35.608, 0.9, 1.786),
        (10.48, 2.97, None),
        (-12.302, 0.9, 1.713),
        (12.302, 3.0, 1.805),
        (-619.498, d10, None),  # 10
        (-19.632, 0.8, 1.541),
        (-282.54, d12, None),
        (61.195, 3.8, 1.713),
        (-21.053, 1.5, None),
        (INF, 2.25, None),  # 15
        (23.6368, 3.1, 1.713),
        (1089.8, 2.16, None),
        (-18.34, 1.9, 1.847),
        (-30.9168, 10.664, None),
        (18.9222, 1.48, 1.844),  # 20
        (8.8262, 6.04, 1.546),
        (-21.5958, 5.0, None),
        (INF, 7.5, 1.517),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4948239A/table-3")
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
