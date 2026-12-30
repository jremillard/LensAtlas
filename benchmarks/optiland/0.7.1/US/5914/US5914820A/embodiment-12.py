"""Zoom lens, 12 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 24.817, 20.0, 9.313801),
    2: (20.559, 12.364, 26.0, 9.313524),
    3: (41.978, 2.5, 32.0, 9.31388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.1631e-06, -2.4968e-11, -5.5642e-13),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (497.208, 3.0, 1.62041),  # 1
        (52.33, 8.0, None),
        (100.495, 2.5, 1.62041),
        (45.614, 4.0, None),
        (67.94, 8.0, 1.5834),  # 5
        (648.311, d6, None),
        (56.862, 5.0, 1.62041),
        (471.054, 3.0, None),
        (75.752, 3.0, 1.80518),
        (36.084, 2.0, None),  # 10
        (41.292, 5.0, 1.62041),
        (-180.515, d12, None),
        (56.375, 6.0, 1.80518),
        (89.956, 5.0, None),
        (-875.09, 3.0, 1.7856),  # 15
        (50.545, d16, None),
        (-211.092, 2.5, 1.80518),
        (130.13, 4.0, None),
        (-2977.875, 8.0, 1.62041),
        (-55.499, 0.1, None),  # 20
        (116.254, 7.0, 1.62041),
        (-521.01, 0.1, None),
        (54.182, 7.0, 1.62041),
        (119.123, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-12")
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
