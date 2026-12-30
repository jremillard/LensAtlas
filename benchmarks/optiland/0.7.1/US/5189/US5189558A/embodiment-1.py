"""Zoom lens, 9 elements, 8.76 to 65.96 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (1.0, 15.916, 6.391, 7.067, 0.0099588),
    2: (9.497, 7.42, 3.5, 9.958, 0.009293712),
    3: (15.916, 1.0, 11.458, 2.0, 0.01085851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025435, -1.44404e-06, -4.6594e-08),
    16: (0.0, -0.00022509, 3.53e-06, -9.1309e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (51.4795, 1.0, 1.80518),  # 1
        (23.9639, 5.6, 1.60311),
        (-71.1147, 0.15, None),
        (17.8414, 3.8, 1.60311),
        (33.3216, d5, None),  # 5
        (37.2001, 1.1026, 1.6968),
        (7.334, 2.0, None),
        (-10.3299, 1.0, 1.6968),
        (9.5724, 2.0, 1.80518),
        (469.3178, d10, None),  # 10
        (INF, 1.5, None),
        (7.9854, 3.5, 1.6968),
        (-37.1999, 1.8644, None),
        (42.6275, 1.2104, 1.80518),
        (6.7517, d15, None),  # 15
        (10.1365, 3.3, 1.56384),
        (-33.5763, d17, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-1")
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
