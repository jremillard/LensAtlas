"""Zoom lens, 5 elements, 39.03 to 59.01 mm, f/4.5 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (9.45, 14.039083),
    2: (6.15, 23.294251),
    3: (3.4, 34.951985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.83474, -0.00011658, -6.7049e-07, -1.6389e-08, 9.0363e-11),
    7: (0.0, -9.383e-05, -5.0183e-07, -1.0759e-08, -1.5165e-10),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (20.0, 2.0, 1.583),  # 1
        (21.121, 6.0, None),
        (-789.94, 0.7, 1.78472),
        (30.188, 2.0, 1.58913),
        (-12.974, d5, None),  # 5
        (-35.699, 3.0, 1.583),
        (-15.525, 3.12, None),
        (-8.538, 1.2, 1.56883),
        (-121.19, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-8")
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
