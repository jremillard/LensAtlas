"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.65 to 6.18. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d14, d18
    1: (25.2, 2.75, 1.55, 1.004666),
    2: (6.33, 11.52, 3.41, 1.013546),
    3: (1.2, 26.25, 5.2, 1.004764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00020239, 5.1004e-07, -7.9229e-08, 4.0844e-10),
    6: (-14.9562, 0.00081913, -1.1768e-05, 6.3499e-07, 7.1785e-09),
    7: (-0.1019, 0.00017201, 1.3606e-05, -2.6313e-07, 3.2648e-08),
    11: (0.0, -0.0002657, -4.0829e-06, -1.1997e-07, 0.0),
    13: (0.0, -0.0011368, 6.023e-05, -7.5498e-07, 1.6295e-08),
    14: (0.0, -0.0013803, 8.3402e-05, -1.8808e-06, 4.7716e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-61.9579, 1.1, 1.768),  # 1
        (7.5815, 2.5, None),
        (14.4505, 2.1372, 1.84666),
        (45.3315, d4, None),
        (INF, 0.8, None),  # 5
        (13.8143, 1.75, 1.6935),
        (-283.9706, 0.1, None),
        (6.8697, 2.794, 1.48749),
        (36.8382, 3.1, 1.84666),
        (5.9376, 2.9948, None),  # 10
        (8.5549, 2.9, 1.8061),
        (12.5272, d12, None),
        (34.1994, 2.1173, 1.58313),
        (-31.9012, d14, None),
        (INF, 0.95, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110187B2/embodiment-8")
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
