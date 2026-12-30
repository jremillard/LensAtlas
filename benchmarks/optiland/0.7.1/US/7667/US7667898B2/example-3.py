"""Zoom projection lens, 10 elements, 9.8 to 14.7 mm, f/1.77 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d9, d11, d17
    1: (30.55, 13.22, 2.0),
    2: (12.29, 14.69, 8.8),
    3: (2.04, 15.54, 14.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.29378e-05, -5.60851e-08, 1.93182e-10, -1.84428e-13, 0.0),
    4: (-0.25, 1.54285e-06, -1.34652e-07, 4.01388e-10, -6.46708e-13, -6.27281e-16),
    15: (0.0, 2.46775e-05, 5.27706e-08, 2.52924e-10, -9.17664e-13, 0.0),
}  # fmt: skip


def rows(d9, d11, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.236, 2.5, 1.84666),  # 1
        (21.563, 4.64, None),
        (26.468, 3.5, 1.525),
        (17.645, 11.59, None),
        (-110.701, 1.3, 1.7725),  # 5
        (25.0, 4.2, 1.80518),
        (34.378, 10.23, None),
        (61.813, 4.0, 1.84666),
        (-308.85, d9, None),
        (45.962, 3.04, 1.834),  # 10
        (-1120.646, d11, None),
        (INF, 9.03, None),
        (-21.855, 3.5, 1.84666),
        (121.704, 4.2, 1.58913),
        (-31.472, 2.51, None),  # 15
        (188.033, 7.4, 1.497),
        (-20.153, d17, None),
        (41.358, 4.2, 1.48749),
        (-191.688, 5.0, None),
        (INF, 27.6, 1.5168),  # 20
        (INF, 3.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667898B2/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
