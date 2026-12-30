"""Zoom lens, 6 elements, 6.12 to 23 mm, f/2.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.0, 6.21, 3.76, 0.87511),
    2: (4.29, 9.31, 6.74, 0.870827),
    3: (1.52, 27.3, 1.67, 0.83808),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.58884, 0.00121851, -5.16576e-06, 1.94233e-07, 0.0),
    6: (-0.368649, 1.42548e-05, 3.14446e-06, -2.37539e-09, 5.32019e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (46.462, 1.3, 1.68343),  # 1
        (4.79, 1.9, None),
        (7.607, 1.6, 1.76182),
        (13.722, d4, None),
        (INF, 0.64, None),  # 5
        (4.715, 2.25, 1.80238),
        (31.015, 0.55, 1.80518),
        (4.09, 0.7, None),
        (14.127, 1.45, 1.60311),
        (-16.232, d10, None),  # 10
        (17.96, 1.6, 1.48749),
        (-35.631, d12, None),
        (INF, 2.0, 1.54427),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019911B2/example-3")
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
