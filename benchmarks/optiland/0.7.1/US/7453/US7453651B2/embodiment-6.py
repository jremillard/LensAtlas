"""Zoom lens, 7 elements, 6.42 to 18.29 mm, f/2.88 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (18.63, 4.66, 0.3, 0.491509),
    2: (8.44, 3.26, 5.14, 0.515805),
    3: (2.37, 1.49, 13.12, 0.515141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.000582119, -4.797e-05, 1.76152e-06, -3.43656e-08, 3.81919e-10, -2.52692e-12, 9.15451e-15),
    2: (0.0, 0.000445965, -5.38928e-05, 7.06407e-07, 1.97176e-08, -2.80994e-10, -1.52095e-11, 1.51461e-13),
    7: (0.0, -0.000304607, 9.29009e-06, -5.01764e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.000265149, 1.45214e-06, -4.72614e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000409114, 1.48145e-05, 5.58023e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (52.417, 0.92, 1.76802),  # 1
        (6.303, 2.88, None),
        (9.455, 1.59, 1.84666),
        (14.273, d4, None),
        (11.44, 1.33, 1.497),  # 5
        (-25.502, 0.19, None),
        (4.718, 1.48, 1.497),
        (13.738, 1.66, None),
        (6.285, 0.4, 2.1312),
        (3.644, 3.04, None),  # 10
        (346.065, 1.29, 1.5927),
        (-9.809, d12, None),
        (-9.661, 0.8, 1.5247),
        (-14.804, d14, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-6")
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
