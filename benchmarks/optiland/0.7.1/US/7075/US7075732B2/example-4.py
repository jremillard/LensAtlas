"""Zoom lens, 8 elements, 5.9 to 28.525 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (34.95, 3.84, 5.12, 1.01762),
    2: (9.91, 11.2, 6.76, 1.022045),
    3: (2.6, 36.06, 0.52, 1.037161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.595, 8.57632e-06, 2.89918e-08, 1.2017e-09, -2.23755e-11),
    8: (-2.293, 5.18474e-05, -3.33636e-07, -1.97514e-09, 0.0),
    13: (-0.059, 9.11545e-08, 8.13085e-07, -1.6081e-10, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.444, 1.2, 1.6393),  # 1
        (15.5, 3.6, None),
        (35.523, 1.3, 1.7432),
        (8.249, 3.89, None),
        (13.662, 2.8, 1.84666),  # 5
        (22.847, d6, None),
        (INF, 0.8, None),
        (14.631, 1.4, 1.7725),
        (34.012, 0.1, None),
        (10.239, 3.19, 1.7725),  # 10
        (26.955, 1.83, 1.84666),
        (7.358, 1.71, None),
        (36.6, 3.14, 1.58313),
        (-21.35, d14, None),
        (16.805, 2.7, 1.497),  # 15
        (-153.231, d16, None),
        (INF, 1.3, 1.54771),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075732B2/example-4")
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
