"""Zoom lens for a one-chip projector, 28 to 34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (12.29, 0.548),
    2: (6.36, 2.608),
    3: (3.07, 3.987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.6622e-05, 1.9452e-06, -4.576e-08, 4.814e-10),
    12: (0.0, -4.9112e-05, 1.7564e-06, -4.1212e-08, 4.0805e-10),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (43.018, 1.6, 1.72825),  # 1
        (18.452, 5.89, None),
        (-69.203, 1.5, 1.48749),
        (25.395, 1.49, None),
        (26.677, 4.55, 1.834),  # 5
        (185.001, d6, None),
        (25.331, 3.92, 1.6968),
        (406.287, 3.0, None),
        (30.023, 2.92, 1.7432),
        (119.757, 5.53, None),  # 10
        (-27.655, 1.0, 1.80518),
        (26.573, 1.93, None),
        (126.608, 3.73, 1.7432),
        (-17.87, 28.52, None),
        (INF, 3.0, 1.48749),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7184220B2/embodiment")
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
