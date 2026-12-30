"""Zoom lens, 4 elements, 3.12693 to 8.05103 mm, f/2.8201 to 4.8293. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d7, d11, d12
    1: (4.57449, 0.70324, 0.30205, 0.000127),
    2: (2.39301, 2.0023, 0.31424, -0.006317),
    3: (0.77046, 4.51175, 0.30157, 0.006138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.020716, 0.0035101, -0.00020021),
    2: (0.0, -0.02882, 0.0070639, -0.00049068),
    4: (-3.7238, 0.0201, -0.00090986, 0.0),
    5: (0.0, 0.012516, 0.0027283, -0.00045918),
    7: (3.32, -0.0044575, -0.0047766, 4.8172e-05),
    9: (-1.8885, 0.016837, -0.0040368, 0.00027254),
}  # fmt: skip


def rows(d2, d7, d11, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-35.1212, 0.8057, 1.52542),  # 1
        (3.8887, d2, None),
        (INF, 0.6307, None),
        (2.463, 1.3771, 1.52542),
        (-3.3002, 0.9651, None),  # 5
        (-7.7807, 1.2085, 1.60687),
        (3.2153, d7, None),
        (232.0586, 1.199, 1.52542),
        (-3.1595, 0.8, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289273B2/embodiment-1")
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
