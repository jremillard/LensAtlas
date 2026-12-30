"""Projection zoom lens, 16 elements, 17.08 to 22.19 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.85  # no value depends on it

POSITIONS = {  # d11, d13, d15, d16, d19, d22, d27
    1: (69.8129, 2.1186, 15.1539, 9.5344, 2.9525, 3.3055, 2.6816),
    2: (52.6452, 7.5658, 21.5541, 6.443, 2.0, 4.4459, 10.9053),
    3: (34.7323, 16.8667, 26.5998, 1.5155, 4.0786, 4.0785, 17.688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.74724e-06, -8.76646e-10, 6.15033e-13, -2.65404e-16, 7.68366e-20),
    3: (0.0, -2.13015e-06, -5.75098e-11, 1.45842e-12, -1.12791e-15, -2.56671e-19),
}  # fmt: skip


def rows(d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (174.392, 4.2, 1.51633),  # 1
        (62.856, 17.0, None),
        (55.879, 2.6, 1.71299),
        (26.747, 15.6, None),
        (-46.171, 2.0, 1.497),  # 5
        (52.34, 11.41, None),
        (-150.6, 2.0, 1.74399),
        (346.851, 4.78, None),
        (99.287, 2.3, 1.92285),
        (56.193, 11.5, 1.673),  # 10
        (-56.193, d11, None),
        (71.947, 3.3, 1.58913),
        (141.375, d13, None),
        (80.94, 3.55, 1.80518),
        (-5606.356, d15, None),  # 15
        (INF, d16, None),
        (368.763, 3.7, 1.51633),
        (-38.62, 1.3, 1.90365),
        (-63.551, d19, None),
        (-155.343, 1.2, 1.90365),  # 20
        (28.776, 5.9, 1.51633),
        (-41.875, d22, None),
        (-24.146, 1.3, 1.90365),
        (96.004, 5.75, 1.51633),
        (-41.868, 1.3, None),  # 25
        (562.451, 8.75, 1.497),
        (-29.109, d27, None),
        (93.214, 5.0, 1.80809),
        (-196.899, 4.39, None),
        (INF, 38.7, 1.51633),  # 30
        (INF, 3.43, None),
        (INF, 19.5, 1.80518),
        (INF, 5.87, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10139606B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
