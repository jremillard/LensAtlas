"""Zoom lens, 10 elements, 3 to 30 mm, f/1.8 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d23
    1: (0.8, 11.694, 7.102, 2.501, 1.0, 1.263687),
    2: (13.362, 3.777, 2.948, 3.094, 4.561, 1.263782),
    3: (26.43, 1.2, 1.5, 3.68, 5.423, 1.263696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00027798, 2.7756e-05, -3.33e-06, 1.1627e-07),
    12: (0.0, -0.00032921, 1.6336e-05, -1.2277e-06, 2.6872e-08),
    17: (0.0, -0.00023109, 2.356e-05, -2.9214e-06, 1.2596e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (39.0193, 1.3, 1.84666),  # 1
        (25.9933, 4.55, 1.60311),
        (481.7068, 0.15, None),
        (25.634, 2.7, 1.48749),
        (62.6362, d5, None),  # 5
        (37.6831, 0.7, 1.7725),
        (4.484, 2.9233, None),
        (-15.7196, 0.7, 1.48749),
        (6.9803, 2.4, 1.80518),
        (24.3972, d10, None),  # 10
        (INF, d11, None),
        (11.0062, 2.35, 1.6691),
        (-19.5384, 0.15, None),
        (9.0664, 1.8724, 1.60311),
        (436.7748, 0.7, 1.84666),  # 15
        (6.9721, d16, None),
        (16.3017, 3.1, 1.6691),
        (-13.9573, d18, None),
        (INF, 2.9, 1.54771),
        (INF, 1.6, 1.52427),  # 20
        (INF, 1.0, None),
        (INF, 0.75, 1.48749),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570233A/embodiment-1")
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
