"""Zoom lens, 6 elements, 39.32 to 125.595 mm, f/4.86 to 12.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (14.17, 9.85),
    2: (6.34, 37.79),
    3: (1.86, 88.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (72.859, 3.22274e-05, 4.62585e-07, -4.86977e-08, 1.82364e-09, -3.17805e-11),
    7: (-83.787, 4.51047e-05, 1.68665e-07, 8.48532e-09, -9.3458e-11, 3.41451e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (689.141, 1.5, 1.8061),  # 1
        (57.969, 5.71, None),
        (81.167, 1.59, 1.6727),
        (25.787, 4.74, 1.56384),
        (-13.975, 1.0, None),  # 5
        (INF, d6, None),
        (-84.149, 2.0, 1.52542),
        (-236.129, 0.39, None),
        (-1331.61, 3.25, 1.58144),
        (-41.906, 4.04, None),  # 10
        (-11.038, 1.55, 1.72916),
        (-47.95, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-10")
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
