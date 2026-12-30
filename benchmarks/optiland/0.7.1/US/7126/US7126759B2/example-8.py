"""Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d13, d19, d26
    1: (44.2026, 1.35, 18.0227, 38.59991),
    2: (13.4639, 19.4837, 11.5262, 40.30147),
    3: (1.75, 33.7771, 2.6344, 47.36123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -5.3648e-06, -1.7129e-09, 4.221e-12, -2.1305e-14, 1.6581e-17),
    7: (0.0, -2.1499e-06, 2.7018e-09, -1.0015e-12, 0.0, 0.0),
    12: (0.0, 1.6536e-06, -2.6751e-09, 2.4772e-12, -3.019e-15, 0.0),
}  # fmt: skip


def rows(d6, d13, d19, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (88.4857, 2.0, 1.56907),  # 1
        (23.1237, 12.5909, None),
        (1676.3197, 2.0, 1.796681),
        (37.3077, 5.6615, None),
        (79.7028, 3.3257, 1.80518),  # 5
        (1620.6953, d6, None),
        (134.8418, 5.0, 1.6779),
        (-102.4648, 0.1, None),
        (125.7885, 1.0, 1.80518),
        (33.4567, 7.0, 1.618),  # 10
        (-2913.5812, 5.5422, None),
        (53.4429, 6.0, 1.58913),
        (-123.9664, d13, None),
        (INF, 1.2, None),
        (152.1655, 4.0, 1.84666),  # 15
        (-31.2559, 1.0, 1.804),
        (104.9708, 1.8127, None),
        (-39.8203, 1.0, 1.804),
        (91.7813, d19, None),
        (-530.1722, 4.975, 1.618),  # 20
        (-31.9506, 1.7123, None),
        (193.3336, 3.0, 1.518601),
        (-83.1397, 0.1, None),
        (58.3456, 5.0292, 1.518601),
        (-31.3537, 1.0, 1.84666),  # 25
        (-447.5858, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-8")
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
