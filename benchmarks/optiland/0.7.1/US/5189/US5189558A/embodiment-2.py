"""Zoom lens, 11 elements, 6.49 to 48.9 mm, f/1.4 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21, d25
    1: (1.0, 14.619, 6.351, 2.58, 0.009844),
    2: (9.287, 6.332, 3.5, 5.431, 0.010126),
    3: (14.619, 1.0, 6.931, 2.0, 0.01092),
}

ASPHERES = {  # surface: K, A4, A6
    20: (0.0, -0.00037686, -1.6869e-06),
}  # fmt: skip


def rows(d5, d10, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (57.3585, 1.0, 1.80518),  # 1
        (23.737, 5.6, 1.60311),
        (-71.5301, 0.15, None),
        (17.1706, 3.8, 1.60311),
        (43.6355, d5, None),  # 5
        (1140.8303, 1.1026, 1.6968),
        (6.8647, 2.0, None),
        (-9.8125, 1.0, 1.6968),
        (8.1232, 2.6, 1.80518),
        (735.9093, d10, None),  # 10
        (INF, 1.5, None),
        (13.4774, 3.4, 1.60311),
        (-65.0959, 0.3, None),
        (16.4183, 2.5, 1.60311),
        (141.9059, 0.3, None),  # 15
        (8.68, 2.4, 1.60311),
        (17.8996, 0.7, None),
        (-28.6777, 1.2104, 1.80518),
        (8.611, d19, None),
        (8.9305, 3.3, 1.56384),  # 20
        (-18.5051, d21, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-2")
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
