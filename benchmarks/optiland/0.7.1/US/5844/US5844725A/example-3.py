"""Zoom lens, 7 elements, 28.95 to 68 mm, f/5.7 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (13.76, 6.314351),
    2: (6.88, 23.806618),
    3: (2.93, 47.43955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001188, 6.421e-07, 0.0, 0.0),
    13: (0.0, 3.257e-05, 2.639e-07, -5.244e-09, 8.606e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (77.5, 1.5, 1.69895),  # 1
        (200.26, 1.63, None),
        (-16.77, 1.3, 1.6691),
        (39.61, 1.21, None),
        (34.15, 3.11, 1.51633),  # 5
        (-19.4, 1.8, None),
        (41.23, 0.9, 1.80518),
        (20.19, 3.61, 1.51633),
        (-14.0, 0.7, None),
        (INF, d10, None),  # 10
        (-27.02, 3.14, 1.6727),
        (-15.5, 3.86, None),
        (-10.94, 1.5, 1.7432),
        (-220.38, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-3")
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
