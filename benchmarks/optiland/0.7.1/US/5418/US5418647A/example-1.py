"""Zoom lens, 6 elements, 38.99 to 58.96 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.05, 13.932852),
    2: (7.24, 22.401555),
    3: (4.85, 33.293311),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.96015, -0.00012086, -1.5357e-06, 0.0),
    9: (0.0, -5.9803e-05, -4.7589e-07, -6.0761e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (23.789, 1.5, 1.583),  # 1
        (20.031, 2.0, None),
        (-16.145, 1.5, 1.583),
        (-17.114, 3.0, None),
        (59.172, 0.8, 1.6727),  # 5
        (18.958, 3.0, 1.51633),
        (-12.834, d7, None),
        (-36.946, 2.8, 1.583),
        (-18.068, 4.15, None),
        (-9.556, 1.2, 1.65844),  # 10
        (-93.747, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-1")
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
