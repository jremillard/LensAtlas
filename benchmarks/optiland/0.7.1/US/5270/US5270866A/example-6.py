"""Zoom lens, 8 elements, 100 to 212.7 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d15
    1: (52.67, 10.64, 76.668017),
    2: (29.47, 12.68, 97.810367),
    3: (2.2, 25.87, 111.854461),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.89e-07, -1.777e-11, 3.759e-15, -1.143e-19),
    2: (0.0, 2.448e-07, 2.527e-11, 5.55e-15, -2.517e-19),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-374.12, 3.78, 1.7725),  # 1
        (50.9, 5.47, None),
        (62.4, 10.29, 1.80518),
        (141.99, d4, None),
        (62.0, 15.14, 1.60311),  # 5
        (-185.58, 0.48, None),
        (38.74, 14.17, 1.60311),
        (261.41, 1.08, None),
        (-1584.44, 8.47, 1.84666),
        (31.16, 4.41, None),  # 10
        (56.65, 7.63, 1.6668),
        (-218.25, d12, None),
        (-38.16, 3.47, 1.7859),
        (67.74, 8.7, 1.58347),
        (-45.96, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-6")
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
