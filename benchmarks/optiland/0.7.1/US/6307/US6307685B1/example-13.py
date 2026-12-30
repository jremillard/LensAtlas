"""Zoom lens, 9 elements, 9 to 25.6 mm, f/2.8 to 3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d9, d17, d21
    1: (0.4, 25.67, 3.5, 0.731348),
    2: (8.95, 15.34, 5.29, 0.73238),
    3: (15.5, 6.4, 7.68, 0.748814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.097649, -9.5438e-05, -1.3462e-06, 9.2496e-10, -3.7586e-10),
    16: (54.4, -6.0892e-06, 3.9212e-06, -1.1281e-07, 5.963e-09),
}  # fmt: skip


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.293, 1.0, 1.80518),  # 1
        (18.33, 5.0, 1.7725),
        (89.419, d3, None),
        (32.08, 0.6, 1.6968),
        (8.419, 4.6, None),  # 5
        (-81.778, 0.6, 1.60311),
        (24.24, 1.0, None),
        (13.228, 1.8, 1.84666),
        (21.394, d9, None),
        (INF, 0.0, None),  # 10
        (13.327, 2.8, 1.834),
        (-222.105, 0.2, None),
        (12.965, 3.2, 1.6935),
        (-19.129, 0.6, 1.80518),
        (8.34, 2.0, None),  # 15
        (-53.932, 2.2, 1.6935),
        (-13.294, d17, None),
        (INF, 11.5, 1.51633),
        (INF, 0.0, None),
        (INF, 2.4, 1.5488),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307685B1/example-13")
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
