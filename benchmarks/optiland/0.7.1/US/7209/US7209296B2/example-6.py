"""Zoom lens, 4 elements, 6.081 to 18.215 mm, f/3.2 to 5.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (14.5976, 8.0615),
    2: (4.7205, 12.0938),
    3: (1.0, 16.7288),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -5.9981e-05, 0.0, 0.0),
    2: (-0.6453, 0.00023718, 0.0, 0.0),
    6: (0.0, -0.001112, 1.0075e-05, -1.665e-05),
    7: (0.0, 0.0032283, -0.00079085, 3.2257e-05),
    8: (0.0, 0.0045672, -0.0007908, 2.1571e-05),
    9: (13.2252, 0.0039321, -0.00010714, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (75.3593, 1.0, 1.7432),  # 1
        (4.8561, 1.5218, None),
        (7.443, 1.7503, 1.90366),
        (13.6272, d4, None),
        (INF, -0.3, None),  # 5
        (4.6713, 3.5824, 1.497),
        (-6.6499, 0.2264, None),
        (-18.5581, 1.0, 1.68893),
        (15.0264, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209296B2/example-6")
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
