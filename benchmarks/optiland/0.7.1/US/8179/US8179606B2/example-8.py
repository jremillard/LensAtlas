"""Projection zoom lens, 14 elements, 1 to 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d23, d27
    1: (0.797, 2.197, 0.139, 0.913, 0.023, -0.007078029),
    2: (0.371, 1.251, 1.253, 0.427, 0.765, -0.01687238),
    3: (0.266, 0.037, 1.81, 0.307, 1.648, -0.0319522),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.40873, -0.0328408, 0.418965, -0.248854, -0.0404159, 0.0841761, 0.000878623, -0.0199736, -0.0036084, 0.00869305, -0.00206312),
    2: (-3.62835, -0.0283673, 0.348898, -0.238443, 0.0112074, 0.0207016, 0.00502088, -0.0022592, -0.00119316, 0.00265751, -0.00133643),
}  # fmt: skip


def rows(d6, d10, d13, d15, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-2.331, 0.217, 1.491),  # 1
        (-2.393, 0.07, None),
        (-21.642, 0.094, 1.67),
        (1.475, 0.593, None),
        (-2.806, 0.078, 1.497),  # 5
        (4.424, d6, None),
        (5.854, 0.336, 1.5955),
        (-4.735, 0.01, None),
        (4.564, 0.235, 1.6129),
        (-17.461, d10, None),  # 10
        (2.801, 0.194, 1.5814),
        (-3.136, 0.057, 1.8052),
        (-6.766, d13, None),
        (-2.438, 0.052, 1.5163),
        (3.149, d15, None),  # 15
        (8.201, 0.059, 1.834),
        (1.417, 0.375, 1.497),
        (-1.381, 0.046, None),
        (-1.091, 0.07, 1.834),
        (-7.507, 0.293, 1.497),  # 20
        (-1.458, 0.009, None),
        (7.433, 0.422, 1.497),
        (-1.702, d23, None),
        (8.719, 0.147, 1.8052),
        (-13.028, 1.74, None),  # 25
        (INF, 1.69, 1.5163),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8179606B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
