"""Zoom lens, 9 elements, 8.5 to 24 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (1.8, 22.48, 10.092, 10.657, 0.000508),
    2: (12.386, 11.894, 1.52, 19.228, 0.000716),
    3: (12.359, 11.921, 0.877, 19.871, 0.001218),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.359e-06, 6.936e-08, 0.0),
    10: (0.0, -0.0001306, -1.115e-07, -1.907e-08),
}  # fmt: skip


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.665, 4.839, 1.48749),  # 1
        (970.454, d2, None),
        (23.841, 1.4, 1.757),
        (7.468, 4.317, None),
        (211.903, 1.3, 1.816),  # 5
        (22.881, 0.1, None),
        (10.596, 3.0, 1.84666),
        (14.926, d8, None),
        (INF, d9, None),
        (9.846, 3.011, 1.58913),  # 10
        (-38.122, 0.1, None),
        (20.062, 3.0, 1.48749),
        (-14.152, 1.2, 1.84666),
        (-30.286, 0.985, None),
        (-131.386, 1.3, 1.801),  # 15
        (7.489, 1.515, None),
        (16.478, 2.114, 1.7552),
        (-137.956, d18, None),
        (INF, 3.79, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-2")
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
