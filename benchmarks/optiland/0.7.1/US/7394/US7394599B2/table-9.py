"""Zoom projection lens, 14 elements, 15.92 to 30.85 mm, f/2.29 to 3.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d23, d27
    1: (1.04, 26.03, 34.0, 0.4898306),
    2: (5.05, 9.4, 46.61, 0.4967826),
    3: (1.05, 1.07, 58.95, 0.4900218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-14.0134, 4.06071e-05, -8.21033e-08, 4.92241e-10, -1.61981e-12, 3.55796e-15),
    18: (-32.3592, 3.59131e-05, 1.4249e-08, 5.85171e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (226.593, 2.55, 1.48749),  # 1
        (-211.28, d2, None),
        (51.147, 2.0, 1.8061),
        (13.298, 5.17, None),
        (-50.472, 2.31, 1.7725),  # 5
        (32.189, 8.53, 1.80518),
        (-56.316, 2.54, None),
        (-14.688, 5.53, 1.7725),
        (-33.957, 0.2, None),
        (347.087, 2.73, 1.6968),  # 10
        (-58.189, d11, None),
        (22.82, 6.03, 1.48749),
        (-113.138, 0.97, None),
        (37.475, 4.03, 1.497),
        (-105.204, 2.71, None),  # 15
        (-41.182, 1.2, 1.7859),
        (29.601, 3.54, 1.51633),
        (-133.897, 5.6, None),
        (-89.498, 1.2, 1.8042),
        (29.828, 5.98, 1.48749),  # 20
        (-29.634, 0.2, None),
        (-1146.189, 4.32, 1.497),
        (-29.596, d23, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-9")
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
