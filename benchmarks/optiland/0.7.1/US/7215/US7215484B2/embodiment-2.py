"""Zoom lens, 8 elements, 8.14 to 22.93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d12, d14, d18
    1: (15.067, 6.933, 4.578, 0.63371),
    2: (6.304, 13.199, 3.935, 0.603473),
    3: (1.411, 23.052, 2.1, 0.58663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00033744, -2.0616e-06, -7.8255e-08, -4.1031e-09, 1.0916e-10, -1.3842e-12),
    7: (0.0, -0.00032997, 1.7339e-06, -6.3546e-07, 2.7596e-08, -3.681e-10, 0.0),
    13: (0.0, -5.481e-05, 8.1102e-06, -5.5235e-07, -1.8134e-08, 1.1391e-09, -1.9222e-11),
    14: (0.0, -2.1439e-05, 9.0505e-06, -1.0394e-06, 1.8183e-08, -1.2164e-10, -9.5739e-13),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (87.722, 0.95, 1.816),  # 1
        (7.915, 0.05, 1.51313),
        (6.92, 2.33, None),
        (11.631, 1.73, 1.84666),
        (27.306, d5, None),  # 5
        (INF, 0.5, None),
        (8.232, 1.71, 1.76802),
        (-47.856, 0.45, 1.60342),
        (4.928, 2.14, 1.72916),
        (-58.967, 0.2, None),  # 10
        (9.918, 0.55, 1.71736),
        (4.389, d12, None),
        (30.106, 1.9, 1.6935),
        (-33.255, d14, None),
        (INF, 0.43, 1.5488),  # 15
        (INF, 0.39, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215484B2/embodiment-2")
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
