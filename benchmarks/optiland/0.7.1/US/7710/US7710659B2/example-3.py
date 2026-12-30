"""Zoom projection lens, 9 elements, focal length 1 to 1.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d5, d8, d15, d19
    1: (0.875, 0.605, 0.294, 0.042, 0.2471066),
    2: (0.729, 0.463, 0.449, 0.217, 0.2353005),
    3: (0.666, 0.384, 0.533, 0.275, 0.2332433),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.0383, 0.6782, -6.089, 21.04, -40.56, 40.51, -16.62, -0.6173),
    9: (0.0, 0.0, 1.066, 0.0, -7.723, 0.0, 28.41, 0.0, -56.7),
    10: (0.0, 0.0, 1.331, 0.0, -7.314, 0.0, 25.03, 0.0, -48.89),
}  # fmt: skip


def rows(d3, d5, d8, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-62.674, 0.072, 1.58913),  # 1
        (0.924, 0.008, 1.52771),
        (0.804, d3, None),
        (1.817, 0.2, 1.834),
        (-8.443, d5, None),  # 5
        (1.769, 0.212, 1.79952),
        (-1.462, 0.064, 1.71736),
        (3.485, d8, None),
        (-3.724, 0.08, 1.80348),
        (7.201, 0.185, None),  # 10
        (-0.985, 0.058, 1.78471),
        (1.665, 0.319, 1.497),
        (-1.276, 0.011, None),
        (24.085, 0.324, 1.6968),
        (-1.351, d15, None),  # 15
        (5.115, 0.241, 1.834),
        (-3.151, 0.2, None),
        (INF, 1.241, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710659B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
