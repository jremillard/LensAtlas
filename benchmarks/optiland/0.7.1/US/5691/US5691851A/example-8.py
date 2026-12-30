"""Zoom lens, 14 elements, 35 to 115.28 mm, f/3.9 to 7.9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d10, d19, d25
    1: (1.12, 7.85, 2.87, 14.78, 5.680161),
    2: (3.95, 5.02, 14.95, 6.57, 23.224154),
    3: (7.44, 1.53, 31.69, 0.86, 47.151781),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.196, 5.69e-06, 2.67e-08, -6.8e-10),
}  # fmt: skip


def rows(d2, d5, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-118.09, 3.0, 1.48749),  # 1
        (-60.06, d2, None),
        (-58.51, 2.4, 1.74077),
        (-61.41, 1.5, 1.60311),
        (38.15, d5, None),  # 5
        (34.34, 1.2, 1.84666),
        (27.04, 3.2, 1.48749),
        (-319.69, 0.15, None),
        (45.6, 2.8, 1.6516),
        (-166.18, d10, None),  # 10
        (-20.7, 1.0, 1.64769),
        (-62.94, 1.1, None),
        (INF, 1.1, None),
        (6539.41, 0.85, 1.48749),
        (48.84, 2.18, 1.84666),  # 15
        (-45.73, 6.59, None),
        (51.35, 1.1, 1.84666),
        (13.56, 6.0, 1.58313),
        (-31.86, d19, None),
        (-39.44, 3.8, 1.84666),  # 20
        (-20.59, 0.15, None),
        (-26.82, 1.4, 1.7432),
        (-184.23, 3.83, None),
        (-25.14, 1.6, 1.72),
        (3454.63, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-8")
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
