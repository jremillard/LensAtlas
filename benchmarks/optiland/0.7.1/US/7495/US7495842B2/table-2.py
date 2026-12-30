"""Zoom projection lens, 14 elements, 15.93 to 30.76 mm, f/2.29 to 3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d27
    1: (1.02, 25.28, 34.0, 0.4835482),
    2: (5.24, 8.02, 47.03, 0.4845589),
    3: (1.87, 1.07, 57.35, 0.4715205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-54.6543, 6.81597e-05, -2.47163e-07, 1.98221e-09, -9.10846e-12, 2.40978e-14),
    20: (-162.566, 1.10932e-05, 5.15512e-08, -1.32843e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (71.939, 2.0, 1.713),  # 1
        (50.0, d2, None),
        (61.853, 2.54, 1.7433),
        (15.065, 5.34, None),
        (-36.392, 8.05, 1.7725),  # 5
        (96.497, 3.69, 1.72342),
        (-32.833, 2.08, None),
        (-14.251, 2.0, 1.7725),
        (-31.192, 0.2, None),
        (266.513, 4.55, 1.70154),  # 10
        (-21.367, 0.72, None),
        (-19.951, 2.0, 1.6968),
        (-45.206, d13, None),
        (30.009, 4.79, 1.497),
        (-251.076, 0.2, None),  # 15
        (28.787, 4.5, 1.48749),
        (-517.469, 5.01, None),
        (-41.735, 1.0, 1.8042),
        (17.162, 5.92, 1.5176),
        (-118.068, 0.3, None),  # 20
        (29.562, 6.96, 1.51823),
        (-26.876, 0.2, None),
        (-530.464, 1.2, 1.8042),
        (16.748, 7.13, 1.48749),
        (-43.293, d25, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495842B2/table-2")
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
