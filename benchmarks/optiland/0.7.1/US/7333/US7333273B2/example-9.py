"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d22
    1: (37.703, 1.071, 12.934, 38.5),
    2: (11.76, 7.105, 6.912, 50.241),
    3: (2.971, 12.123, 1.874, 63.593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 6.92835e-06, 1.00707e-08, -3.25392e-11, 1.47666e-14),
    18: (0.0, 3.71384e-05, 1.05201e-07, 4.31819e-11, 0.0),
}  # fmt: skip


def rows(d7, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (61.2844, 1.0, 1.6727),  # 1
        (20.5207, 0.1, 1.55389),
        (17.9384, 9.0668, None),
        (-53.4082, 1.0, 1.51633),
        (29.2891, 3.2796, None),  # 5
        (40.2136, 3.276, 1.84666),
        (260.6866, d7, None),
        (36.9155, 3.1184, 1.581439),
        (-41.8216, 0.1027, None),
        (30.8834, 4.0, 1.51633),  # 10
        (-27.5191, 1.0, 1.80518),
        (293.1614, d12, None),
        (INF, 1.8112, None),
        (-49.1649, 2.0, 1.80518),
        (-22.312, 1.0, 1.7725),  # 15
        (69.0171, d16, None),
        (-162.8962, 2.1812, 1.52538),
        (-26.8044, 0.1, None),
        (323.043, 3.8457, 1.51633),
        (-18.2256, 0.1, None),  # 20
        (-33.3681, 1.0, 1.80518),
        (-555.4187, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-9")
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
