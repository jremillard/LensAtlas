"""Zoom lens, 3 elements, 1.9 to 3.6 mm, f/3.19 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.095  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (3.837, 0.8, 1.199747),
    2: (1.842, 1.254, 1.255645),
    3: (0.8, 1.792, 1.223882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0093755, 0.0091669, -0.0021303, 0.00014652),
    2: (0.0, -0.024926, 0.032313, -0.011464, 0.0),
    3: (0.0, -0.0030635, -0.037628, 0.025327, 0.0),
    6: (0.0, -0.070794, 0.50525, -0.92562, 0.0),
    7: (0.0781, 0.0051054, 0.11223, -0.095389, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (6.444, 0.8, 1.58913),  # 1
        (1.8, d2, None),
        (1.928, 1.413, 1.5834),
        (1.603, 0.1, None),
        (INF, 0.0, None),  # 5
        (1.6, 1.15, 1.5168),
        (-2.678, d7, None),
        (INF, 0.8, 1.5168),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-3")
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
