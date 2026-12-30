"""Zoom lens, 12 elements, 4.83 to 46.54 mm, f/1.85 to 2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d25
    1: (0.6, 17.84, 4.01, 3.47, 2.044892),
    2: (9.19, 9.25, 1.97, 5.5, 2.050402),
    3: (17.78, 0.66, 6.26, 1.21, 2.044621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.200416, -0.000178751, -1.60758e-06, -7.35439e-09, -2.91408e-10),
}  # fmt: skip


def rows(d5, d11, d18, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (39.217, 1.05, 1.84666),  # 1
        (20.995, 4.15, 1.60311),
        (-3616.704, 0.18, None),
        (20.082, 2.7, 1.6968),
        (64.641, d5, None),  # 5
        (45.215, 0.6, 2.0),
        (6.105, 2.0, None),
        (-17.564, 0.65, 1.48749),
        (15.046, 1.0, None),
        (11.788, 1.4, 1.94595),  # 10
        (27.758, d11, None),
        (8.873, 2.25, 1.6935),
        (57.403, 1.26, None),
        (INF, 2.15, None),
        (24.703, 0.65, 1.84666),  # 15
        (8.465, 0.6, None),
        (30.758, 1.25, 1.6968),
        (-27.998, d18, None),
        (11.714, 2.3, 1.7725),
        (-16.115, 0.55, 1.80809),  # 20
        (1742.763, d21, None),
        (39.162, 1.1, 1.48749),
        (79.13, 1.0, None),
        (INF, 2.4, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7515353B2/embodiment-8")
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
