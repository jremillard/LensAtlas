"""Zoom projection lens, 14 elements, 15.92 to 30.86 mm, f/2.29 to 3.32. Optiland 0.7.1.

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
    1: (1.56, 25.59, 34.0, 0.5048831),
    2: (5.25, 9.24, 46.66, 0.5111846),
    3: (1.04, 1.07, 59.05, 0.504038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-13.0414, 4.07372e-05, -8.49576e-08, 5.34789e-10, -1.83531e-12, 3.9002e-15),
    18: (-50.317, 3.76578e-05, 2.84924e-08, 8.07136e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (258.62, 2.5, 1.5168),  # 1
        (-214.755, d2, None),
        (51.144, 2.0, 1.8061),
        (13.108, 5.35, None),
        (-43.586, 2.49, 1.7725),  # 5
        (42.95, 8.61, 1.80518),
        (-46.865, 2.16, None),
        (-15.01, 4.93, 1.8042),
        (-35.395, 0.2, None),
        (324.928, 2.83, 1.67003),  # 10
        (-51.898, d11, None),
        (22.058, 6.2, 1.497),
        (-106.095, 0.2, None),
        (45.63, 3.57, 1.48749),
        (-163.52, 3.43, None),  # 15
        (-41.8, 1.2, 1.8042),
        (43.335, 3.09, 1.51633),
        (-111.475, 5.76, None),
        (-118.589, 1.2, 1.8061),
        (28.912, 6.12, 1.48749),  # 20
        (-29.096, 0.2, None),
        (-250.5, 4.08, 1.497),
        (-29.878, d23, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-10")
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
