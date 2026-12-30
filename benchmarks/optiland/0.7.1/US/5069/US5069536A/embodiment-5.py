"""Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d14, d18
    1: (2.803, 14.239, 5.998236),
    2: (10.732, 6.31, 20.964819),
    3: (16.485, 0.557, 40.664564),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.2739e-06, 9.9758e-07, -1.4751e-08),
    12: (0.0, 5.4808e-05, -5.0322e-07, 5.2177e-09),
}  # fmt: skip


def rows(d3, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (20.313, 1.7, 1.80518),  # 1
        (15.442, 3.5, 1.7725),
        (21.981, d3, None),
        (-33.275, 1.04, 1.744),
        (318.078, 0.7, None),  # 5
        (28.185, 2.3, 1.74077),
        (118.558, 1.0, None),
        (INF, 1.0, None),
        (46.27, 1.91, 1.49216),
        (-20.055, 1.37, None),  # 10
        (-11.809, 1.0, 1.58362),
        (79.242, 1.0, None),
        (274.167, 3.61, 1.757),
        (-14.278, d14, None),
        (-24.661, 3.05, 1.61659),  # 15
        (-17.147, 3.24, None),
        (-17.341, 1.5, 1.726),
        (-752.222, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5069536A/embodiment-5")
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
