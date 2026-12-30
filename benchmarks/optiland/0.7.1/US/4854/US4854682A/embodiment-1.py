"""Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d25
    1: (2.624, 17.944, 10.00077),
    2: (10.914, 9.655, 28.40397),
    3: (17.295, 3.274, 56.69463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.5997e-07, 3.3793e-08, -3.7304e-10, -2.6812e-12),
}  # fmt: skip


def rows(d6, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (252.889, 1.1, 1.834),  # 1
        (30.1004, 1.1929, None),
        (41.0726, 3.755, 1.603),
        (164.0961, 0.8152, None),
        (28.883, 5.0221, 1.55232),  # 5
        (-84.7169, d6, None),
        (-31.0336, 1.4108, 1.7725),
        (27.5058, 0.7541, None),
        (33.4838, 2.4277, 1.80518),
        (-139.2822, 2.0001, None),  # 10
        (685.4571, 1.9357, 1.49216),
        (589.1345, 4.7095, None),
        (INF, 3.6127, None),
        (-158.6518, 2.8708, 1.64769),
        (-33.5211, 0.5884, None),  # 15
        (33.9317, 3.6336, 1.61484),
        (-34.195, 1.1673, None),
        (-21.7035, 1.5578, 1.74),
        (29.3148, 0.8678, None),
        (38.8101, 4.4137, 1.60311),  # 20
        (-20.8925, d21, None),
        (-28.5281, 3.6141, 1.7847),
        (-17.7328, 1.7611, None),
        (-17.038, 1.8, 1.7725),
        (156.7633, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854682A/embodiment-1")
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
