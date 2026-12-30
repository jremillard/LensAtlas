"""Zoom lens, 8 elements, 7.73 to 19.65 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 7.981, 1.160391),
    2: (4.869, 1.75, 2.925, 1.160486),
    3: (7.994, 0.8, 0.75, 1.160604),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0006915, -3.6397e-05, -7.0931e-07),
    16: (0.0, -0.00034372, 5.6876e-06, 1.8989e-05),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.9767, 0.9, 1.84666),  # 1
        (9.7971, 0.2, None),
        (10.0438, 4.1835, 1.6968),
        (227.2647, d4, None),
        (209.6798, 0.7, 1.6968),  # 5
        (8.7851, 1.206, None),
        (-13.6756, 0.7, 1.617),
        (12.3656, d8, None),
        (201.0213, 1.4, 1.84666),
        (-28.0333, d10, None),  # 10
        (INF, 0.9, None),
        (4.7487, 2.4714, 1.72),
        (-49.1209, 0.9307, None),
        (13.8198, 0.8, 1.80518),
        (3.0082, 0.4048, None),  # 15
        (4.1855, 2.7, 1.6935),
        (18.5593, 1.4745, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-12")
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
