"""Zoom lens, 8 elements, 39 to 195.01 mm, f/4.12 to 8.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.742, 12.0, 21.549, 6.551014),
    2: (19.626, 10.5, 10.633, 30.95918),
    3: (33.566, 4.5, 2.5, 72.07457),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 6.9025647e-07, 1.4043025e-08, -1.9049568e-10, 1.18575e-12, -2.5822737e-15),
    5: (0.0, -4.51022e-06, 3.441499e-08, 4.2514041e-10, -3.4989518e-12, -2.7882475e-15),
    8: (0.0, 1.4290715e-05, 1.3326128e-07, 3.8655876e-09, -5.5498264e-12, -3.3422664e-13),
    13: (0.0, 1.6902968e-05, 7.3362471e-07, -1.8938922e-08, 2.3201377e-10, 1.1198367e-13),
    14: (0.0, -1.5570861e-05, 1.9006259e-07, 7.2384221e-09, -3.9306751e-11, -2.0043219e-13),
    15: (0.0, -3.5603483e-05, -1.2213908e-07, 7.3230932e-09, -9.1360676e-12, -2.8504659e-13),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (43.064, 1.6, 1.84666),  # 1
        (30.102, 0.5, None),
        (26.34, 4.9, 1.5168),
        (-1163.833, d4, None),
        (-105.313, 1.4, 1.7545),  # 5
        (12.996, 0.5, None),
        (13.123, 4.1, 1.7552),
        (36.601, d8, None),
        (INF, 2.0, None),
        (20.886, 1.735, 1.84666),  # 10
        (13.193, 0.2, None),
        (13.193, 4.7, 1.51728),
        (-19.865, d13, None),
        (-30.109, 3.7, 1.84666),
        (-20.094, 3.3, None),  # 15
        (-13.145, 1.302, 1.6968),
        (228.995, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002529A/embodiment-2")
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
