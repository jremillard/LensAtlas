"""Zoom lens, 9 elements, 29.6 to 160.3 mm, f/4.2 to 8.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d15
    1: (13.32, 11.73, 6.0),
    2: (9.76, 6.57, 21.4),
    3: (5.09, 4.26, 43.6),
    4: (0.5, 3.12, 87.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, 4.8178e-05, 5.0097e-08, 1.3449e-10, 2.9182e-12, -3.5994e-14, 1.2406e-16),
    9: (0.0, 6.7164e-05, 1.7562e-07, 4.9909e-09, -3.6481e-11, 1.7331e-13, 2.2697e-15),
}  # fmt: skip


def rows(d3, d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-28.134, 1.2, 1.7762),  # 1
        (79.196, 2.53, 1.7343),
        (-100.279, d3, None),
        (19.591, 3.98, 1.5914),
        (6681.9, 0.1, None),  # 5
        (59.267, 1.3, 1.8127),
        (22.155, 6.48, 1.4891),
        (-23.391, d8, None),
        (81.648, 5.81, 1.5187),
        (-37.0, 0.82, None),  # 10
        (-19.642, 1.0, 1.8396),
        (84.909, 3.37, 1.7471),
        (-20.148, 2.55, None),
        (-10.873, 1.02, 1.7762),
        (-102.707, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-vi")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
