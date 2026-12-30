"""Zoom lens, 7 elements, 7.2 to 20.8 mm, f/3.56 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (17.273, 2.857, 6.117802),
    2: (7.558, 7.478, 6.123151),
    3: (1.835, 15.321, 6.126112),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00020241, -6.1087e-06, 2.6104e-07, -7.5184e-09, -4.5052e-11),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (12.731, 0.952, 1.781),  # 1
        (6.618, 2.476, None),
        (26.535, 0.952, 1.805),
        (7.583, 1.127, None),
        (11.223, 2.571, 1.84506),  # 5
        (35.591, d6, None),
        (INF, 1.5, None),
        (11.221, 2.226, 1.6228),
        (-36.249, 0.109, None),
        (6.585, 1.683, 1.6228),  # 10
        (18.995, 0.355, None),
        (-227.814, 2.361, 1.80518),
        (5.124, 1.398, None),
        (13.398, 1.92, 1.65446),
        (-25.464, d15, None),  # 15
        (INF, 3.81, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-10")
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
