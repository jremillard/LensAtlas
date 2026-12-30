"""Zoom lens, 7 elements, 7.84 to 30.176 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (29.24, 3.55, 5.04, 0.6543382),
    2: (12.49, 13.22, 4.0, 0.6206099),
    3: (3.1, 28.68, 4.1, 0.5839193),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.581, -9.74609e-11, 6.60366e-08, -1.64695e-09),
    6: (0.0, -3.89622e-05, -2.55361e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (110.048, 2.0, 1.804),  # 1
        (8.847, 3.52, None),
        (15.019, 2.6, 1.80518),
        (34.932, d4, None),
        (INF, 0.3, None),  # 5
        (17.789, 1.92, 1.6935),
        (-62.142, 0.1, None),
        (7.284, 2.3, 1.618),
        (15.673, 2.5, 1.84666),
        (5.221, 2.6, None),  # 10
        (29.011, 1.15, 1.51742),
        (482171.189, d12, None),
        (26.0, 2.47, 1.48749),
        (-26.0, d14, None),
        (INF, 0.96, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075732B2/example-7")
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
