"""Zoom projector lens 172 to 332 mm, F/4.5, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (187.5544, 2.3927),
    2: (9.0, 175.5812),
    3: (73.2518, 83.8534),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 6.8242e-08, -1.355e-13, 2.6193e-17, 3.6012e-21, 4.3287e-26, -1.9037e-29),
    4: (0.0, -2.7254e-08, 7.8741e-13, 4.8712e-16, -1.9468e-20, -6.6543e-24, 1.2531e-27),
    8: (0.0, -2.2833e-08, -2.0492e-12, 2.9533e-16, 1.022e-19, -7.2719e-23, 9.9432e-27),
    14: (0.0, -6.6254e-08, -3.7817e-13, 8.2025e-17, -3.4893e-20, -1.2778e-23, 3.067e-27),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 35.0, None),  # 1
        (291.6506, 14.691, 1.49354),
        (91.5528, 85.1, None),
        (-252.9235, 8.85, 1.49354),
        (1880.2089, 0.2, None),  # 5
        (201.3033, 12.0, 1.79179),
        (394.1693, d7, None),
        (195.0503, 19.0, 1.49354),
        (-535.02, 72.85547, None),
        (-123.0726, 12.0, 1.67764),  # 10
        (386.471, 0.46806, None),
        (359.6228, 28.0, 1.52458),
        (-155.1373, 0.43917, None),
        (-653.2521, 21.75465, 1.49354),
        (-127.7701, d15, None),  # 15
        (INF, 1.5, 1.52458),
        (INF, -145.0, None),
        (INF, 499.7688, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-5")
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
