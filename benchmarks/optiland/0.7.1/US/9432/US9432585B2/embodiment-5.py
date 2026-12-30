"""Zoom lens, 14 elements, 3.897 to 93.597 mm, f/1.63 to 3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.19  # no value depends on it

POSITIONS = {  # d7, d14, d15, d22, d25
    1: (0.9, 55.014, 14.003, 3.845, 1.736),
    2: (33.753, 22.161, 3.501, 8.819, 7.263),
    3: (52.914, 3.0, 3.5, 8.438, 7.645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.71572e-06, 8.73036e-08, -7.87975e-10, 2.1081e-12),
    9: (0.0, 1.50175e-06, 2.96872e-08, -8.68167e-11, -2.72825e-12),
    12: (0.0, 4.90915e-06, -3.93344e-07, 4.38909e-09, -2.06132e-11),
    16: (0.0, -3.53108e-05, 5.39872e-07, -9.18933e-09, 2.65872e-11),
    17: (0.0, -2.66568e-05, 8.1034e-07, -1.3684e-08, 5.59271e-11),
    20: (0.0, -3.40332e-05, 8.72643e-08, -1.62873e-09, 3.8126e-12),
    23: (0.0, -4.21907e-06, 1.93764e-07, -4.33975e-09, 3.50556e-11),
}  # fmt: skip


def rows(d7, d14, d15, d22, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (205.974, 1.6, 1.90366),  # 1
        (62.082, 9.514, 1.497),
        (-753.562, 0.15, None),
        (64.365, 7.151, 1.59282),
        (728.586, 0.15, None),  # 5
        (68.285, 3.863, 1.8042),
        (142.916, d7, None),
        (150.0, 1.2, 1.88202),
        (12.454, 7.384, None),
        (-16.84, 0.6, 1.881),  # 10
        (-1526.825, 0.5, None),
        (81.09, 3.695, 1.92286),
        (-20.423, 0.6, 1.7725),
        (-87.816, d14, None),
        (INF, d15, None),  # 15
        (14.63, 2.747, 1.68893),
        (31.156, 6.22, None),
        (34.396, 0.5, 1.92119),
        (15.679, 1.5, None),
        (19.209, 3.983, 1.4971),  # 20
        (-22.605, 0.5, 1.71736),
        (-35.497, d22, None),
        (22.049, 3.751, 1.4971),
        (-19.111, 0.5, 1.58144),
        (-57.146, d25, None),  # 25
        (INF, 2.345, 1.5168),
        (INF, 1.0, None),
        (INF, 17.2, 1.5168),
        (INF, 0.53, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9432585B2/embodiment-5")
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
