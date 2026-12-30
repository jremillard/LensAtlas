"""Zoom lens, 5 elements, 3.27459 to 8.46658 mm, f/2.8347 to 4.8166. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d12, d13
    1: (4.59902, 0.5783, 0.58496, 0.000146),
    2: (2.33423, 2.0221, 0.57612, -0.002987),
    3: (0.65744, 4.71846, 0.58491, 0.00376),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.016114, 0.0024254, -0.00012403),
    2: (0.0, -0.02212, 0.0049977, -0.00031633),
    4: (-3.6667, 0.01488, -0.0019691, 0.0),
    5: (0.0, 0.011657, -0.0027078, 0.0010504),
    7: (3.2972, -0.011181, 0.0024364, -0.00089622),
    9: (0.0, -0.006, 0.0, 0.0),
    10: (-1.8635, 0.0016675, 0.00021495, -3.934e-05),
}  # fmt: skip


def rows(d2, d7, d12, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-45.008, 0.899, 1.52542),  # 1
        (3.9568, d2, None),
        (INF, 0.6693, None),
        (2.6162, 1.3155, 1.52542),
        (-3.3324, 0.9734, None),  # 5
        (-8.5682, 1.1515, 1.60687),
        (3.4544, d7, None),
        (14.9964, 0.1, 1.60687),
        (7.0, 1.2081, 1.52542),
        (-4.9165, 0.8, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, d12, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289273B2/embodiment-2")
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
