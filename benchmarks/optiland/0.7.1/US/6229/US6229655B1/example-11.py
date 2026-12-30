"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.97 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (16.482, 1.0, 1.131, 2.683382),
    2: (8.078, 1.802, 2.007, 2.657424),
    3: (1.5, 2.808, 3.472, 2.597731),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00024372, -1.0309e-07, 8.4837e-08),
    10: (0.0, -0.0035107, -0.00017279, -8.0824e-06),
    13: (0.0, 0.00011613, -3.4635e-05, 6.6386e-07),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-112.214, 1.2, 1.63347),  # 1
        (7.682, 1.473, None),
        (17.799, 2.175, 1.5834),
        (274.206, d4, None),
        (INF, 1.5, None),  # 5
        (5.066, 2.164, 1.84746),
        (-15.255, 0.208, None),
        (-13.752, 0.8, 1.7985),
        (7.64, 0.352, None),
        (8.419, 1.2, 1.5834),  # 10
        (4.7, d11, None),
        (40.534, 2.262, 1.51838),
        (-6.756, d13, None),
        (INF, 3.4, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-11")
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
