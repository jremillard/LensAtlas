"""Zoom lens, 7 elements, 29.04 to 96.6 mm, f/5.8 to 10.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.51, 10.44, 6.637258),
    2: (9.89, 5.22, 24.80426),
    3: (16.48, 2.06, 49.14523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00012112, -1.0389e-06, 5.3158e-08, -9.8418e-10),
    12: (0.0, 9.6543e-05, 2.0172e-07, -1.1396e-09, 2.1057e-11),
    13: (0.0, 1.4209e-05, -1.2014e-07, 3.8122e-10, -7.5176e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-26.2811, 1.6867, 1.84666),  # 1
        (-43.9546, 0.2322, None),
        (29.6705, 2.8165, 1.51633),
        (-46.584, d4, None),
        (INF, 1.3, None),  # 5
        (-11.4783, 2.6597, 1.741),
        (-197.8995, 0.1948, None),
        (26.4936, 2.968, 1.51823),
        (-18.6119, 0.2648, None),
        (-563.9304, 2.6895, 1.58313),  # 10
        (-13.6507, d11, None),
        (-23.7375, 2.5, 1.52542),
        (-22.5767, 3.0176, None),
        (-11.5482, 1.6, 1.7859),
        (-140.251, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-7")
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
