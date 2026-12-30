"""Zoom lens, 10 elements, 29.06 to 77.23 mm, f/3.4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17, d20
    1: (34.93, 0.5, 3.0, 38.114181),
    2: (12.18, 7.85, 13.25, 38.129546),
    3: (1.05, 20.98, 23.0, 38.16749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.672e-06, -6.692e-09, 1.665e-11, -9.108e-14),
    20: (0.0, 5.944e-06, -5.897e-09, 9.551e-11, -1.921e-13),
}  # fmt: skip


def rows(d6, d16, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (57.34, 1.5, 1.8061),  # 1
        (19.73, 9.09, None),
        (908.73, 1.3, 1.713),
        (41.87, 0.2, None),
        (31.66, 5.1, 1.76182),  # 5
        (175.18, d6, None),
        (33.01, 3.0, 1.7725),
        (-10140.21, 0.2, None),
        (16.64, 3.5, 1.8061),
        (35.32, 1.3, None),  # 10
        (69.48, 2.53, 1.80518),
        (12.9, 3.5, None),
        (INF, 0.5, None),
        (65.28, 3.4, 1.60562),
        (-22.9, 1.51, 1.76182),  # 15
        (-52.6, d16, None),
        (INF, d17, None),
        (-36.55, 1.3, 1.834),
        (-4131.82, 5.69, 1.60342),
        (-24.97, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991091A/example-4")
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
