"""Zoom lens, 12 elements, 4.97 to 68.48 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.55, 19.59, 5.87, 6.21, 1.057795),
    2: (18.49, 1.65, 5.33, 6.75, 1.047163),
    3: (19.43, 0.71, 9.23, 2.86, 1.049961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-1.3677, -3.5421e-07, -2.6458e-07, 1.2147e-08, -1.1268e-10, -1.33342e-12),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (43.681, 1.2, 1.84666),  # 1
        (23.079, 4.21, 1.6968),
        (3595.56, 0.17, None),
        (20.843, 2.68, 1.6968),
        (47.982, d5, None),  # 5
        (26.306, 0.6, 1.84666),
        (5.713, 2.62, None),
        (-14.648, 0.6, 1.834),
        (22.013, 0.54, None),
        (13.116, 2.5, 1.92286),  # 10
        (-13.116, 0.2, None),
        (-10.22, 0.6, 1.7495),
        (56.363, d13, None),
        (12.194, 2.2, 1.6935),
        (-78.656, 1.36, None),  # 15
        (INF, 3.41, None),
        (22.092, 0.65, 1.92286),
        (9.687, 0.33, None),
        (16.3, 1.5, 1.48749),
        (-55.16, d20, None),  # 20
        (14.157, 2.3, 1.744),
        (-14.157, 0.6, 1.84666),
        (-55.529, d23, None),
        (INF, 2.4, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7782544B2/embodiment-2")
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
