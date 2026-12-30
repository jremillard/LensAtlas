"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11
    1: (4.675, 10.951, 10.260422),
    2: (5.175, 5.601, 27.872337),
    3: (5.675, 2.04, 54.063316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 4.3878e-05, 6.3853e-08, -9.1277e-10, -1.2947e-11, 2.2813e-13),
    8: (0.0, 4.3511e-05, 9.2644e-08, -1.6787e-10, -3.8739e-11, 4.1589e-13),
    10: (0.0, 5.8142e-06, 9.3781e-08, -4.6268e-09, 7.8204e-11, 1.3156e-13),
}  # fmt: skip


def rows(d4, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (30.256, 1.8, 1.5168),  # 1
        (365.873, 0.92, None),
        (-17.429, 1.0, 1.77551),
        (-88.659, d4, None),
        (24.217, 3.5, 1.5168),  # 5
        (-16.143, 2.0, None),
        (INF, d7, None),
        (-38.699, 4.0, 1.7552),
        (-32.368, 6.0, None),
        (-10.771, 1.044, 1.7495),  # 10
        (-34.595, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-23")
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
