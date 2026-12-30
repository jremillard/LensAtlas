"""Zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.55  # no value depends on it

POSITIONS = {  # d10, d12, d18, d21, d25, d32, d42
    1: (0.73, 7.68, 142.57, 8.54, 5.56, 50.0, 3.8),
    2: (109.83, 10.03, 3.77, 33.61, 7.83, 49.93, 3.87),
    3: (114.97, 10.33, 3.37, 28.92, 7.49, 49.92, 3.88),
    4: (120.07, 10.01, 13.81, 16.31, 4.89, 49.91, 3.89),
    5: (123.0, 9.29, 29.19, 1.8, 1.8, 49.9, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (23.4652, 1.0078e-06, -2.029e-09, 8.13926e-12),
}  # fmt: skip


def rows(d10, d12, d18, d21, d25, d32, d42):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (1048.292, 3.0, 1.8061),  # 1
        (171.892, 1.02, None),
        (172.183, 13.29, 1.43387),
        (-504.624, 10.94, None),
        (181.778, 9.37, 1.43387),  # 5
        (1837.612, 0.2, None),
        (169.002, 9.75, 1.43387),
        (1453.341, 0.2, None),
        (123.713, 8.72, 1.43387),
        (326.92, d10, None),  # 10
        (142.404, 1.0, 1.90366),
        (27.189, d12, None),
        (-61.256, 0.9, 1.816),
        (43.006, 0.7, None),
        (38.788, 6.78, 1.8081),  # 15
        (-40.973, 1.46, None),
        (-28.42, 1.1, 1.816),
        (-188.867, d18, None),
        (-66.394, 1.3, 1.7725),
        (111.81, 3.6, 1.84666),  # 20
        (-810.403, d21, None),
        (-232.668, 4.18, 1.60738),
        (-68.053, 0.15, None),
        (187.852, 5.04, 1.51823),
        (-147.895, d25, None),  # 25
        (INF, 1.0, None),
        (52.47, 8.94, 1.48749),
        (-97.136, 1.5, 1.883),
        (-147.088, 0.15, None),
        (34.301, 9.05, 1.48749),  # 30
        (-139.386, 1.5, 1.834),
        (31.29, d32, None),
        (92.165, 5.96, 1.57501),
        (-47.014, 0.2, None),
        (64.136, 1.2, 1.816),  # 35
        (34.197, 3.93, 1.51742),
        (163.804, 0.5, None),
        (120.406, 5.3, 1.497),
        (-31.687, 1.2, 1.883),
        (87.657, 1.0, None),  # 40
        (84.754, 3.63, 1.51823),
        (-99.458, d42, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.5168),
        (INF, 8.9, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10670845B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
