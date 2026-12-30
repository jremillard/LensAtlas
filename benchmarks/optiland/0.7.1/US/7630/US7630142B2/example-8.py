"""Zoom lens, 13 elements, 6.32 to 60.99 mm, f/3.56 to 5.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.59, 15.45, 9.32, 1.39, 3.84, 9.25),
    2: (10.85, 5.17, 1.43, 4.54, 5.62, 12.22),
    3: (19.15, 1.1, 1.0, 8.82, 12.13, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.31074e-06, -7.65863e-08, -2.61029e-10, 1.36136e-12),
    5: (0.0, 1.31905e-05, -1.45275e-07, 4.13701e-10, -9.4873e-14),
    7: (0.0, -0.000179208, 4.8533e-06, -2.03327e-07, 2.13211e-09),
    15: (-0.054, -0.000106426, 1.35813e-06, -2.53397e-08, -2.47379e-10),
    16: (0.0, 4.1882e-05, 1.96264e-06, -4.33068e-08, 0.0),
    23: (0.0, -0.000183225, 7.52358e-06, -1.22202e-07, 3.29718e-09),
    24: (0.0, -5.69683e-05, 5.02624e-06, -8.57219e-08, 3.13423e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (673.793, 1.3, 1.84666),  # 1
        (52.632, 2.77, 1.48749),
        (-106.741, 0.15, None),
        (20.563, 3.26, 1.58913),
        (-393.064, d5, None),  # 5
        (-165.505, 0.9, 1.7432),
        (7.887, 2.98, None),
        (-19.686, 0.83, 1.7725),
        (19.904, 1.71, 1.92286),
        (212.774, d10, None),  # 10
        (INF, 1.0, None),
        (142.798, 1.33, 1.60311),
        (-30.008, 11.0, None),
        (INF, d14, None),
        (13.668, 4.51, 1.497),  # 15
        (-14.634, 0.15, None),
        (-68.494, 0.85, 1.83481),
        (33.935, 1.7, 1.6727),
        (-201.057, d19, None),
        (27.102, 3.57, 1.497),  # 20
        (-13.854, 0.78, 1.90366),
        (25.01, d22, None),
        (154.36, 2.67, 1.58913),
        (-13.456, d24, None),
        (INF, 0.85, 1.54771),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-8")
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
