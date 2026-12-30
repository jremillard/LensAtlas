"""Zoom lens, 6 elements, 3.74849 to 11.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d5, d11, d13
    1: (11.74, 6.69, 2.0, 2.996169),
    2: (2.17, 2.61, 5.62, 3.00087),
    3: (1.2, 1.2, 7.49, 2.986143),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-1.06318, 0.00110799, -3.27073e-06),
    11: (-206.156, 0.00251718, 0.00015),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (205.814, 1.0, 1.7433),  # 1
        (3.621, 1.35, None),
        (6.37, 2.1, 1.64769),
        (46.696, d4, None),
        (INF, d5, None),  # 5
        (4.88, 2.2, 1.834),
        (-76.972, 0.18, None),
        (-20.357, 1.6, 1.84666),
        (3.588, 0.11, None),
        (3.929, 1.9, 1.73077),  # 10
        (-84.003, d11, None),
        (INF, 3.1, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6208472B1/example-1")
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
