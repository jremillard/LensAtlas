"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.75 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (10.102, 1.0, 1.055, 2.020318),
    2: (5.348, 3.88, 0.8, 2.034501),
    3: (1.5, 6.996, 1.067, 1.983722),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00019398, 4.7895e-07, 4.6069e-08),
    14: (0.0, -0.00037579, -1.1089e-06, 8.7379e-08),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (17.928, 1.2, 1.5834),  # 1
        (9.608, 1.325, None),
        (19.41, 0.9, 1.8028),
        (5.204, 1.288, None),
        (7.294, 1.94, 1.84666),  # 5
        (14.586, d6, None),
        (INF, 1.5, None),
        (6.594, 4.206, 1.81063),
        (-10.411, 0.208, None),
        (-7.27, 0.6, 1.70098),  # 10
        (5.447, 0.504, None),
        (10.684, 2.062, 1.7545),
        (-20.769, d13, None),
        (6.351, 2.209, 1.5251),
        (12.184, d15, None),  # 15
        (INF, 3.4, 1.54426),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-10")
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
