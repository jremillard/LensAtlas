"""Zoom lens, 10 elements, 38.84 to 145.73 mm, f/4.66 to 8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (4.321, 22.448, 6.881731),
    2: (29.658, 10.657, 28.93545),
    3: (42.839, 1.971, 73.59831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.93445e-05, -1.50253e-07, 1.92682e-10, -1.60987e-11),
    16: (0.0, -9.46178e-06, -4.54434e-08, 2.36569e-10, -6.10403e-13),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-38.1083, 2.0, 1.84666),  # 1
        (-53.0255, 0.2, None),
        (127.8801, 3.791, 1.54771),
        (-57.8439, d4, None),
        (-29.199, 1.2, 1.696797),  # 5
        (15.2142, 2.823, 1.755502),
        (134.5227, 3.035, None),
        (24.6491, 3.146, 1.48749),
        (-37.2112, 1.2, 1.84666),
        (38.622, 0.738, None),  # 10
        (-389.1359, 2.984, 1.638539),
        (-16.7335, 0.2, None),
        (29.0707, 2.697, 1.52542),
        (294.8227, d14, None),
        (-69.4417, 4.1, 1.784702),  # 15
        (-27.7015, 3.404, None),
        (-18.1374, 2.0, 1.7865),
        (107.8747, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5675440A/example-6")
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
