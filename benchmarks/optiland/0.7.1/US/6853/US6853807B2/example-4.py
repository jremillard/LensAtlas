"""Zoom lens, 6 elements, 5.8 to 16.7 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d7, d9, d11, d17
    1: (22.039, 0.6, 6.475, 4.243, 0.991774),
    2: (8.57, 0.931, 16.205, 7.651, 0.991911),
    3: (0.6, 1.0, 14.774, 16.983, 0.992047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003144, 4.0741e-06, -1.3254e-07, 8.8372e-10),
    2: (0.0, -0.00014549, -9.0366e-06, 2.3593e-07, -6.859e-09),
    8: (0.0, 0.00060518, 2.2274e-05, -5.4357e-06, 2.4817e-07),
    9: (0.0, 0.0013444, 6.8972e-05, -9.4129e-06, -5.3475e-07),
    15: (0.0, 0.0012639, -1.1077e-05, 4.8956e-06, -1.6001e-07),
}  # fmt: skip


def rows(d4, d7, d9, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-14.542, 1.2, 1.4931),  # 1
        (12.397, 1.494, None),
        (INF, 7.0, 1.84666),
        (INF, d4, None),
        (7.238, 2.651, 1.713),  # 5
        (48.781, 0.677, None),
        (INF, d7, None),
        (25.723, 0.805, 1.84666),
        (10.714, d9, None),
        (42.281, 2.322, 1.4931),  # 10
        (-13.537, d11, None),
        (19.872, 0.8, 1.84666),
        (8.858, 0.1, None),
        (6.329, 2.301, 1.48749),
        (16.784, 0.996, None),  # 15
        (INF, 2.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853807B2/example-4")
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
