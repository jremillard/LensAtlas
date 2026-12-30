"""Zoom lens, 10 elements, 4.06 to 40.337 mm, f/1.844 to 2.391. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.7, 13.549, 4.75, 1.0, 2.014312),
    2: (9.105, 5.145, 1.808, 3.942, 2.028892),
    3: (11.771, 2.478, 4.75, 1.0, 2.012712),
    4: (0.7, 13.549, 4.742, 1.008, 2.01449),
    5: (9.346, 4.903, 1.587, 4.162, 2.014128),
    6: (11.771, 2.478, 3.978, 1.772, 2.012742),
    7: (0.7, 13.549, 4.734, 1.016, 2.014542),
    8: (9.595, 4.654, 1.384, 4.366, 2.030179),
    9: (11.771, 2.478, 3.277, 2.473, 2.016906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.273356, -6.83552e-05, -3.04075e-05, -1.14272e-07, 1.71387e-08),
    12: (0.0, 0.000211932, -3.5612e-05, 2.39333e-07, 3.2246e-09),
    15: (-2.60011, 9.68446e-05, 8.12275e-06, -1.23352e-08, 1.02777e-09),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.885, 0.9, 1.80518),  # 1
        (14.144, 4.8, 1.58913),
        (-77.082, 0.1, None),
        (12.763, 2.2, 1.60311),
        (21.082, d5, None),  # 5
        (21.082, 0.6, 1.7725),
        (4.444, 2.3, None),
        (-5.566, 0.7, 1.66547),
        (5.566, 2.0, 1.79925),
        (INF, d10, None),  # 10
        (13.761, 1.65, 1.5145),
        (-47.027, d12, None),
        (-19.076, 0.6, 1.84666),
        (33.837, 1.9, 1.5145),
        (-11.434, 0.1, None),  # 15
        (19.578, 2.8, 1.51633),
        (-9.71, d17, None),
        (INF, 12.0, 1.58913),
        (INF, 3.7, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583698A/table-1")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
table = rows(*POSITIONS[9])
lens = build(table)
out["f_9"] = focal_length(lens)
print(json.dumps(out))
